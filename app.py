from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>JARVIS AI</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
    </head>
    <body style="text-align:center; padding-top:80px; font-family:Arial;">
        <h1>🤖 JARVIS AI</h1>
        <p>Your Personal AI Assistant</p>
        <button>🎙️ Talk to JARVIS</button>
    </body>
    </html>
    """

app.run(host="0.0.0.0", port=5000)
