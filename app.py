from flask import Flask, request, jsonify, render_template_string
import os
from groq import Groq

app = Flask(__name__)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ugbomatics AI Tutor</title>
<link rel="icon" href="/logo.svg">
<link rel="manifest" href="/manifest.json">
<meta name="theme-color" content="#c40000">
<style>
body{font-family:Arial;margin:0;background:#111;color:white}
header{background:#c40000;padding:15px;text-align:center}
header h2{margin:0}
header p{margin:3px;font-size:13px}
#chat{height:72vh;overflow-y:auto;padding:15px}
.msg{padding:10px 13px;margin:8px 0;border-radius:15px;max-width:85%;line-height:1.5;white-space:pre-wrap}
.me{background:#c40000;margin-left:auto}
.ai{background:#2a2a2a}
#box{display:flex;padding:10px;gap:8px;background:#1b1b1b}
#q{flex:1;padding:13px;border-radius:25px;border:none;font-size:16px}
button{background:#c40000;color:white;border:none;padding:0 20px;border-radius:25px;font-size:16px}
</style>
</head>
<body>
<header>
<h2>Ugbomatics AI Tutor</h2>
<p>Created by Okoli Ugbomatics</p>
</header>
<div id="chat">
<div class="msg ai">Hello! Ask me any school question.</div>
</div>
<div id="box">
<input id="q" placeholder="Ask any question..." onkeydown="if(event.key=='Enter')ask()">
<button onclick="ask()">Ask</button>
</div>
<script>
async function ask(){
let input=document.getElementById('q');
let q=input.value.trim();
if(!q)return;
let chat=document.getElementById('chat');
chat.innerHTML+='<div class="msg me">'+q+'</div>';
input.value='';
chat.innerHTML+='<div class="msg ai" id="wait">Thinking...</div>';
chat.scrollTop=chat.scrollHeight;
let r=await fetch('/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({q:q})});
let d=await r.json();
document.getElementById('wait').innerText=d.a;
chat.scrollTop=chat.scrollHeight;
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/ask", methods=["POST"])
def ask():
    q = request.json.get("q")
    chat = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role":"system","content":"You are Ugbomatics AI Tutor, created by Okoli Ugbomatics. Teach all levels, Nursery to PhD, all subjects. Give short, simple answers."},
            {"role":"user","content":q}
        ]
    )
    return jsonify({"a": chat.choices[0].message.content})
@app.route("/logo.svg")
def logo():
 @app.route("/logo.svg")
def logo():
    svg = [STRIPPED 220 bytes]
    return svg, 200, {"Content-Type": "image/svg+xml"}
    return svg, 200, {"Content-Type": "image/svg+xml"}

@app.route("/manifest.json")
def manifest():
    return jsonify({"name":"Ugbomatics AI Tutor","short_name":"Ugbomatics","start_url":"/","display":"standalone","background_color":"#111111","theme_color":"#c40000","icons":[{"src":"/logo.svg","sizes":"any","type":"image/svg+xml"}]})
app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
