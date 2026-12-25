from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return '''
    <html><head><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>Mona Battery</title>
    <style>
    *{box-sizing:border-box}body{font-family:Arial;margin:0;background:#050505;color:#fff;padding-bottom:85px}
    .hero{text-align:center;padding:38px 20px 28px;background:radial-gradient(circle at top,#2a2105,#050505 65%);border-bottom:1px solid #d4af37}
    .logo{width:82px;height:82px;margin:auto;border:2px solid #d4af37;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:30px;font-weight:bold;color:#d4af37;background:#111;box-shadow:0 0 25px #d4af3755}
    h1{color:#d4af37;letter-spacing:3px;margin:16px 0 4px;font-size:30px}
    .sub{letter-spacing:4px;color:#ddd;font-size:13px}
    .info{color:#bbb;margin-top:16px;line-height:1.7}
    .wrap{padding:16px}.card{background:linear-gradient(145deg,#1a1a1a,#0d0d0d);border:1px solid #3a2f0d;border-radius:18px;padding:20px;margin-bottom:16px;box-shadow:0 8px 25px #000}
    h2{color:#d4af37;margin:0 0 14px;font-size:19px;letter-spacing:1px}
    .ser{display:flex;gap:14px;align-items:center;padding:13px 0;border-bottom:1px solid #222}
    .ic{font-size:26px;width:52px;height:52px;border:1px solid #d4af37;border-radius:14px;display:flex;align-items:center;justify-content:center;background:#151200}
    .ser b{display:block}.ser span{color:#aaa;font-size:14px}
    .brands{display:grid;grid-template-columns:1fr 1fr;gap:10px}
    .brand{border:1px solid #d4af37;color:#f3d27a;text-align:center;padding:14px;border-radius:12px;font-weight:bold;background:#121212}
    .bar{position:fixed;bottom:0;left:0;right:0;display:flex;gap:10px;padding:12px;background:#0a0a0ae8;border-top:1px solid #d4af37}
    .btn{flex:1;text-align:center;padding:15px;border-radius:12px;text-decoration:none;font-weight:bold}
    .call{background:#d4af37;color:#000}.wa{background:#25D366;color:#fff}
    </style></head><body>
    <div class="hero"><div class="logo">MB</div><h1>MONA BATTERY</h1>
    <div class="sub">AND ELECTRICAL WORKS</div>
    <div class="info">📍 Bhimpur<br>⏰ 8:00 AM to 7:00 PM, All Days</div></div>
    <div class="wrap">
    <div class="card"><h2>OUR SERVICES</h2>
    <div class="ser"><div class="ic">🔋</div><div><b>Battery Sale</b><span>Car, Bike, Inverter Battery</span></div></div>
    <div class="ser"><div class="ic">⚡</div><div><b>Battery Charging</b><span>Fast & Safe Charging</span></div></div>
    <div class="ser"><div class="ic">🔧</div><div><b>Inverter / Battery Repair</b><span>Expert Repair Service</span></div></div></div>
    <div class="card"><h2>PREMIUM BRANDS</h2><div class="brands">
    <div class="brand">EXIDE</div><div class="brand">TATA</div>
    <div class="brand">AMARON</div><div class="brand">SUBITO</div>
    <div class="brand">TERBOTEK</div><div class="brand">ALL TYPES</div></div>
    <p style="color:#aaa;text-align:center">Rate janne ke liye call ya WhatsApp kare</p></div>
    </div>
    <div class="bar"><a class="btn call" href="tel:9524460357">📞 Call Now</a>
    <a class="btn wa" href="https://wa.me/919524460357">WhatsApp</a></div>
    </body></html>'''
if __name__=='__main__':app.run(host='0.0.0.0',port=5000)
