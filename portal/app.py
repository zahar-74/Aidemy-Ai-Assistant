import os
from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Aidemy Student Portal</title>
    <style>
        body { font-family: Arial; max-width: 800px; margin: 50px auto; padding: 20px; }
        h1 { color: #34a853; }
        .card { background: #f5f5f5; padding: 20px; margin: 20px 0; border-radius: 8px; }
        select, input, button { padding: 10px; margin: 10px 0; width: 100%%; max-width: 300px; }
        .output { background: #e6f4ea; padding: 20px; border-radius: 8px; white-space: pre-wrap; margin-top: 20px; }
        button { background: #34a853; color: white; border: none; cursor: pointer; }
    </style>
</head>
<body>
    <h1>🎓 Aidemy Student Portal</h1>
    <div class="card">
        <h2>Generate Teaching Plan</h2>
        <form method="POST">
            <label>Year:</label>
            <select name="year">
                <option value="5">Year 5</option>
                <option value="6">Year 6</option>
                <option value="7">Year 7</option>
            </select><br>
            <label>Subject:</label>
            <select name="subject">
                <option value="Mathematics">Mathematics</option>
                <option value="English">English</option>
                <option value="Science">Science</option>
                <option value="Computer Science">Computer Science</option>
            </select><br>
            <label>Topic:</label>
            <input type="text" name="topic" placeholder="e.g., Geometry, Fractions"><br>
            <button type="submit">Generate Plan</button>
        </form>
        {% if plan %}
        <div class="output"><h3>Your Teaching Plan:</h3><pre>{{ plan }}</pre></div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    plan = None
    if request.method == 'POST':
        year = request.form['year']
        subject = request.form['subject']
        topic = request.form.get('topic', '')
        plan = f"""
Teaching Plan for Year {year} {subject} - {topic}

Week 1: Introduction
- Day 1: Introduction to {topic}
- Day 2: Basic concepts
- Day 3: Practice exercises
- Day 4: Group activities
- Day 5: Review

Week 2: Building Skills
- Day 6: Advanced concepts
- Day 7: Problem solving
- Day 8: Applications
- Day 9: Peer teaching
- Day 10: Assessment

Week 3: Mastery
- Day 11: Complex problems
- Day 12: Project work
- Day 13: Presentations
- Day 14: Final assessment
- Day 15: Review
"""
    return render_template_string(HTML_TEMPLATE, plan=plan)

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8081))
    app.run(debug=True, host="0.0.0.0", port=port)
