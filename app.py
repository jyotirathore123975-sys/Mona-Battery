from flask import Flask, request, session, redirect
app = Flask(__name__)
app.secret_key = "mona123"
users = {}

CSS = """<style>
*{box-sizing:border-box;font-family:Arial}body{margin:0;background:#f7f5ef;color:#111}
nav{display:flex;justify-content:space-between;align-items:center;padding:18px 22px;background:#0a0a0a;color:#fff;position:sticky;top:0;z-index:5}
.logo{font-size:26px;font-weight:900;letter-spacing:4px}.logo span{color:#c99a1b}
.navbtn{background:#c99a1b;color:#000;padding:10px 17px;border-radius:25px;text-decoration:none;font-weight:900}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:center;max-width:1100px;margin:auto;padding:55px 22px}
@media(max-width:700px){.hero{grid-template-columns:1fr;text-align:center}}
.badge{display:inline-block;background:#111;color:#f6d365;padding:8px 15px;border-radius:20px;font-size:12px;letter-spacing:2px;font-weight:bold}
h1{font-size:54px;line-height:1.02;margin:18px 0 12px;letter-spacing:-1px}
h1 span{color:#c99a1b}
.hero p,.card p{color:#555;line-height:1.65;font-size:17px}
.btn{display:inline-block;background:#16a34a;color:#fff;padding:16px 26px;border-radius:30px;text-decoration:none;font-weight:900;margin:6px 6px 6px 0}
.blackbtn{background:#111;color:#fff}
.battery{background:linear-gradient(160deg,#1a1a1a,#000);border:1px solid #c99a1b;border-radius:32px;padding:38px 25px;text-align:center;color:#fff;box-shadow:0 25px 50px rgba(0,0,0,.25)}
.batt{width:190px;height:115px;margin:18px auto;background:linear-gradient(145deg,#2b2b2b,#050505);border:2px solid #c99a1b;border-radius:16px;position:relative;display:flex;align-items:center;justify-content:center}
.batt:before,.batt:after{content:"";position:absolute;top:-18px;width:34px;height:18px;background:#c99a1b;border-radius:5px 5px 0 0}
.batt:before{left:28px}.batt:after{right:28px}
.batt b{color:#f6d365;font-size:27px;letter-spacing:2px}
.battery small{color:#d6cdb2;letter-spacing:2px}
.section{max-width:1100px;margin:auto;padding:38px 20px;text-align:center}
h2{font-size:38px;margin:12px 0}h2 span{color:#c99a1b}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin-top:22px}
.card{background:#fff;border:1px solid #e5ddc8;border-top:4px solid #c99a1b;padding:30px 24px;border-radius:24px;text-align:left;box-shadow:0 12px 30px rgba(0,0,0,.06)}
.card h3{font-size:23px;margin:10px 0}
.num{color:#c99a1b;font-weight:900;letter-spacing:2px}
.learn{background:#111;color:#f6d365;padding:12px 19px;border-radius:25px;text-decoration:none;font-weight:900;display:inline-block}
.brands{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:22px}
.brand{background:#fff;border:1px solid #e5ddc8;padding:28px 8px;border-radius:18px;font-weight:900;font-size:21px;letter-spacing:1px;box-shadow:0 10px 25px rgba(0,0,0,.05)}
.help{max-width:1060px;margin:20px auto 45px;background:linear-gradient(135deg,#f6d365,#c99a1b);padding:42px 22px;border-radius:30px;text-align:center}
footer{background:#0a0a0a;color:#aaa;padding:30px;text-align:center;line-height:1.8}
footer b{color:#fff;letter-spacing:3px}
.wrap{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px;background:#0a0a0a}
.box{width:100%;max-width:420px;background:#111;border:1px solid #c99a1b;padding:36px 27px;border-radius:30px;text-align:center;color:#fff}
.box h1{font-size:36px;letter-spacing:3px}
input{width:100%;padding:16px;margin:8px 0;border-radius:14px;border:1px solid #444;background:#000;color:#fff;font-size:16px}
button{width:100%;padding:16px;background:linear-gradient(135deg,#f6d365,#c99a1b);border:none;border-radius:14px;font-weight:900;font-size:17px;margin-top:10px}
a{color:#c99a1b;font-weight:bold}
.float{position:fixed;right:16px;bottom:16px;background:#16a34a;color:#fff;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:27px;text-decoration:none;z-index:5}
</style>"""

def login_page(msg=""):
    return CSS + f"""<div class="wrap"><div class="box">
    <div class="badge">WELCOME</div>
    <h1>MONA <span>BATTERY</span></h1>
    <p style="color:#bbb">Power You Can Trust<br>Login karo aur website kholo</p>
    <p style="color:#f87171">{msg}</p>
    <form method="post" action="/login">
    <input name="mobile" placeholder="Mobile Number" required>
    <input name="password" type="password" placeholder="Password" required>
    <button>Login Karo</button></form>
    <p>Account nahi hai? <a href="/register">Register karo</a></p>
    <a class="btn" href="https://wa.me/919424460357">WhatsApp 9424460357</a>
    </div></div>"""

@app.route("/")
def home():
    if "mobile" not in session:
        return redirect("/login")
    name = users.get(session["mobile"], {}).get("name", "Customer")
    return CSS + f"""
    <nav><div class="logo">MONA<span>.</span></div>
    <div>Namaste, <b>{name}</b> <a class="navbtn" href="/logout">Logout</a></div></nav>

    <div class="hero"><div>
    <div class="badge">BATTERY - INVERTER - SERVICE</div>
    <h1>Power You<br><span>Can Trust.</span></h1>
    <p>Car, Bike aur Inverter ke liye sahi battery, sahi service aur sahi daam. Pehle checking, fir kaam.</p>
    <a class="btn blackbtn" href="tel:+919424460357">Call Karo</a>
    <a class="btn" href="https://wa.me/919424460357?text=Mujhe%20service%20chahiye">WhatsApp Karo</a>
    </div>
    <div class="battery"><small>MONA BATTERY</small>
    <div class="batt"><b>12V POWER</b></div>
    <small>CAR - BIKE - INVERTER</small></div></div>

    <div class="section"><div class="badge">OUR SERVICES</div>
    <h2>What <span>We Do</span></h2><div class="grid">
    <div class="card"><div class="num">01</div><h3>Battery Charging</h3>
    <p>Car, Bike aur Inverter battery ki proper charging aur full checking.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20Charging%20karwani%20hai">Learn More</a></div>
    <div class="card"><div class="num">02</div><h3>Inverter Repair</h3>
    <p>Inverter band hai ya backup nahi de raha? Repair yahi hogi, sahi daam me.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Inverter%20Repair%20karwana%20hai">Learn More</a></div>
    </div></div>

    <div class="section"><div class="badge">TRUSTED BRANDS</div>
    <h2>Brand Jo <span>Bharosa Hai</span></h2>
    <div class="brands"><div class="brand">EXIDE</div><div class="brand">AMARON</div>
    <div class="brand">LUMINOUS</div><div class="brand">MICROTEK</div></div></div>

    <div class="help"><h2>Need Power Help?</h2>
    <p><b>Battery down hai ya inverter band hai? Abhi baat karo.</b></p>
    <a class="btn blackbtn" href="tel:+919424460357">9424460357</a>
    <a class="btn" href="https://wa.me/919424460357">WhatsApp Karo</a></div>

    <footer><b>MONA BATTERY</b><br>Power You Can Trust<br>9424460357</footer>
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
    <div class="badge">MONA BATTERY</div><h1>Register <span>Karo</span></h1>
    <p style="color:#f87171">{msg}</p>
    <form method="post"><input name="name" placeholder="Apna Naam" required>
    <input name="mobile" placeholder="Mobile Number" required>
    <input name="password" type="password" placeholder="Password Banao" required>
    <button>Account Banao</button></form>
    <p>Account hai? <a href="/login">Login karo</a></p></div></div>"""

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
