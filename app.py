from flask import Flask, render_template_string, request

app = Flask(__name__)

# Sample data only. We'll replace it with real schemes later.
SCHEMES = [
    {"name": "Sample Student Scheme", "min_age": 16, "max_age": 25, "max_income": 250000},
    {"name": "Sample Senior Scheme", "min_age": 60, "max_age": 120, "max_income": 300000},
]

PAGE = """
<h1>Government Scheme Eligibility</h1>
<form method="post">
  Age: <input type="number" name="age" min="0" required>
  Annual family income: <input type="number" name="income" min="0" required>
  <button>Check</button>
</form>
{% if results is not none %}
  <ul>{% for s in results %}<li>{{ s.name }}</li>{% else %}<li>No matches</li>{% endfor %}</ul>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    results = None
    if request.method == "POST":
        age = int(request.form["age"])
        income = int(request.form["income"])
        results = [s for s in SCHEMES
                   if s["min_age"] <= age <= s["max_age"] and income <= s["max_income"]]
    return render_template_string(PAGE, results=results)

if __name__ == "__main__":
    app.run(debug=True)