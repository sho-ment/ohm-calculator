from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def hello():
    return render_template("index.html")
@app.route("/profile")
def profile():
    return "<h1>プロフィール</h1>"

@app.route("/calculate", methods=["POST"])
def calculate():
    v_str = request.form.get("voltage")
    r_str = request.form.get("resistance")

    if float(r_str) == 0:
        return render_template("result.html", errormessage="エラー:抵抗値に0は入力できません")
    
    v = float(v_str)
    r = float(r_str)

    i = v/r
    w = i * v

    return render_template("result.html", v=v, r=r, i=i, w=w)