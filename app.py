from flask import Flask, request, redirect
app = Flask(__name__)
users = {}

CSS = """<style>
*{box-sizing:border-box}html{background:#000}
body{max-width:520px;margin:0 auto;background:#050505;color:#fff;font-family:Arial;padding-bottom:76px;border-left:1px solid #2a2a2a;border-right:1px solid #2a2a2a;box-shadow:0 0 45px rgba(212,160,23,.18)}
nav{display:flex;justify-content:space-between;align-items:center;padding:15px 17px;background:#000;border-bottom:1px solid #2a2a2a;position:sticky;top:0;z-index:5}
.brand{display:flex;gap:12px;align-items:center}
.m{width:58px;height:58px;border:2px solid #d4a017;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:Georgia;font-size:29px;color:#f6d365;flex:none}
.logo{font-family:Georgia;font-size:31px;font-weight:bold;letter-spacing:3px;color:#e8c766;line-height:1}
.sub{font-size:11px;letter-spacing:2px;color:#ddd;margin-top:5px}
.place{font-size:14px;color:#eee;margin-top:3px}
.calltop{border:1px solid #6b5410;background:#171204;color:#f6d365;padding:13px 18px;border-radius:13px;text-decoration:none;font-weight:bold;white-space:nowrap}
.hero{padding:38px 20px 28px;background:radial-gradient(circle at 90% 0%,#4a3808,#050505 62%)}
.tag{text-align:center;color:#e8c766;letter-spacing:3px;font-size:13px}
h1{font-family:Georgia;font-size:56px;line-height:1.08;margin:20px 0 16px;font-weight:500}
h1 i{color:#e8c766}
.hero p{color:#e5e5e5;font-size:19px;line-height:1.55}
.smallbtn{float:right;clear:right;border:1px solid #6b5410;background:#171204;color:#f6d365;padding:11px 17px;border-radius:13px;text-decoration:none;font-weight:bold;font-family:Arial;font-size:15px;margin-top:10px;min-width:118px;text-align:center}
.firstbtn{margin-top:28px}
.btnrow{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:24px;clear:both}
.btn{padding:19px 10px;border-radius:16px;text-decoration:none;font-weight:900;font-size:19px;text-align:center}
.gold{background:linear-gradient(135deg,#f6d365,#d4a017);color:#000}
.wa{border:1.5px solid #22c55e;color:#fff}
.trust{display:flex;justify-content:space-between;gap:8px;border-top:1px solid #333;margin-top:27px;padding-top:19px;font-size:14px;color:#eee;flex-wrap:wrap}
.section{padding:36px 18px}
.kicker{color:#e8c766;letter-spacing:3px;font-size:13px}
h2{font-family:Georgia;font-size:42px;margin:10px 0 22px;font-weight:500}
h2 span{color:#e8c766}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:15px}
.card{background:#0d0d0d;border:1px solid #2c2c2c;border-radius:20px;overflow:hidden}
.card img{width:100%;height:165px;object-fit:cover;display:block}
.card div{padding:19px}.card h3{font-family:Georgia;font-size:24px;margin:0 0 9px}
.card p{color:#bbb;line-height:1.55}
.learn{color:#f6d365;text-decoration:none;font-weight:900}
.brands{display:grid;grid-template-columns:1fr 1fr;gap:13px}
.brand2{background:#fff;color:#111;padding:28px 8px;border-radius:17px;font-weight:900;font-size:20px;text-align:center}
.help{margin:20px 18px;background:linear-gradient(135deg,#f6d365,#d4a017);color:#000;padding:40px 20px;border-radius:28px;text-align:center}
.help p{color:#222;line-height:1.6}.black{background:#000;color:#fff}.green{background:#16a34a;color:#fff}
.hbtn{display:inline-block;padding:16px 24px;border-radius:28px;text-decoration:none;font-weight:900;margin:6px}
footer{color:#999;text-align:center;padding:28px;line-height:1.8}
.bottom{position:fixed;left:50%;transform:translateX(-50%);width:100%;max-width:520px;bottom:0;background:#0b0b0b;border-top:1px solid #2c2c2c;display:flex;justify-content:space-around;padding:15px 4px;z-index:6}
.bottom a{color:#ddd;text-decoration:none;font-size:15px}.bottom a:first-child{color:#f6d365}
.wrap{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px;background:radial-gradient(circle at 50% 0%,#4a3808,#050505 70%)}
.box{width:100%;max-width:400px;background:#0d0d0d;border:1px solid #d4a017;padding:34px 25px;border-radius:26px;text-align:center}
.box h1{font-size:36px;color:#e8c766;letter-spacing:3px}
input{width:100%;padding:16px;margin:8px 0;border-radius:13px;border:1px solid #444;background:#000;color:#fff;font-size:16px}
button{width:100%;padding:16px;background:linear-gradient(135deg,#f6d365,#d4a017);border:none;border-radius:13px;font-weight:900;font-size:17px;margin-top:9px}
a{color:#f6d365;font-weight:bold}
</style>"""

@app.route("/")
def home():
    return CSS + """
    <nav><div class="brand"><div class="m">M</div><div>
    <div class="logo">MONA</div><div class="sub">BATTERY AND ELECTRICAL WORKS</div>
    <div class="place">Bhimpur 📍</div></div></div>
    <a class="calltop" href="tel:+919424460357">📞 Call Now</a></nav>

    <div class="hero" id="home"><div class="tag">— BHIMPUR'S TRUSTED POWER EXPERTS —</div>
    <a class="smallbtn firstbtn" href="/login">👤 Login</a>
    <a class="smallbtn" href="https://www.google.com/maps/search/?api=1&query=MONA+Battery+Bhimpur" target="_blank">📍 Location</a>
    <h1>Power You<br>Can <i>Trust.</i></h1>
    <p>Batteries, Charging &amp; Inverter Repair —<br>Reliable Power for Home, Vehicle &amp; Business.</p>
    <div class="btnrow">
    <a class="btn gold" href="tel:+919424460357">📞 Call Now</a>
    <a class="btn wa" href="https://wa.me/919424460357">WhatsApp</a></div>
    <div class="trust"><span>🛡 Genuine Products</span><span>⏱ Quick Service</span><span>🏅 Expert Technicians</span></div></div>

    <div class="section" id="services"><div class="kicker">OUR SERVICES</div>
    <h2>What We Do</h2><div class="grid">
    <div class="card"><img src="https://images.unsplash.com/photo-1619489646924-b4fce76b1db5?w=800">
    <div><h3>Battery Charging</h3><p>Fast, safe &amp; reliable charging for all types of batteries.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20Charging%20karwani%20hai">Learn More →</a></div></div>
    <div class="card"><img src="https://images.unsplash.com/photo-1621905251189-08b45d6a269e?w=800">
    <div><h3>Inverter Repair</h3><p>Expert repair &amp; maintenance for all inverter types.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Inverter%20Repair%20karwana%20hai">Learn More →</a></div></div>
    </div></div>

    <div class="section" id="brands"><div class="kicker">TRUSTED BRANDS</div>
    <h2>Brand Jo <span>Bharosa Hai</span></h2>
    <div class="brands"><div class="brand2">EXIDE</div><div class="brand2">AMARON</div>
    <div class="brand2">LUMINOUS</div><div class="brand2">MICROTEK</div></div></div>

    <div class="help" id="contact"><h2>Need Power Help?</h2>
    <p><b>Battery down hai ya inverter band hai? Abhi baat karo.</b></p>
    <a class="hbtn black" href="tel:+919424460357">9424460357</a>
    <a class="hbtn green" href="https://wa.me/919424460357">WhatsApp Karo</a></div>

    <footer><b>MONA BATTERY</b><br>Battery and Electrical Works, Bhimpur<br>9424460357</footer>
    <div class="bottom"><a href="#home">⌂ Home</a><a href="#services">Services</a>
    <a href="#brands">Brands</a><a href="#contact">Contact</a></div>"""

@app.route("/login", methods=["GET","POST"])
def login():
    msg = ""
    if request.method == "POST":
        m, p = request.form["mobile"], request.form["password"]
        if m in users and users[m] == p:
            return redirect("/")
        msg = "Galat hai, pehle Register karo"
    return CSS + f"""<div class="wrap"><div class="box">
    <div class="m" style="margin:auto">M</div><h1>MONA</h1>
    <p style="color:#bbb">Power You Can Trust<br>Login karo</p>
    <p style="color:#f87171">{msg}</p>
    <form method="post">
    <input name="mobile" placeholder="Mobile Number" required>
    <input name="password" type="password" placeholder="Password" required>
    <button>Login Karo</button></form>
    <p>Account nahi hai? <a href="/register">Register karo</a></p>
    <p><a href="/">← Website pe wapas jao</a></p></div></div>"""

@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        users[request.form["mobile"]] = request.form["password"]
        return redirect("/")
    return CSS + """<div class="wrap"><div class="box">
    <div class="m" style="margin:auto">M</div><h1>MONA</h1>
    <p style="color:#bbb">Register karo</p>
    <form method="post">
    <input name="name" placeholder="Apna Naam" required>
    <input name="mobile" placeholder="Mobile Number" required>
    <input name="password" type="password" placeholder="Password Banao" required>
    <button>Account Banao</button></form>
    <p>Account hai? <a href="/login">Login karo</a></p>
    <p><a href="/">← Website pe wapas jao</a></p></div></div>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
