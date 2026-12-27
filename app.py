from flask import Flask, request, session, redirect
app = Flask(__name__)
app.secret_key = "mona123"
users = {}

CSS = """<style>
*{box-sizing:border-box;font-family:Arial}body{margin:0;background:#050505;color:#fff}
nav{display:flex;justify-content:space-between;align-items:center;padding:17px 18px;background:#000;border-bottom:1px solid #8a6d1f;position:sticky;top:0;z-index:5}
.logo{font-size:22px;font-weight:900;letter-spacing:2px}
.gold{background:linear-gradient(90deg,#b8860b,#f6d365,#fff2b0,#c99a1b);-webkit-background-clip:text;color:transparent}
.navbtn,.learn{background:linear-gradient(135deg,#f6d365,#b8860b);color:#000;padding:10px 16px;border-radius:25px;text-decoration:none;font-weight:900;display:inline-block}
.hero{text-align:center;padding:48px 20px 35px;background:radial-gradient(circle at 50% 0%,#3a2c07,#050505 70%)}
.badge{display:inline-block;border:1px solid #c99a1b;color:#f6d365;padding:8px 16px;border-radius:25px;font-size:12px;letter-spacing:2px;font-weight:bold}
h1{font-size:48px;line-height:1.05;margin:18px 0 10px}
.hero p,.card p{color:#d6cdb2;line-height:1.65}
.ring{width:210px;height:210px;margin:24px auto;border-radius:50%;border:2px solid #c99a1b;background:radial-gradient(circle,#241b05,#000);display:flex;align-items:center;justify-content:center;font-size:110px;box-shadow:0 0 60px rgba(201,154,27,.55)}
.btn{display:inline-block;background:#22c55e;color:#fff;padding:16px 26px;border-radius:30px;text-decoration:none;font-weight:900;margin:6px}
.goldbtn{background:linear-gradient(135deg,#f6d365,#b8860b);color:#000}
.section{padding:32px 16px;text-align:center}h2{font-size:34px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;max-width:1000px;margin:20px auto}
.card{background:linear-gradient(160deg,#171204,#090909);border:1px solid #8a6d1f;padding:27px 22px;border-radius:24px;text-align:left}
.icon{font-size:45px}
.stats{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;max-width:820px;margin:auto}
.stat{background:#0d0a03;border:1px solid #8a6d1f;padding:18px;border-radius:18px;width:30%;min-width:100px}
.stat b{color:#f6d365;font-size:22px;display:block}
.brands{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:12px;max-width:900px;margin:20px auto}
.brand{background:#0d0a03;border:1px solid #8a6d1f;color:#f6d365;padding:23px 8px;border-radius:18px;font-weight:900;font-size:19px}
.help{margin:18px;background:linear-gradient(135deg,#f6d365,#b8860b);color:#000;padding:34px 20px;border-radius:28px;text-align:center}
footer{background:#000;border-top:1px solid #8a6d1f;padding:27px;text-align:center;color:#aaa;line-height:1.8}
.wrap{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px;background:radial-gradient(circle at 50% 0%,#3a2c07,#050505 72%)}
.box{width:100%;max-width:420px;background:linear-gradient(160deg,#171204,#050505);border:1px solid #c99a1b;padding:34px 26px;border-radius:30px;text-align:center;box-shadow:0 0 55px rgba(201,154,27,.35)}
.box h1{font-size:37px;letter-spacing:2px}
.smallring{width:125px;height:125px;margin:17px auto;border-radius:50%;border:2px solid #c99a1b;background:radial-gradient(circle,#241b05,#000);display:flex;align-items:center;justify-content:center;font-size:68px;box-shadow:0 0 42px rgba(201,154,27,.5)}
input{width:100%;padding:16px;margin:8px 0;border-radius:14px;border:1px solid #8a6d1f;background:#000;color:#fff;font-size:16px}
button{width:100%;padding:16px;background:linear-gradient(135deg,#f6d365,#b8860b);border:none;border-radius:14px;font-weight:900;font-size:17px;margin-top:10px}
a{color:#f6d365;font-weight:bold}
.float{position:fixed;right:16px;bottom:16px;background:#22c55e;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:28px;text-decoration:none;z-index:5}
</style>"""

def login_page(msg=""):
    return CSS + f"""<div class="wrap"><div class="box">
    <div class="badge">⚡ WELCOME</div><div class="smallring">🔋</div>
    <h1 class="gold">MONA BATTERY</h1>
    <p style="color:#d6cdb2">Power You Can Trust<br>Login karo aur website kholo</p>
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
    <nav><div class="logo gold">MONA BATTERY</div>
    <div>Namaste, <b>{name}</b> <a class="navbtn" href="/logout">Logout</a></div></nav>

    <div class="hero"><div class="badge">BATTERY • INVERTER • SERVICE</div>
    <h1>Power You<br><span class="gold">Can Trust.</span></h1>
    <p>Car, Bike aur Inverter ke liye sahi battery, sahi service aur sahi daam.</p>
    <div class="ring">🔋</div>
    <a class="btn goldbtn" href="tel:+919424460357">📞 Call Karo</a>
    <a class="btn" href="https://wa.me/919424460357?text=Mujhe%20service%20chahiye">💬 WhatsApp Karo</a></div>

    <div class="section"><div class="stats">
    <div class="stat"><b>Fast</b>Service</div><div class="stat"><b>Sahi</b>Daam</div><div class="stat"><b>100%</b>Bharosa</div>
    </div></div>

    <div class="section"><div class="badge">OUR SERVICES</div><h2>What <span class="gold">We Do</span></h2><div class="grid">
    <div class="card"><div class="icon">🔋</div><h3>Battery Charging</h3><p>Car, Bike aur Inverter battery ki proper charging aur checking.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20Charging%20karwani%20hai">Learn More →</a></div>
    <div class="card"><div class="icon">⚡</div><h3>Inverter Repair</h3><p>Inverter band hai ya backup nahi de raha? Repair yahi hogi.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Inverter%20Repair%20karwana%20hai">Learn More →</a></div>
    <div class="card"><div class="icon">🚗</div><h3>Car / Bike Battery</h3><p>Nayi battery aur purani battery checking, sahi salah ke saath.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20ke%20baare%20me%20puchna%20hai">Learn More →</a></div>
    </div></div>

    <div class="section"><div class="badge">TRUSTED BRANDS</div><h2>Brand Jo <span class="gold">Bharosa Hai</span></h2>
    <div class="brands"><div class="brand">EXIDE</div><div class="brand">AMARON</div><div class="brand">LUMINOUS</div><div class="brand">MICROTEK</div></div></div>

    <div class="help"><h2>Need Power Help?</h2><p><b>Battery down hai ya inverter band hai? Abhi baat karo.</b></p>
    <a class="btn" style="background:#000" href="tel:+919424460357">📞 9424460357</a>
    <a class="btn" href="https://wa.me/919424460357">💬 WhatsApp Karo</a></div>

    <footer><b class="gold">MONA BATTERY</b><br>Power You Can Trust<br>📞 9424460357</footer>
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
    <div class="badge">MONA BATTERY</div><div class="smallring">🔋</div>
    <h1 class="gold">Register Karo</h1><p style="color:#f87171">{msg}</p>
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
