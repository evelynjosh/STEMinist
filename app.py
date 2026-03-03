from flask import Flask, render_template, request, redirect, url_for
from data import REQUIRED_SKILLS, add_mentor, get_mentors
from matching import recommend

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    results = None
    inputs = {'skills': '', 'career_goal': '', 'location': ''}

    if request.method == 'POST':
        inputs['skills'] = request.form.get('skills', '').strip()
        inputs['career_goal'] = request.form.get('career_goal', '').strip()
        inputs['location'] = request.form.get('location', '').strip()

        if inputs['skills']:
            all_mentors = get_mentors()
            results_all = recommend(
                mentee_skills=inputs['skills'],
                mentee_career=inputs['career_goal'],
                mentee_location=inputs['location'],
                mentors=all_mentors,
                required_skills_map=REQUIRED_SKILLS,
                top_n=len(all_mentors) if all_mentors else 0,
            )

            results = results_all[:6]

            compatibility_threshold = 0.30
            compatible = [r for r in results_all if r['final_score'] >= compatibility_threshold]
        else:
            results = None
            compatible = []

    career_examples = list(REQUIRED_SKILLS.keys())
    current_mentors = get_mentors()
    return render_template('index.html', results=results, compatible=compatible if 'compatible' in locals() else [], inputs=inputs, career_examples=career_examples, mentors=current_mentors)


@app.route('/mentor', methods=['GET', 'POST'])
def mentor():
    message = None
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        skills = request.form.get('skills', '').strip()
        career = request.form.get('career', '').strip()
        location = request.form.get('location', '').strip()
        effectiveness = request.form.get('effectiveness', '').strip() or '1.0'

        try:
            eff = float(effectiveness)
        except Exception:
            eff = 1.0

        add_mentor(name=name, skills=skills, career=career, location=location, effectiveness=eff)
        message = f"Mentor '{name}' added — thank you!"

    return render_template('mentor.html', message=message)


if __name__ == '__main__':
    app.run(debug=True, port=5050)
