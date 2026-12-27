
from flask import Flask, request, session, redirect
app = Flask(__name__)
app.secret_key = "mona123"
users = {}

CSS = """<style>
*{box-sizing:border-box;font-family:Arial}body{margin:0;background:#06102a;color:#fff}
nav{display:flex;justify-content:space-between;align-items:center;padding:16px 18px;background:#050d24;position:sticky;top:0;z-index:5}
.logo{font-weight:900;font-size:21px}.logo span,h1 span,h2 span{color:#facc15}
.navbtn{background:#facc15;color:#000;padding:10px 16px;border-radius:25px;text-decoration:none;font-weight:900}
.hero{text-align:center;padding:42px 20px 30px;background:radial-gradient(circle at 50% 0%,#1e40af,#06102a 70%)}
.badge{display:inline-block;background:#0b1e4b;border:1px solid #facc15;color:#facc15;padding:8px 16px;border-radius:20px;font-size:13px;font-weight:bold}
h1{font-size:47px;line-height:1.05;margin:18px 0 10px}
.hero p,.card p{color:#c7d2fe;line-height:1.6}
.batterybox{width:210px;height:210px;margin:22px auto;border-radius:50%;background:radial-gradient(circle,#1d4ed8,#0a1a42);border:2px solid #facc15;display:flex;align-items:center;justify-content:center;font-size:115px;box-shadow:0 0 55px rgba(250,204,21,.45)}
.btn{display:inline-block;background:#22c55e;color:#fff;padding:16px 26px;border-radius:30px;text-decoration:none;font-weight:900;margin:6px;box-shadow:0 10px 25px rgba(34,197,94,.35)}
.yellow{background:#facc15;color:#000;box-shadow:0 10px 25px rgba(250,204,21,.3)}
.section{padding:28px 16px;text-align:center}h2{font-size:32px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;max-width:1000px;margin:20px auto}
.card{background:linear-gradient(145deg,#12265c,#0a1738);border:1px solid #2b4a96;padding:26px 22px;border-radius:24px;text-align:left}
.icon{font-size:46px}.learn{background:#facc15;color:#000;padding:11px 18px;border-radius:25px;text-decoration:none;font-weight:900;display:inline-block}
.stats{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;max-width:800px;margin:auto}
.stat{background:#0c1d47;border:1px solid #2b4a96;padding:18px;border-radius:18px;width:30%;min-width:100px}
.stat b{color:#facc15;font-size:22px;display:block}
footer{background:#030819;padding:28px;text-align:center;color:#94a3b8;line-height:1.8}
.wrap{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px;background:radial-gradient(circle at 50% 0%,#1e40af,#06102a 72%)}
.box{width:100%;max-width:420px;background:linear-gradient(160deg,#0d2154,#081636);border:1px solid #35579c;padding:34px 26px;border-radius:30px;text-align:center;box-shadow:0 25px 60px rgba(0,0,0,.55)}
.box h1{font-size:37px;margin:10px 0}
.loginbattery{width:120px;height:120px;margin:16px auto;border-radius:50%;background:radial-gradient(circle,#1d4ed8,#0a1a42);border:2px solid #facc15;display:flex;align-items:center;justify-content:center;font-size:65px;box-shadow:0 0 40px rgba(250,204,21,.45)}
input{width:100%;padding:16px;margin:8px 0;border-radius:14px;border:1px solid #35579c;background:#06102a;color:#fff;font-size:16px}
button{width:100%;padding:16px;background:#facc15;border:none;border-radius:14px;font-weight:900;font-size:17px;margin-top:10px}
a{color:#facc15;font-weight:bold}
.float{position:fixed;right:16px;bottom:16px;background:#22c55e;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:28px;text-decoration:none;z-index:5}
</style>"""

def login_page(msg=""):
    return CSS + f"""<div class="wrap"><div class="box">
    <div class="badge">⚡ WELCOME TO MONA BATTERY</div>
    <div class="loginbattery">🔋</div>
    <h1>MONA <span>BATTERY</span></h1>
    <p style="color:#c7d2fe">Power Kabhi Band Nahi Hoga<br>Login karo aur website kholo</p>
    <p style="color:#f87171">{msg}</p>
    <form method="post" action="/login">
    <input name="mobile" placeholder="📱 Mobile Number" required>
    <input name="password" type="password" placeholder="🔒 Password" required>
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
    <div class="hero"><div class="badge">⚡ Trusted Battery & Inverter Service</div>
    <h1>Power Kabhi<br><span>Band Nahi Hoga</span></h1>
    <p>Car, Bike aur Inverter Battery ki charging, repair aur service.<br>Fast kaam, sahi daam, bharosa pakka.</p>
    <div class="batterybox">🔋</div>
    <a class="btn" href="https://wa.me/919424460357?text=Mujhe%20service%20chahiye">💬 WhatsApp Karo</a>
    <a class="btn yellow" href="tel:+919424460357">📞 Call Karo</a></div>

    <div class="section"><div class="stats">
    <div class="stat"><b>Fast</b>Service</div><div class="stat"><b>Sahi</b>Daam</div><div class="stat"><b>100%</b>Bharosa</div>
    </div></div>

    <div class="section"><h2>Hamari <span>Services</span></h2><div class="grid">
    <div class="card"><div class="icon">🔋</div><h3>Battery Charging</h3><p>Car, Bike aur Inverter battery ki proper charging aur checking.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20Charging%20karwani%20hai">Learn More →</a></div>
    <div class="card"><div class="icon">⚡</div><h3>Inverter Repair</h3><p>Inverter band hai ya backup nahi de raha? Repair yahi hogi.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Inverter%20Repair%20karwana%20hai">Learn More →</a></div>
    <div class="card"><div class="icon">🚗</div><h3>Car / Bike Battery</h3><p>Nayi battery aur purani battery checking, sahi salah ke saath.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20ke%20baare%20me%20puchna%20hai">Learn More →</a></div>
    </div></div>

    <div class="section"><h2>Humse Hi <span>Kyun?</span></h2><div class="grid">
    <div class="card"><div class="icon">✅</div><h3>Pehle Checking</h3><p>Pehle problem check hogi, fir hi paisa lagega.</p></div>
    <div class="card"><div class="icon">🛠️</div><h3>Expert Kaam</h3><p>Battery aur inverter ka kaam experience ke saath.</p></div>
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
    <div class="badge">⚡ MONA BATTERY</div><div class="loginbattery">🔋</div>
    <h1>Register <span>Karo</span></h1><p style="color:#f87171">{msg}</p>
    <form method="post"><input name="name" placeholder="👤 Apna Naam" required>
    <input name="mobile" placeholder="📱 Mobile Number" required>
    <input name="password" type="password" placeholder="🔒 Password Banao" required>
    <button>Account Banao →</button></form>
    <p>Account hai? <a href="/login">Login karo</a></p></div></div>"""

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
