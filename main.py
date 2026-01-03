from flask import Flask , request , jsonify, render_template
from google import genai
client=genai.Client(api_key="AIzaSyBgX_MFpdpt7AMA6-XsaSE43FffBxaCTLQ")

app=Flask(__name__)
  
@app.route('/')
def home():
    return render_template("index.html") 


@app.route("/chat",methods=["POST"])
def chat():
    prompt=request.json["message"]
    response= client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return jsonify({"reply": response.text})

app.run(port=8000)