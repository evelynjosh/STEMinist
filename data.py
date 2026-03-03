"""
In-memory sample data for STEMinist demo.
Includes sample mentors and required skills per career role.
"""

REQUIRED_SKILLS = {
    'data scientist': ['python', 'machine learning', 'statistics', 'pandas', 'data analysis'],
    'software engineer': ['programming', 'algorithms', 'data structures', 'system design', 'testing'],
    'research scientist': ['python', 'research', 'deep learning', 'tensorflow', 'publishing'],
    'devops engineer': ['aws', 'docker', 'kubernetes', 'ci/cd', 'infrastructure'],
    'product manager': ['product management', 'user research', 'roadmap', 'stakeholder management'],
}


MENTORS = [
    {
        'name': 'Dr. Aisha Thompson',
        'career': 'Data Scientist',
        'location': 'New York',
        'skills': 'python, machine learning, pandas, scikit-learn, statistics, data analysis',
        'effectiveness': 1.05,
    },
    {
        'name': 'Mariana Lopez',
        'career': 'Software Engineer',
        'location': 'San Francisco',
        'skills': 'python, javascript, react, node.js, api design, testing',
        'effectiveness': 1.0,
    },
    {
        'name': 'Priya Patel',
        'career': 'Research Scientist',
        'location': 'Boston',
        'skills': 'deep learning, tensorflow, python, research, publishing',
        'effectiveness': 1.08,
    },
    {
        'name': 'Lina Chen',
        'career': 'DevOps Engineer',
        'location': 'Remote',
        'skills': 'aws, docker, kubernetes, ci/cd, terraform, cloud',
        'effectiveness': 0.95,
    },
    {
        'name': 'Sofia Garcia',
        'career': 'Product Manager',
        'location': 'New York',
        'skills': 'product management, user research, roadmap, stakeholder management',
        'effectiveness': 1.02,
    },
]


def add_mentor(name: str, skills: str, career: str, location: str, effectiveness: float = 1.0):
    """Append a new mentor to the in-memory list.

    Effectiveness is clamped to [0.0, 1.5] for safety.
    """
    try:
        eff = float(effectiveness)
    except Exception:
        eff = 1.0
    eff = max(0.0, min(1.5, eff))
    mentor = {
        'name': name or 'Unnamed',
        'career': career or '',
        'location': location or '',
        'skills': skills or '',
        'effectiveness': eff,
    }
    MENTORS.append(mentor)
    return mentor


def get_mentors():
    return MENTORS

