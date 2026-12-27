from flask import Flask, request, session, redirect
app = Flask(__name__)
app.secret_key = "mona123"
users = {}

CSS = """<style>
*{box-sizing:border-box;font-family:Arial}body{margin:0;background:#071126;color:#fff}
nav{display:flex;justify-content:space-between;padding:15px;background:#050b1d;position:sticky;top:0}
.logo{font-weight:900;font-size:20px}.logo span,h1 span,h2 span{color:#facc15}
.navbtn,.learn{background:#facc15;color:#000;padding:10px 16px;border-radius:25px;text-decoration:none;font-weight:900}
.hero{text-align:center;padding:45px 20px;background:radial-gradient(circle at top,#1d4ed8,#071126 70%)}
h1{font-size:44px;line-height:1.05}.hero p,.card p{color:#cbd5e1;line-height:1.5}
.btn{display:inline-block;background:#22c55e;color:#fff;padding:15px 24px;border-radius:30px;text-decoration:none;font-weight:900;margin:6px}
.yellow{background:#facc15;color:#000}
.section{padding:25px 16px;text-align:center}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:15px;max-width:1000px;margin:auto}
.card{background:#0d1c3d;border:1px solid #29457f;padding:24px;border-radius:22px;text-align:left}
.icon{font-size:42px}footer{background:#040916;padding:25px;text-align:center;color:#94a3b8}
.wrap{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px;background:radial-gradient(circle at top,#1d4ed8,#071126 70%)}
.box{width:100%;max-width:420px;background:#0a1730;border:1px solid #29457f;padding:30px 24px;border-radius:26px;text-align:center}
input{width:100%;padding:15px;margin:8px 0;border-radius:13px;border:1px solid #334155;background:#071126;color:#fff;font-size:16px}
button{width:100%;padding:15px;background:#facc15;border:none;border-radius:13px;font-weight:900;font-size:16px}
a{color:#facc15}.float{position:fixed;right:16px;bottom:16px;background:#22c55e;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:28px;text-decoration:none}
</style>"""

def login_page(msg=""):
    return CSS + f"""<div class="wrap"><div class="box">
    <div style="font-size:55px">🔋</div><h1>MONA <span>BATTERY</span></h1>
    <p>Power Kabhi Band Nahi Hoga<br>Pehle Login karo</p><p style="color:#f87171">{msg}</p>
    <form method="post" action="/login">
    <input name="mobile" placeholder="Mobile Number" required>
    <input name="password" type="password" placeholder="Password" required>
    <button>Login Karo →</button></form>
    <p>Account nahi hai? <a href="/register">Register karo</a></p>
    <a class="btn" href="https://wa.me/919424460357">💬 WhatsApp 9424460357</a>
    </div></div>"""

@app.route("/")
def home():
    if "mobile" not in session:
        return redirect("/login")
    name = users.get(session["mobile"], {}).get("name", "Customer")
    return CSS + f"""
    <nav><div class="logo">🔋 MONA <span>BATTERY</span></div>
    <div>Namaste, <b>{name}</b> <a class="navbtn" href="/logout">Logout</a></div></nav>
    <div class="hero"><p style="color:#facc15;font-weight:bold">⚡ Trusted Battery & Inverter Service</p>
    <h1>Power Kabhi<br><span>Band Nahi Hoga</span></h1>
    <p>Car, Bike aur Inverter Battery ki charging, repair aur service.<br>Fast kaam, sahi daam, bharosa pakka.</p>
    <div style="font-size:95px">🔋</div>
    <a class="btn" href="https://wa.me/919424460357?text=Mujhe%20service%20chahiye">💬 WhatsApp Karo</a>
    <a class="btn yellow" href="tel:+919424460357">📞 Call Karo</a></div>

    <div class="section"><h2>Hamari <span>Services</span></h2><div class="grid">
    <div class="card"><div class="icon">🔋</div><h3>Battery Charging</h3><p>Car, Bike aur Inverter battery charging aur checking.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20Charging%20karwani%20hai">Learn More →</a></div>
    <div class="card"><div class="icon">⚡</div><h3>Inverter Repair</h3><p>Inverter band hai ya backup nahi de raha? Repair yahi hogi.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Inverter%20Repair%20karwana%20hai">Learn More →</a></div>
    <div class="card"><div class="icon">🚗</div><h3>Car / Bike Battery</h3><p>Nayi battery aur purani battery checking.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20ke%20baare%20me%20puchna%20hai">Learn More →</a></div>
    </div></div>

    <div class="section"><h2>Humse Hi <span>Kyun?</span></h2><div class="grid">
    <div class="card"><div class="icon">✅</div><h3>Pehle Checking</h3><p>Pehle problem check hogi, fir paisa lagega.</p></div>
    <div class="card"><div class="icon">🛠️</div><h3>Expert Kaam</h3><p>Experience ke saath sahi kaam.</p></div>
    <div class="card"><div class="icon">💬</div><h3>Ek Tap Order</h3><p>WhatsApp dabao, seedha baat ho jayegi.</p></div>
    </div></div>
    <footer><b style="color:#fff">MONA BATTERY</b><br>📞 9424460357<br>Subah se Raat tak Service</footer>
    <a class="float" href="https://wa.me/919424460357">💬</a>"""

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        m, p = request.form["mobile"], request.form["password"]
        if m in users and users[m]["password"] == p:
            session["mobile"] = m
            return redirect("/")
        return login_page("Galat hai, pehle Register karo")
    return redirect("/") if "mobile" in session else login_page()

@app.route("/register", methods=["GET","POST"])
def register():
    msg = ""
    if request.method == "POST":
        n, m, p = request.form["name"], request.form["mobile"], request.form["password"]
        if m in users:
            msg = "Ye number pehle se register hai"
        else:
            users[m] = {"name": n, "password": p}
            session["mobile"] = m
            return redirect("/")
    return CSS + f"""<div class="wrap"><div class="box">
    <div style="font-size:55px">🔋</div><h1>Register <span>Karo</span></h1>
    <p style="color:#f87171">{msg}</p><form method="post">
    <input name="name" placeholder="Apna Naam" required>
    <input name="mobile" placeholder="Mobile Number" required>
    <input name="password" type="password" placeholder="Password Banao" required>
    <button>Account Banao →</button></form>
    <p>Account hai? <a href="/login">Login karo</a></p></div></div>"""

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
