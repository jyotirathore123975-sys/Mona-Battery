from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
    return '''
    <html><head><meta name="viewport" content="width=device-width,initial-scale=1">
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;1,600&family=Poppins:wght@400;600&display=swap" rel="stylesheet">
    <style>
    *{box-sizing:border-box}body{font-family:Poppins;margin:0;background:#070605;color:#fff;padding-bottom:70px}
    .top{display:flex;justify-content:space-between;align-items:center;padding:16px;border-bottom:1px solid #2c2410}
    .logo{width:46px;height:46px;border:1.5px solid #d4af37;border-radius:50%;color:#d4af37;display:flex;align-items:center;justify-content:center;font-family:serif;font-size:22px}
    .name{color:#e8c766;font-family:'Playfair Display';font-size:24px;line-height:1}
    .small{font-size:9px;letter-spacing:1px;color:#ddd}
    .calltop{background:#2a210c;color:#e8c766;border:1px solid #574a1c;padding:9px 13px;border-radius:9px;text-decoration:none;font-size:13px}
    .hero{padding:26px 18px;background:radial-gradient(circle at 85% 30%,#4a3605,#070605 55%)}
    .tag{color:#c9a84c;font-size:10px;letter-spacing:2px;text-align:center}
    h1{font-family:'Playfair Display';font-size:42px;line-height:1.1;margin:14px 0}
    h1 i{color:#e8c766}.hero p{color:#ccc;font-size:14px;line-height:1.6}
    .btns{display:flex;gap:10px;margin:20px 0}.btn{flex:1;text-align:center;padding:14px;border-radius:11px;text-decoration:none;font-weight:600}
    .gold{background:linear-gradient(#f0d07a,#c49a35);color:#000}.green{border:1px solid #25D366;color:#fff}
    .trust{display:flex;justify-content:space-between;font-size:11px;color:#ddd;border-top:1px solid #2c2410;padding-top:16px}
    .sec{padding:22px 16px}h2{font-family:'Playfair Display';font-size:28px;margin:4px 0 16px}
    .grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
    .card{border:1px solid #574a1c;border-radius:16px;overflow:hidden;background:#100e09}
    .card img{width:100%;height:110px;object-fit:cover}.card div{padding:13px}
    .card b{font-family:'Playfair Display'}.card p{color:#aaa;font-size:12px;line-height:1.5}
    .card a{color:#e8c766;text-decoration:none;font-size:13px}
    .brands{display:grid;grid-template-columns:1fr 1fr 1fr;gap:9px}
    .brand{background:#f5f5f5;color:#111;text-align:center;padding:18px 4px;border-radius:11px;font-weight:bold}
    .brand span{color:#c00}.also{text-align:center;color:#aaa;font-size:12px}
    .help{margin:16px;background:linear-gradient(90deg,#e8c766,#b8912a);color:#000;border-radius:16px;padding:18px;display:flex;justify-content:space-between;align-items:center}
    .help a{background:#000;color:#fff;padding:11px 16px;border-radius:25px;text-decoration:none}
    .nav{position:fixed;bottom:0;left:0;right:0;background:#0a0906;border-top:1px solid #2c2410;display:flex;justify-content:space-around;padding:13px;font-size:12px;color:#ccc}
    .nav b{color:#e8c766}
    </style></head><body>
    <div class="top"><div style="display:flex;gap:10px;align-items:center"><div class="logo">M</div>
    <div><div class="name">MONA</div><div class="small">BATTERY AND ELECTRICAL WORKS<br>Bhimpur 📍</div></div></div>
    <a class="calltop" href="tel:9424460357">📞 Call Now</a></div>

    <div class="hero"><div class="tag">— BHIMPUR'S TRUSTED POWER EXPERTS —</div>
    <h1>Power You<br>Can <i>Trust.</i></h1>
    <p>Batteries, Charging & Inverter Repair —<br>Reliable Power for Home, Vehicle & Business.</p>
    <div class="btns"><a class="btn gold" href="tel:9424460357">📞 Call Now</a>
    <a class="btn green" href="https://wa.me/919424460357">WhatsApp</a></div>
    <div class="trust"><span>🛡️ Genuine Products</span><span>⏱️ Quick Service</span><span>🏅 Expert Technicians</span></div></div>

    <div class="sec"><div class="tag" style="text-align:left">OUR SERVICES</div><h2>What We Do</h2>
    <div class="grid">
    <div class="card"><img src="https://images.unsplash.com/photo-1486262715619-67b85e0b08d3?w=600&q=80"><div><b>Battery Charging</b><p>Fast, safe & reliable charging for all types of batteries.</p><a href="https://wa.me/919524460357">Learn More &gt;</a></div></div>
    <div class="card"><img src="https://images.unsplash.com/photo-1621905251189-08b45d6a269e?w=600&q=80"><div><b>Inverter Repair</b><p>Expert repair & maintenance for all brands.</p><a href="https://wa.me/919524460357">Learn More &gt;</a></div></div>
    </div></div>

    <div class="sec" style="text-align:center"><div class="tag">WE DEAL IN</div><h2>Top Battery Brands</h2>
    <div class="brands"><div class="brand"><span>Exide</span></div><div class="brand">TATA</div><div class="brand">AMARON</div>
    <div class="brand">SUBITO</div><div class="brand">TERBOTEK</div><div class="brand">ALL TYPES</div></div>
    <p class="also">Rate janne ke liye call ya WhatsApp kare<br>⏰ 8:00 AM to 7:00 PM, All Days</p></div>

    <div class="help"><div><b>Need Power Help?</b><br><small>Talk to our experts today.</small></div>
    <a href="tel:9424460357">📞 Call Now</a></div>
    <div class="nav"><b>⌂ Home</b><span>Services</span><span>Brands</span><span>Contact</span></div>
    </body></html>'''
if __name__=='__main__':app.run(host='0.0.0.0',port=5000)
    
