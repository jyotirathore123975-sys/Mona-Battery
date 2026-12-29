from flask import Flask, request, session, redirect
app = Flask(__name__)
app.secret_key = "mona123"
users = {}

CSS = """<style>
*{box-sizing:border-box;font-family:Arial}body{margin:0;background:#050505;color:#fff;padding-bottom:78px}
nav{display:flex;justify-content:space-between;align-items:center;padding:16px 18px;background:#000;border-bottom:1px solid #333;position:sticky;top:0;z-index:5}
.logo{font-size:30px;font-weight:900;letter-spacing:3px}.logo span{color:#d4a017}
.sub{color:#aaa;font-size:13px;margin-top:2px}
.call{background:linear-gradient(135deg,#f6d365,#d4a017);color:#000;padding:12px 19px;border-radius:25px;text-decoration:none;font-weight:900}
.hero{padding:42px 20px 30px;background:radial-gradient(circle at 85% 0%,#33270a,#050505 62%)}
.tag{display:inline-block;border:1px solid #d4a017;color:#f6d365;padding:8px 15px;border-radius:20px;font-size:12px;letter-spacing:2px;font-weight:bold}
h1{font-size:55px;line-height:1.03;margin:18px 0 12px}h1 span{color:#d4a017}
p{color:#cfc7ad;line-height:1.65;font-size:17px}
.btn{display:inline-block;padding:16px 24px;border-radius:30px;text-decoration:none;font-weight:900;margin:7px 7px 7px 0;font-size:16px}
.gold{background:linear-gradient(135deg,#f6d365,#d4a017);color:#000}
.wa{border:2px solid #22c55e;color:#22c55e}
.loginbtn{border:2px solid #d4a017;color:#f6d365;background:#111}
.section{padding:38px 18px;text-align:center}
h2{font-size:38px;margin:12px 0}h2 span{color:#d4a017}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;max-width:1000px;margin:22px auto}
.card{background:#0d0d0d;border:1px solid #333;border-radius:24px;overflow:hidden;text-align:left}
.card img{width:100%;height:190px;object-fit:cover;display:block}
.card div{padding:22px}.card h3{font-size:24px;margin:0 0 9px}
.learn{background:linear-gradient(135deg,#f6d365,#d4a017);color:#000;padding:12px 19px;border-radius:25px;text-decoration:none;font-weight:900;display:inline-block}
.brands{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:13px;max-width:900px;margin:22px auto}
.brand{background:#fff;color:#111;padding:28px 8px;border-radius:17px;font-weight:900;font-size:20px}
.help{margin:20px 18px;background:linear-gradient(135deg,#f6d365,#d4a017);color:#000;padding:40px 20px;border-radius:28px;text-align:center}
.help p{color:#222}.black{background:#000;color:#fff}.green{background:#16a34a;color:#fff}
footer{color:#999;text-align:center;padding:28px;line-height:1.8}
.bottom{position:fixed;left:0;right:0;bottom:0;background:#0b0b0b;border-top:1px solid #333;display:flex;justify-content:space-around;padding:11px 4px;z-index:6}
.bottom a{color:#ddd;text-decoration:none;font-size:13px;text-align:center}
.bottom b{display:block;font-size:20px}
.wrap{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:20px;background:radial-gradient(circle at 50% 0%,#33270a,#050505 70%)}
.box{width:100%;max-width:420px;background:#0d0d0d;border:1px solid #d4a017;padding:35px 26px;border-radius:28px;text-align:center}
.box h1{font-size:36px;letter-spacing:2px}
input{width:100%;padding:16px;margin:8px 0;border-radius:14px;border:1px solid #444;background:#000;color:#fff;font-size:16px}
button{width:100%;padding:16px;background:linear-gradient(135deg,#f6d365,#d4a017);border:none;border-radius:14px;font-weight:900;font-size:17px;margin-top:10px}
a{color:#f6d365;font-weight:bold}
</style>"""

@app.route("/")
def home():
    if "mobile" in session:
        name = users.get(session["mobile"], {}).get("name", "Customer")
        third = f'<a class="btn loginbtn" href="/logout">Namaste {name} - Logout</a>'
    else:
        third = '<a class="btn loginbtn" href="/login">👤 Login</a>'
    return CSS + f"""
    <nav><div><div class="logo">MONA<span>.</span></div>
    <div class="sub">Battery and Electrical Works • Bhimpur</div></div>
    <a class="call" href="tel:+919424460357">Call Now</a></nav>

    <div class="hero" id="home"><div class="tag">BATTERY • INVERTER • SERVICE</div>
    <h1>Power You<br><span>Can Trust.</span></h1>
    <p>Car, bike aur inverter ke liye sahi battery, sahi service aur sahi daam, Bhimpur me hi.</p>
    <a class="btn gold" href="tel:+919424460357">📞 Call Now</a>
    <a class="btn wa" href="https://wa.me/919424460357">💬 WhatsApp</a>
    {third}</div>

    <div class="section" id="services"><div class="tag">OUR SERVICES</div>
    <h2>What <span>We Do</span></h2><div class="grid">
    <div class="card"><img src="https://images.unsplash.com/photo-1619489646924-b4fce76b1db5?w=800">
    <div><h3>Battery Charging</h3><p>Car, bike aur inverter battery ki proper charging aur checking.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20Charging%20karwani%20hai">Learn More →</a></div></div>
    <div class="card"><img src="https://images.unsplash.com/photo-1509391366360-2e959784a276?w=800">
    <div><h3>Inverter Repair</h3><p>Inverter band hai ya backup nahi de raha? Repair yahi hogi.</p>
    <a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Inverter%20Repair%20karwana%20hai">Learn More →</a></div></div>
    </div></div>

    <div class="section" id="brands"><div class="tag">TRUSTED BRANDS</div>
    <h2>Brand Jo <span>Bharosa Hai</span></h2>
    <div class="brands"><div class="brand">EXIDE</div><div class="brand">AMARON</div>
    <div class="brand">LUMINOUS</div><div class="brand">MICROTEK</div></div></div>

    <div class="help" id="contact"><h2>Need Power Help?</h2>
    <p><b>Battery down hai ya inverter band hai? Abhi baat karo.</b></p>
    <a class="btn black" href="tel:+919424460357">9424460357</a>
    <a class="btn green" href="https://wa.me/919424460357">WhatsApp Karo</a></div>

    <footer><b>MONA BATTERY</b><br>Battery and Electrical Works, Bhimpur<br>9424460357</footer>
    <div class="bottom">
    <a href="#home"><b>⌂</b>Home</a><a href="#services"><b>▦</b>Services</a>
    <a href="#brands"><b>◆</b>Brands</a><a href="#contact"><b>☎</b>Contact</a></div>"""

def login_page(msg=""):
    return CSS + f"""<div class="wrap"><div class="box">
    <div class="tag">WELCOME</div><h1>MONA <span>BATTERY</span></h1>
    <p>Power You Can Trust<br>Login karo</p><p style="color:#f87171">{msg}</p>
    <form method="post" action="/login">
    <input name="mobile" placeholder="Mobile Number" required>
    <input name="password" type="password" placeholder="Password" required>
    <button>Login Karo</button></form>
    <p>Account nahi hai? <a href="/register">Register karo</a></p>
    <p><a href="/">← Website pe wapas jao</a></p></div></div>"""

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        m, p = request.form["mobile"], request.form["password"]
        if m in users and users[m]["password"] == p:
            session["mobile"] = m
            return redirect("/")
        return login_page("Galat hai, pehle Register karo")
    return login_page()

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
    <div class="tag">MONA BATTERY</div><h1>Register <span>Karo</span></h1>
    <p style="color:#f87171">{msg}</p>
    <form method="post"><input name="name" placeholder="Apna Naam" required>
    <input name="mobile" placeholder="Mobile Number" required>
    <input name="password" type="password" placeholder="Password Banao" required>
    <button>Account Banao</button></form>
    <p>Account hai? <a href="/login">Login karo</a></p>
    <p><a href="/">← Website pe wapas jao</a></p></div></div>"""

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
