from flask import Flask, request, session, redirect
app = Flask(__name__)
app.secret_key = "mona123"
users = {}

CSS = """<style>
*{box-sizing:border-box;font-family:Arial}body{margin:0;background:#f7f4ec;color:#111}
nav{display:flex;justify-content:space-between;align-items:center;padding:16px 20px;background:#fff;position:sticky;top:0;box-shadow:0 2px 15px rgba(0,0,0,.08)}
.logo{font-size:26px;font-weight:900;letter-spacing:2px}.logo span{color:#c99a1b}
.navbtn{background:#111;color:#fff;padding:10px 16px;border-radius:25px;text-decoration:none;font-weight:bold;font-size:14px}
.hero{padding:45px 22px;background:linear-gradient(135deg,#111,#2a2110);color:#fff;text-align:left}
.tag{color:#e8bd45;font-weight:bold;letter-spacing:2px;font-size:13px}
h1{font-size:46px;line-height:1.05;margin:14px 0}h1 span{color:#e8bd45}
.hero p{color:#ddd;line-height:1.6;font-size:17px}
.battery{font-size:110px;text-align:center;margin:15px}
.btn{display:inline-block;background:#22c55e;color:#fff;padding:15px 24px;border-radius:30px;text-decoration:none;font-weight:900;margin:6px 6px 6px 0}
.gold{background:#e8bd45;color:#111}
.section{padding:32px 18px;text-align:center}
.section h2{font-size:32px;margin:5px}.section h2 span{color:#c99a1b}
.sub{color:#666}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;max-width:1000px;margin:20px auto}
.card{background:#111;color:#fff;padding:28px 22px;border-radius:24px;text-align:left}
.card p{color:#ccc;line-height:1.6}.icon{font-size:46px}
.learn{display:inline-block;background:#e8bd45;color:#111;padding:12px 20px;border-radius:25px;font-weight:900;text-decoration:none}
.brands{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:12px;max-width:900px;margin:20px auto}
.brand{background:#fff;padding:24px 10px;border-radius:18px;font-weight:900;font-size:20px;box-shadow:0 5px 20px rgba(0,0,0,.07)}
.help{margin:20px;background:linear-gradient(135deg,#e8bd45,#b8860b);padding:35px 22px;border-radius:28px;text-align:center}
.help h2{font-size:34px;margin:5px}.help p{font-weight:bold}
.dark{background:#111;color:#fff}
footer{background:#111;color:#aaa;padding:28px;text-align:center;line-height:1.8}
.wrap{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px;background:linear-gradient(135deg,#111,#2a2110)}
.box{width:100%;max-width:420px;background:#fff;padding:32px 24px;border-radius:28px;text-align:center}
.box h1{font-size:36px;color:#111}
input{width:100%;padding:15px;margin:8px 0;border-radius:13px;border:1px solid #ddd;font-size:16px}
button{width:100%;padding:15px;background:#111;color:#e8bd45;border:none;border-radius:13px;font-weight:900;font-size:16px}
a{color:#b8860b;font-weight:bold}
.float{position:fixed;right:16px;bottom:16px;background:#22c55e;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:28px;text-decoration:none}
</style>"""

def login_page(msg=""):
    return CSS + f"""<div class="wrap"><div class="box">
    <div style="font-size:55px">🔋</div><h1>MONA <span>BATTERY</span></h1>
    <p>Power You Can Trust<br>Pehle Login karo</p><p style="color:red">{msg}</p>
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
    <nav><div class="logo">MONA<span>.</span></div>
    <div>Namaste, <b>{name}</b> <a class="navbtn" href="/logout">Logout</a></div></nav>

    <div class="hero"><div class="tag">BATTERY • INVERTER • SERVICE</div>
    <h1>Power You<br><span>Can Trust.</span></h1>
    <p>Car, Bike aur Inverter ke liye sahi battery, sahi service aur sahi daam. Bharosa jo saalon se chala aa raha hai.</p>
    <div class="battery">🔋</div>
    <a class="btn gold" href="tel:+919424460357">📞 Call Karo</a>
    <a class="btn" href="https://wa.me/919424460357?text=Mujhe%20service%20chahiye">💬 WhatsApp Karo</a></div>

    <div class="section"><div class="tag">OUR SERVICES</div><h2>What <span>We Do</span></h2>
    <p class="sub">Jo kaam chahiye, usi card pe tap karo</p><div class="grid">
    <div class="card"><div class="icon">🔋</div><h3>Battery Service</h3>
    <p>Battery charging, checking, nayi battery aur purani battery ki sahi salah.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20Charging%20karwani%20hai">Learn More →</a></div>
    <div class="card"><div class="icon">⚡</div><h3>Inverter Repair</h3>
    <p>Inverter repair, backup problem aur complete inverter service.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Inverter%20Repair%20karwana%20hai">Learn More →</a></div>
    </div></div>

    <div class="section"><div class="tag">TRUSTED BRANDS</div><h2>Brand Jo <span>Bharosa Hai</span></h2>
    <div class="brands"><div class="brand">EXIDE</div><div class="brand">AMARON</div>
    <div class="brand">LUMINOUS</div><div class="brand">MICROTEK</div></div></div>

    <div class="help"><h2>Need Power Help?</h2>
    <p>Battery down hai ya inverter band hai? Abhi baat karo.</p>
    <a class="btn dark" href="tel:+919424460357">📞 9424460357</a>
    <a class="btn" href="https://wa.me/919424460357">💬 WhatsApp Karo</a></div>

    <footer><b style="color:#fff">MONA BATTERY</b><br>Power You Can Trust<br>📞 9424460357</footer>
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
    <p style="color:red">{msg}</p><form method="post">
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
