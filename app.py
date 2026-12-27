import json

from flask import Flask, render_template_string, request

app = Flask(__name__)

with open("schemes.json", encoding="utf-8") as f:
    SCHEMES = json.load(f)

PAGE = """
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  body { font-family: Arial, sans-serif; max-width: 600px; margin: 40px auto; padding: 0 16px; }
  input { display: block; width: 100%; box-sizing: border-box; padding: 10px; margin: 6px 0 14px; }
  button { padding: 10px 24px; background: #1a5fb4; color: white; border: 0; border-radius: 6px; }
  li { border: 1px solid #ddd; border-radius: 6px; padding: 10px; margin: 8px 0; list-style: none; }
  ul { padding: 0; }
</style>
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
<script>
  const list = document.querySelector("ul");
  if (list) {
    const box = document.createElement("input");
    box.placeholder = "Search these results";
    list.before(box);
    box.addEventListener("input", () => {
      const text = box.value.toLowerCase();
      list.querySelectorAll("li").forEach(item => {
        item.style.display = item.textContent.toLowerCase().includes(text) ? "" : "none";
      });
    });
  }
</script>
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