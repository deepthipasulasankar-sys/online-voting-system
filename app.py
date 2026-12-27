from flask import Flask, render_template_string, request, session

app = Flask(__name__)
app.secret_key = "deepthi-secret"

votes = {"TDP": 0, "YSRCP": 0, "Janasena": 0, "BJP": 0}

HTML = """
<html><head><style>
body { font-family: Arial; background: linear-gradient(135deg, #667eea, #764ba2); margin:0; padding:20px; }
.box { background:white; max-width:650px; margin:30px auto; padding:30px; border-radius:20px; text-align:center; }
button { padding:15px 20px; margin:10px; font-size:20px; border:none; border-radius:12px; cursor:pointer; color:white; font-weight:bold; }
.tdp { background:#FFD700; color:black; }
.ysrcp { background:#1E90FF; }
.janasena { background:#FF4500; }
.bjp { background:#FF9933; }
.result { background:#f2f2f2; padding:12px; margin:10px; border-radius:10px; font-size:18px; }
.msg { color:red; font-weight:bold; font-size:18px; }
</style></head><body>
<div class="box">
<h1>🗳️ Online Voting System</h1>
<p>By Deepthi | Anantapur</p>
<h2>Nee Vote Veyi!</h2>
{% if msg %}<p class="msg">{{msg}}</p>{% endif %}
<form method="POST">
    <button name="vote" value="TDP" class="tdp">🚲 TDP - Cycle</button>
    <button name="vote" value="YSRCP" class="ysrcp">🪭 YSRCP - Fan</button>
    <button name="vote" value="Janasena" class="janasena">🥛 Janasena - Glass</button>
    <button name="vote" value="BJP" class="bjp">🪷 BJP - Lotus</button>
</form>
<h2>📊 Live Results:</h2>
{% for party, count in votes.items() %}
<div class="result"><b>{{party}}</b> : {{count}} votes</div>
{% endfor %}
</div></body></html>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    msg = ""
    if request.method == 'POST':
        if 'voted' in session:
            msg = "Nuvvu already vote vesav! Malli veyyakudadu!"
        else:
            party = request.form.get('vote')
            votes[party] += 1
            session['voted'] = True
            msg = "Vote Success! Thank You!"
    return render_template_string(HTML, votes=votes, msg=msg)

if __name__ == '__main__':
    if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port, debug=True)
