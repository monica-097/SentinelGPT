from flask import Flask, request
from services.password_analyzer import password_risk_score

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        password = request.form.get("password")
        risk = password_risk_score(password)
        return f"<h2>Password Risk Score: {risk}</h2>"
    
    return '''
        <h1>SentinelGPT - Password Analyzer</h1>
        <form method="POST">
            <input type="text" name="password" placeholder="Enter password">
            <button type="submit">Check</button>
        </form>
    '''

if __name__ == "__main__":
    app.run(debug=True)