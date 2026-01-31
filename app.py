from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# ================= MOCK AI FUNCTION =================
def call_groq(prompt):
    return """
Campaign Objective:
Promote the AI-powered email marketing automation platform on LinkedIn.

Content Ideas:
1. Benefits of AI-driven email campaigns
2. Customer success stories from e-commerce brands
3. Feature highlights of automation workflows
4. Tips to increase email open and click rates
5. Free trial and onboarding guide

Ad Copies:
1. Automate your email marketing and grow faster with AI.
2. Smarter email campaigns for modern e-commerce teams.
3. Reduce manual work and boost conversions using AI.

Call To Action:
Start your free demo today.
"""

# ================= HOME PAGE =================
@app.route("/")
def index():
    return render_template("index.html")

# ================= CAMPAIGN GENERATOR =================
@app.route("/generate_campaign", methods=["POST"])
def generate_campaign():
    data = request.json

    prompt = f"""
Product: {data.get('product')}
Target Audience: {data.get('audience')}
Platform: {data.get('platform')}
"""

    result = call_groq(prompt)
    return jsonify({"result": result})

# ================= SALES PITCH GENERATOR =================
@app.route("/generate_pitch", methods=["POST"])
def generate_pitch():
    data = request.json

    return jsonify({
        "result": """
30-Second Elevator Pitch:
Our cloud-based inventory management system helps large retail enterprises maintain accurate stock levels across all stores in real time.

Value Proposition:
Reduce stockouts, optimize inventory costs, and improve operational efficiency using real-time analytics.

Key Differentiators:
1. Real-time inventory tracking
2. AI-powered demand forecasting
3. Seamless ERP integration

Call To Action:
Schedule a personalized product demo.
"""
    })

# ================= LEAD SCORING =================
@app.route("/score_lead", methods=["POST"])
def score_lead():
    data = request.json

    return jsonify({
        "result": """
Lead Score: 85/100

Reasoning:
The lead has a strong budget, clear business need, and high urgency, indicating high purchase intent.

Conversion Probability:
Approximately 80%

Recommended Action:
Immediate follow-up with a tailored proposal.
"""
    })

# ================= RUN APPLICATION =================
if __name__ == "__main__":
    app.run(debug=True)
