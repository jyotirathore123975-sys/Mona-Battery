from flask import Flask, request, session, redirect

app = Flask(__name__)
app.secret_key = "mona_battery_secret_123"

users = {}  # mobile: {name, password}

STYLE = """
<style>
body{font-family:Arial;margin:0;background:#f4f6f8;text-align:center}
.header{background:#111;color:white;padding:25px}
.btn{display:inline-block;background:#25D366;color:white;padding:14px 25px;
border-radius:10px;text-decoration:none;font-weight:bold;margin:8px}
.btn2{background:#111}
.card{background:white;margin:15px;padding:20px;border-radius:15px}
input{width:85%;padding:14px;margin:8px;border:1px solid #ccc;border-radius:10px;font-size:16px}
button{width:90%;padding:14px;background:#111;color:white;border:none;border-radius:10px;font-size:16px}
</style>
"""

@app.route("/")
def home():
    if "mobile" in session:
        name = users[session["mobile"]]["name"]
        top = f"<p>Namaste, <b>{name}</b></p><a class='btn btn2' href='/logout'>Logout</a>"
    else:
        top = "<a class='btn btn2' href='/login'>Login</a><a class='btn btn2' href='/register'>Register</a>"

    return STYLE + f"""
    <div class="header"><h1>Mona Battery</h1><p>Battery | Inverter | Repair</p>{top}</div>

    <div class="card"><h2>Battery Charging</h2>
    <p>Car, Bike, Inverter Battery Charging</p>
    <a class="btn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20Charging%20karwani%20hai">Learn More - WhatsApp</a></div>

    <div class="card"><h2>Inverter Repair</h2>
    <p>Inverter Repair aur Service</p>
    <a class="btn" href="https://wa.me/919424460357?text=Mujhe%20Inverter%20Repair%20karwana%20hai">Learn More - WhatsApp</a></div>

    <a class="btn" href="https://wa.me/919424460357">WhatsApp Karo - 9424460357</a>
    """

@app.route("/register", methods=["GET","POST"])
def register():
    msg = ""
    if request.method == "POST":
        name = request.form["name"]
        mobile = request.form["mobile"]
        password = request.form["password"]
        if mobile in users:
            msg = "Ye number pehle se register hai, Login karo"
        else:
            users[mobile] = {"name": name, "password": password}
            session["mobile"] = mobile
            return redirect("/")
    return STYLE + f"""
    <div class="header"><h2>Register Karo</h2></div>
    <div class="card"><p style="color:red">{msg}</p>
    <form method="post">
    <input name="name" placeholder="Apna Naam" required><br>
    <input name="mobile" placeholder="Mobile Number" required><br>
    <input name="password" type="password" placeholder="Password Banao" required><br>
    <button>Account Banao</button></form>
    <p>Pehle se account hai? <a href="/login">Login karo</a></p></div>
    """

@app.route("/login", methods=["GET","POST"])
def login():
    msg = ""
    if request.method == "POST":
        mobile = request.form["mobile"]
        password = request.form["password"]
        if mobile in users and users[mobile]["password"] == password:
            session["mobile"] = mobile
            return redirect("/")
        msg = "Mobile number ya password galat hai"
    return STYLE + f"""
    <div class="header"><h2>Login Karo</h2></div>
    <div class="card"><p style="color:red">{msg}</p>
    <form method="post">
    <input name="mobile" placeholder="Mobile Number" required><br>
    <input name="password" type="password" placeholder="Password" required><br>
    <button>Login</button></form>
    <p>Account nahi hai? <a href="/register">Register karo</a></p></div>
    """

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
