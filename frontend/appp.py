from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

HTML = """
<h2>🎮 Guess the Number (1–10)</h2>

<form method="GET">
    <input name="number" placeholder="Enter number" required/>
    <button type="submit">Guess</button>
</form>

<h3>{{result}}</h3>
"""

@app.route('/', methods=['GET'])
def home():
    result = ""
    number = request.args.get("number")

    if number:
        try:
            response = requests.get(f"http://backend:5000/guess?number={number}")
            result = response.text
        except:
            result = "⚠️ Backend service not reachable"

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=3000)