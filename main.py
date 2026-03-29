from flask import Flask, request, render_template_string
import google.generativeai as genai

app = Flask(__name__)

genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-pro")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Study Helper AI</title>
</head>
<body style="font-family: Arial; text-align: center; margin-top: 50px;">
    <h1>📚 Study Helper AI</h1>
    
    <form method="POST">
        <input type="text" name="topic" placeholder="Enter topic" required style="padding:10px; width:300px;">
        <br><br>
        <button type="submit" style="padding:10px 20px;">Explain</button>
    </form>

    {% if result %}
        <h2>Result:</h2>
        <p style="width:60%; margin:auto;">{{ result }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        topic = request.form["topic"]
        prompt = f"Explain {topic} simply with 3 points and 1 example"
        response = model.generate_content(prompt)
        result = response.text

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
