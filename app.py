import json

from flask import Flask, render_template_string, request

app = Flask(__name__)

with open("schemes.json", encoding="utf-8") as f:
    SCHEMES = json.load(f)

PAGE = """
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Scheme Finder</title>
<style>
  html { scroll-behavior: smooth; }
  body { margin: 0; font-family: "Segoe UI", Arial, sans-serif; background: #f3f6fa; color: #1f2937; }
  nav { display: flex; justify-content: space-between; padding: 16px 6%; background: #0f3460; color: white; }
  nav a { color: white; text-decoration: none; margin-left: 16px; }
  .hero { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 40px; padding: 48px 6%; background: linear-gradient(135deg, #1a5fb4, #0f3460); color: white; }
  .hero div { max-width: 420px; }
  .hero h1 { font-size: 36px; margin: 0 0 12px; }
  .hero img { width: 360px; max-width: 100%; border-radius: 12px; }
  section { max-width: 900px; margin: 32px auto; padding: 0 16px; }
  .box { background: white; padding: 24px; border-radius: 12px; box-shadow: 0 4px 16px rgba(0,0,0,.08); }
  input { display: block; width: 100%; box-sizing: border-box; padding: 12px; margin: 6px 0 16px; border: 1px solid #cbd5e1; border-radius: 8px; font-size: 16px; }
  button { width: 100%; padding: 12px; background: #1a5fb4; color: white; border: 0; border-radius: 8px; font-size: 16px; cursor: pointer; }
  .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 16px; }
  .card { background: white; padding: 18px; border-radius: 10px; border-top: 4px solid #f59e0b; box-shadow: 0 2px 8px rgba(0,0,0,.07); }
  .card a { color: #1a5fb4; }
  footer { text-align: center; padding: 24px; background: #0f3460; color: #cbd5e1; }
</style>
</head>
<body>
<nav><strong>Scheme Finder</strong><span><a href="#check">Check</a><a href="#how">How it works</a><a href="#contact">Help</a></span></nav>

<header class="hero">
  <div>
    <h1>Find government schemes for you</h1>
    <p>Enter your age and family income to see possible matches.</p>
  </div>
  <img src="/static/hero.jpg" alt="People who may benefit from welfare schemes">
</header>

<section id="check">
  <form method="post" action="#results" class="box">
    Age: <input type="number" name="age" min="0" value="{{ request.form.get('age', '') }}" required>
    Annual family income (₹): <input type="number" name="income" min="0" value="{{ request.form.get('income', '') }}" required>
        Gender:
    <select name="gender" style="display:block;width:100%;padding:12px;margin:6px 0 16px">
      <option value="">Prefer not to say</option>
      <option value="female" {% if request.form.get('gender') == 'female' %}selected{% endif %}>Female</option>
      <option value="male" {% if request.form.get('gender') == 'male' %}selected{% endif %}>Male</option>
    </select>
    <button>Check eligibility</button>
  </form>
</section>

{% if results is not none %}
<section id="results">
  <h2>{{ results|length }} possible matches</h2>
  <input id="search" placeholder="Search these results">
  <div class="grid">
    {% for s in results %}
      <div class="card"><h3>{{ s.name }}</h3><a href="{{ s.link }}" target="_blank">Read more →</a></div>
    {% else %}
      <p>No matches found.</p>
    {% endfor %}
  </div>
</section>
{% endif %}

<section id="how">
  <h2>How it works</h2>
  <div class="grid">
    <div class="card"><h3>1. Enter details</h3>Type your age and yearly family income.</div>
    <div class="card"><h3>2. Matching</h3>The app compares them with each scheme's age and income limits.</div>
    <div class="card"><h3>3. Verify and apply</h3>Check other conditions and documents on the official site.</div>
  </div>
</section>

<section id="contact">
  <h2>Official help: myScheme (Government of India)</h2>
  <div class="box">
    <p>📞 <a href="tel:01124303714">(011) 24303714</a>, 9:00 AM to 5:30 PM</p>
    <p>✉️ <a href="mailto:support-myscheme@digitalindia.gov.in">support-myscheme@digitalindia.gov.in</a></p>
    <p>🌐 <a href="https://www.myscheme.gov.in/contact">myscheme.gov.in/contact</a></p>
  </div>
</section>

<footer>Student project, not an official government website.</footer>

<script>
  const box = document.getElementById("search");
  if (box) {
    box.addEventListener("input", () => {
      const text = box.value.toLowerCase();
      document.querySelectorAll("#results .card").forEach(card => {
        card.style.display = card.textContent.toLowerCase().includes(text) ? "" : "none";
      });
    });
  }
</script>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    results = None
    if request.method == "POST":
        age = int(request.form["age"])
        income = int(request.form["income"])
        results = [s for s in SCHEMES
                   if s["min_age"] <= age <= s["max_age"]
                                     and (s["max_income"] is None or income <= s["max_income"])
                   and not (request.form.get("gender") == "male" and s.get("gender") == "female")]
    return render_template_string(PAGE, results=results)

if __name__ == "__main__":
    app.run(debug=True)