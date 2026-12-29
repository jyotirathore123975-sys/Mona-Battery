from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return """<!DOCTYPE html><html><head>
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MONA BATTERY</title><style>
*{box-sizing:border-box;font-family:Arial,sans-serif}body{margin:0;background:#050505;color:#fff}
nav{display:flex;justify-content:space-between;align-items:center;padding:18px 22px;background:#000;border-bottom:1px solid #6b5410;position:sticky;top:0;z-index:5}
.logo{font-size:27px;font-weight:900;letter-spacing:5px}.logo span{color:#d4a017}
.call{background:linear-gradient(135deg,#f6d365,#d4a017);color:#000;padding:11px 18px;border-radius:25px;text-decoration:none;font-weight:900}
.hero{max-width:1100px;margin:auto;padding:55px 22px;display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:center;background:radial-gradient(circle at 80% 20%,#2b2105,#050505 65%)}
@media(max-width:720px){.hero{grid-template-columns:1fr;text-align:center}}
.tag{display:inline-block;border:1px solid #d4a017;color:#f6d365;padding:8px 15px;border-radius:20px;font-size:12px;letter-spacing:2px;font-weight:bold}
h1{font-size:56px;line-height:1.02;margin:18px 0 12px}h1 span{color:#d4a017}
p{color:#cfc7ad;line-height:1.65;font-size:17px}
.btn{display:inline-block;padding:16px 27px;border-radius:30px;text-decoration:none;font-weight:900;margin:7px 7px 7px 0}
.gold{background:linear-gradient(135deg,#f6d365,#d4a017);color:#000}.green{background:#16a34a;color:#fff}
.batterybox{background:linear-gradient(160deg,#1c1605,#000);border:1px solid #d4a017;border-radius:32px;padding:42px 25px;text-align:center;box-shadow:0 0 55px rgba(212,160,23,.35)}
.battery{width:200px;height:120px;margin:20px auto;background:linear-gradient(145deg,#333,#050505);border:2px solid #d4a017;border-radius:16px;position:relative;display:flex;align-items:center;justify-content:center}
.battery:before,.battery:after{content:"";position:absolute;top:-18px;width:36px;height:18px;background:#d4a017;border-radius:5px 5px 0 0}
.battery:before{left:30px}.battery:after{right:30px}
.battery b{color:#f6d365;font-size:28px;letter-spacing:2px}
.batterybox small{color:#e7d9ae;letter-spacing:3px}
.section{max-width:1100px;margin:auto;padding:42px 20px;text-align:center}
h2{font-size:39px;margin:13px 0}h2 span{color:#d4a017}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin-top:23px}
.card{background:linear-gradient(160deg,#171204,#090909);border:1px solid #6b5410;border-top:4px solid #d4a017;padding:31px 25px;border-radius:24px;text-align:left}
.card h3{font-size:24px;margin:11px 0}.num{color:#d4a017;font-weight:900;letter-spacing:2px}
.learn{background:linear-gradient(135deg,#f6d365,#d4a017);color:#000;padding:12px 20px;border-radius:25px;text-decoration:none;font-weight:900;display:inline-block}
.brands{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin-top:23px}
.brand{background:#fff;color:#111;padding:29px 8px;border-radius:18px;font-weight:900;font-size:21px}
.help{max-width:1060px;margin:22px auto 48px;background:linear-gradient(135deg,#f6d365,#d4a017);color:#000;padding:44px 22px;border-radius:30px;text-align:center}
.help p{color:#222}.black{background:#000;color:#fff}
footer{background:#000;border-top:1px solid #6b5410;color:#aaa;padding:31px;text-align:center;line-height:1.8}
footer b{color:#fff;letter-spacing:4px}
.float{position:fixed;right:16px;bottom:16px;background:#16a34a;color:#fff;width:60px;height:60px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:27px;text-decoration:none}
</style></head><body>

<nav><div class="logo">MONA<span>.</span></div>
<a class="call" href="tel:+919424460357">Call Karo</a></nav>

<div class="hero"><div>
<div class="tag">BATTERY - INVERTER - SERVICE</div>
<h1>Power You<br><span>Can Trust.</span></h1>
<p>Car, Bike aur Inverter ke liye sahi battery, sahi service aur sahi daam. Pehle checking, fir kaam.</p>
<a class="btn gold" href="tel:+919424460357">Call Karo</a>
<a class="btn green" href="https://wa.me/919424460357?text=Mujhe%20service%20chahiye">WhatsApp Karo</a>
</div>
<div class="batterybox"><small>MONA BATTERY</small>
<div class="battery"><b>12V POWER</b></div>
<small>CAR - BIKE - INVERTER</small></div></div>

<div class="section"><div class="tag">OUR SERVICES</div>
<h2>What <span>We Do</span></h2><div class="grid">
<div class="card"><div class="num">01</div><h3>Battery Charging</h3>
<p>Car, Bike aur Inverter battery ki proper charging aur full checking.</p>
<a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Battery%20Charging%20karwani%20hai">Learn More</a></div>
<div class="card"><div class="num">02</div><h3>Inverter Repair</h3>
<p>Inverter band hai ya backup nahi de raha? Repair yahi hogi, sahi daam me.</p>
<a class="learn" href="https://wa.me/919424460357?text=Mujhe%20Inverter%20Repair%20karwana%20hai">Learn More</a></div>
</div></div>

<div class="section"><div class="tag">TRUSTED BRANDS</div>
<h2>Brand Jo <span>Bharosa Hai</span></h2>
<div class="brands"><div class="brand">EXIDE</div><div class="brand">AMARON</div>
<div class="brand">LUMINOUS</div><div class="brand">MICROTEK</div></div></div>

<div class="help"><h2>Need Power Help?</h2>
<p><b>Battery down hai ya inverter band hai? Abhi baat karo.</b></p>
<a class="btn black" href="tel:+919424460357">9424460357</a>
<a class="btn green" href="https://wa.me/919424460357">WhatsApp Karo</a></div>

<footer><b>MONA BATTERY</b><br>Power You Can Trust<br>9424460357</footer>
<a class="float" href="https://wa.me/919424460357">💬</a>
</body></html>"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
