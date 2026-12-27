 from flask import Flask, request, session, redirect

app = Flask(__name__)
app.secret_key = "mona_battery_secret_123"
users = {}

CSS = """
<style>
*{box-sizing:border-box;font-family:Arial}
body{margin:0;background:#071126;color:#fff}
nav{display:flex;justify-content:space-between;align-items:center;padding:15px 18px;background:#050b1d;position:sticky;top:0;z-index:5}
.logo{font-size:21px;font-weight:900}.logo span{color:#facc15}
.navbtn{background:#facc15;color:#000;padding:9px 15px;border-radius:25px;text-decoration:none;font-weight:bold;font-size:14px}
.hero{padding:42px 20px 30px;text-align:center;background:radial-gradient(circle at 50% 0%,#1d4ed8,#071126 68%)}
.badge{display:inline-block;border:1px solid #facc15;color:#facc15;padding:7px 14px;border-radius:20px;font-size:13px;font-weight:bold}
h1{font-size:44px;line-height:1.05;margin:18px 0 8px}h1 span{color:#facc15}
.hero p{color:#cbd5e1;line-height:1.5}
.battery{font-size:95px;margin:12px;filter:drop-shadow(0 15px 25px rgba(250,204,21,.35))}
.btn{display:inline-block;background:#22c55e;color:#fff;padding:15px 24px;border-radius:30px;text-decoration:none;font-weight:900;margin:6px}
.btn.yellow{background:#facc15;color:#000}
.section{padding:26px 16px;text-align:center}.section h2{font-size:30px}.section h2 span{color:#facc15}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:15px;max-width:1000px;margin:auto}
.card{background:linear-gradient(145deg,#12244d,#0a1730);border:1px solid #29457f;padding:24px;border-radius:22px;text-align:left}
.icon{font-size:42px}.card p{color:#aebbd3;line-height:1.5}
.learn{display:inline-block;background:#facc15;color:#000;padding:11px 18px;border-radius:25px;font-weight:900;text-decoration:none}
.stats{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.stat{background:#0d1c3d;border:1px solid #29457f;padding:16px;border-radius:16px;width:30%;min-width:100px}
.stat b{color:#facc15;font-size:21px;display:block}
footer{background:#040916;padding:26px;text-align:center;color:#94a3b8;line-height:1.7}
.float{position:fixed;right:16px;bottom:16px;background:#22c55e;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:28px;text-decoration:none}
.loginwrap{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px;background:radial-gradient(circle at top,#1d4ed8,#071126 70%)}
.formbox{width:100%;max-width:420px;background:rgba(10,23,48,.96);border:1px solid #29457f;padding:30px 24px;border-radius:26px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.45)}
.formbox h1{font-size:34px}
input{width:100%;padding:15px;margin:8px 0;border-radius:13px;border:1px solid #334155;background:#071126;color:#fff;font-size:16px}
button{width:100%;padding:15px;background:#facc15;border:none;border-radius:13px;font-weight:900;font-size:16px;margin-top:8px}
a{color:#facc15}
</style>
"""

def login_page(msg=""):
    return CSS + f"""
    <div class="loginwrap"><div class="formbox">
    <div style="font-size:55px">🔋</div>
    <h1>MONA <span style="color:#facc15">BATTERY</span></h1>
    <p style="color:#cbd5e1">Power Kabhi Band Nahi Hoga<br>Pehle Login karo, fir website khulegi</p>
    <p style="color:#f87171">{msg}</p>
    <form method="post" action="/login">
      <input name="mobile" placeholder="Mobile Number" required>
      <input name="password" type="password" placeholder="Password" required>
      <button>Login Karo →</button>
    </form>
    <p>Account nahi hai? <a href="/register">Register karo</a></p>
    <a class="btn" href="https://wa.me/919424460357">💬 WhatsApp: 9424460357</a>
    </div></div>
    """

@app.route("/")
def home():
    if "mobile" not in session:
        return redirect("/login")
    name = users.get(session["mobile"], {}).get("name", "Customer")
    return CSS + f"""
    <nav><div class="logo">🔋 MONA <span>BATTERY</span></div>
    <div><span>Namaste, <b>{name}</b></span> <a class="navbtn" href="/logout">Logout</a></div></nav>

    <div class="hero">
      <div class="badge">⚡ Trusted Battery & Inverter Service</div>
      <h1>Power Kabhi<br><span>Band Nahi Hoga</span></h1>
      <p>Car, Bike aur Inverter Battery ki charging, repair aur service.<br>Fast kaam, sahi daam, bharosa pakka.</p>
      <div class="battery">🔋</div><br>
      <a class="btn" href="https://wa.me/919424460357?text=Namaste%2C%20mujhe%20service%20chahiye">💬 WhatsApp Karo</a>
      <a class="btn yellow" href="tel:+919424460357">📞 Call Karo</a>
    </div>

    <div class="section"><div class="stats">
      <div class="stat"><b>Fast</b>Service</div>
      <div class="stat"><b>Sahi</b>Daam</div>
      <div class="stat"><b>100%</b>Bharosa</div>
    </div></div>

    <div class="section"><h2>Hamari <span>Services</span></h2><div class="grid">
      <div class="card"><div class="icon">🔋</div><h3>Battery Charging</h3>
      <p>Car, Bike aur Inverter battery ki proper charging aur checking.</p>
      <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20Charging%20karwani%20hai">Learn More →</a></div>

      <div class="card"><div class="icon">⚡</div><h3>Inverter Repair</h3>
      <p>Inverter band hai ya backup nahi de raha? Repair yahi hogi.</p>
      <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Inverter%20Repair%20karwana%20hai">Learn More →</a></div>

      <div class="card"><div class="icon">🚗</div><h3>Car / Bike Battery</h3>
      <p>Nayi battery aur purani battery checking, sahi salah ke saath.</p>
      <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Car%20Bike%20Battery%20ke%20baare%20me%20puchna%20hai">Learn More →</a></div>
    </div></div>

    <div class="section"><h2>Humse Hi <span>Kyun?</span></h2><div class="grid">
      <div class="card"><div class="icon">✅</div><h3>Pehle Checking</h3><p>Pehle problem check hogi, fir hi paisa lagega.</p></div>
      <div class="card"><div class="icon">🛠️</div><h3>Expert Kaam</h3><p>Battery aur inverter ka kaam experience ke saath.</p></div>
      <div class="card"><div class="icon">💬</div><h3>Ek Tap Order</h3><p>WhatsApp dabao, seedha baat ho jayegi.</p></div>
    </div></div>

    <footer><b style="color:#fff">MONA BATTERY</b><br>📞 9424460357<br>Subah se Raat tak Service</footer>
    <a class="float" href="https://wa.me/919424460357">💬</a>
    """

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        mobile, password = request.form["mobile"], request.form["password"]
        if mobile in users and users[mobile]["password"] == password:
            session["mobile"] = mobile
            return redirect("/")
        return login_page("Mobile number ya password galat hai. Pehle Register karo.")
    if "mobile" in session:
        return redirect("/")
    return login_page()

@app.route("/register", methods=["GET","POST"])
def register():
    msg = ""
    if request.method == "POST":
        name, mobile, password = request.form["name"], request.form["mobile"], request.form["password"]
        if mobile in users:
            msg = "Ye number pehle se register hai, Login karo"
        else:
            users[mobile] = {"name": name, "password": password}
            session["mobile"] = mobile
            return redirect("/")
    return CSS + f"""
    <div class="loginwrap"><div class="formbox">
    <div style="font-size:55px">🔋</div><h1>Register <span style="color:#facc15">Karo</span></h1>
    <p style="color:#f87171">{msg}</p>
    <form method="post">
      <input name="name" placeholder="Apna Naam" required>
      <input name="mobile" placeholder="Mobile Number" required>
      <input name="password" type="password" placeholder="Password Banao" required>
      <button>Account Banao →</button>
    </form><p>Account hai? <a href="/login">Login karo</a></p>
    </div></div>
    """

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
