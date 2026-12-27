import json

from flask import Flask, render_template_string, request

app = Flask(__name__)

with open("schemes.json", encoding="utf-8") as f:
    SCHEMES = json.load(f)

PAGE = """
<h1>Government Scheme Eligibility</h1>
<p>Possible matches only. Check full rules on the official site.</p>
<form method="post">
  Age: <input type="number" name="age" min="0" required>
  Annual family income: <input type="number" name="income" min="0" required>
  <button>Check</button>
</form>
{% if results is not none %}
  <ul>{% for s in results %}<li><a href="{{ s.link }}">{{ s.name }}</a></li>{% else %}<li>No matches</li>{% endfor %}</ul>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    results = None
    if request.method == "POST":
        age = int(request.form["age"])
        income = int(request.form["income"])
                results = [s for s in SCHEMES
                   if s["min_age"] <= age <= s["max_age"]
                   and (s["max_income"] is None or income <= s["max_income"])]
    return render_template_string(PAGE, results=results)

if __name__ == "__main__":
    app.run(debug=True)