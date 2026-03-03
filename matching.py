from typing import List, Dict, Tuple, Optional
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import math


def _tokenize_skills(text: str) -> set:
    """Simple tokenizer for skill phrases: split on commas and whitespace, lower-case."""
    if not text:
        return set()
    parts = [p.strip().lower() for p in text.replace('/', ',').split(',') if p.strip()]
    tokens = set()
    for p in parts:
        tokens.add(p)
        for tok in p.split():
            tokens.add(tok)
    return tokens


def _best_required_skills_for_goal(goal: str, required_map: Optional[Dict[str, List[str]]]) -> List[str]:
    """Find required skills list given a career goal, with simple substring matching."""
    if not goal or not required_map:
        return []
    key = goal.strip().lower()
    if key in required_map:
        return required_map[key]
    for k in required_map.keys():
        if k in key or key in k:
            return required_map[k]
    return []


def recommend(mentee_skills: str,
              mentee_career: str,
              mentee_location: str,
              mentors: List[Dict],
              required_skills_map: Optional[Dict[str, List[str]]] = None,
              top_n: int = 5,
              weights: Optional[Dict[str, float]] = None,
              location_bonus: float = 0.08,
              fairness_strength: float = 0.12) -> List[Dict]:
    """
    Content-based + hybrid recommendation for mentors.

    Returns top_n mentors sorted by final_score. Each result contains:
      - name, career, location
      - final_score (0..1)
      - explanation: human-readable breakdown
      - components: numeric breakdown for UI/debugging

    Components and default weights:
      - skill_similarity (TF-IDF cosine): default weight 0.6
      - skill_gap_coverage: default weight 0.25
      - career_alignment: default weight 0.05
      - geo bonus: default weight 0.1 (applied as binary/soft bonus)

    Fairness: mild penalty for mentors from over-represented locations.
    Effectiveness: mentor-specified multiplier applied at the end.
    """

    default_weights = {
        'skill_similarity': 0.6,
        'skill_gap_coverage': 0.25,
        'career_alignment': 0.05,
        'geo': 0.1,
    }
    if weights:
        cfg = {**default_weights, **weights}
    else:
        cfg = default_weights

    mentor_texts = [m.get('skills', '') for m in mentors]
    mentee_text = mentee_skills or ''

    vectorizer = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b", stop_words='english')
    try:
        X = vectorizer.fit_transform(mentor_texts + [mentee_text])
        mentor_vecs = X[:-1]
        mentee_vec = X[-1]
        sim_scores = cosine_similarity(mentee_vec, mentor_vecs)[0]
    except Exception:
        sim_scores = [0.0] * len(mentors)

    required = _best_required_skills_for_goal(mentee_career, required_skills_map)
    required_set = set([s.lower() for s in required])
    mentee_tokens = _tokenize_skills(mentee_skills)
    missing_skills = required_set - set([t.lower() for t in mentee_tokens]) if required_set else set()

    loc_counts = {}
    for m in mentors:
        loc = (m.get('location') or '').strip().lower()
        loc_counts[loc] = loc_counts.get(loc, 0) + 1
    max_freq = max(loc_counts.values()) if loc_counts else 1

    results = []
    for idx, m in enumerate(mentors):
        mentor_tokens = _tokenize_skills(m.get('skills', ''))
        mentor_tokens_lc = set([t.lower() for t in mentor_tokens])

        skill_similarity = float(sim_scores[idx]) if sim_scores is not None else 0.0

        if missing_skills:
            covered = len(mentor_tokens_lc & set([s.lower() for s in missing_skills]))
            coverage_frac = covered / max(1, len(missing_skills))
        else:
            coverage_frac = 0.0

        mentee_goal_norm = (mentee_career or '').strip().lower()
        mentor_career_norm = (m.get('career') or '').strip().lower()
        career_align = 1.0 if (mentee_goal_norm and (mentee_goal_norm in mentor_career_norm or mentor_career_norm in mentee_goal_norm)) else 0.0

        mentee_loc_norm = (mentee_location or '').strip().lower()
        mentor_loc_norm = (m.get('location') or '').strip().lower()
        geo_bonus = 0.0
        if mentee_loc_norm and mentor_loc_norm and mentee_loc_norm == mentor_loc_norm:
            geo_bonus = 1.0
        elif 'remote' in mentee_loc_norm and 'remote' in mentor_loc_norm:
            geo_bonus = 0.8

        comp_skill = cfg['skill_similarity'] * skill_similarity
        comp_gap = cfg['skill_gap_coverage'] * coverage_frac
        comp_career = cfg['career_alignment'] * career_align
        comp_geo = cfg['geo'] * geo_bonus

        raw_score = comp_skill + comp_gap + comp_career + comp_geo
        raw_score = max(0.0, min(1.0, raw_score))

        freq = loc_counts.get(mentor_loc_norm, 1)
        fairness_penalty = fairness_strength * (freq / max_freq)
        fairness_multiplier = max(0.0, 1.0 - fairness_penalty)

        effectiveness = float(m.get('effectiveness', 1.0))

        adjusted = raw_score * fairness_multiplier * effectiveness
        final_score = max(0.0, min(1.0, adjusted))

        explanation = (
            f"Components -> skill_similarity: {skill_similarity:.3f} (w={cfg['skill_similarity']}); "
            f"skill_gap_coverage: {coverage_frac:.2f} (w={cfg['skill_gap_coverage']}); "
            f"career_alignment: {career_align:.0f} (w={cfg['career_alignment']}); "
            f"geo_bonus: {geo_bonus:.2f} (w={cfg['geo']}); "
            f"fairness_multiplier: {fairness_multiplier:.3f}; effectiveness: {effectiveness:.2f}."
        )

        results.append({
            'name': m.get('name'),
            'career': m.get('career'),
            'location': m.get('location'),
            'final_score': round(final_score, 3),
            'explanation': explanation,
            'components': {
                'skill_similarity': round(skill_similarity, 3),
                'skill_gap_coverage': round(coverage_frac, 3),
                'career_alignment': round(career_align, 3),
                'geo_bonus': round(geo_bonus, 3),
                'raw_score': round(raw_score, 3),
                'fairness_multiplier': round(fairness_multiplier, 3),
                'effectiveness': round(effectiveness, 3),
            }
        })

    results.sort(key=lambda r: (r['final_score'], r['components']['raw_score']), reverse=True)

    return results[:top_n]

