from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Mona Battery and Electrical Works</title>
    <style>
    body{font-family:Arial;margin:0;background:#0a0a0a;color:#fff;text-align:center}
    .top{padding:35px 20px;border-bottom:2px solid #d4af37}
    .top h1{margin:0;font-size:30px;color:#d4af37;letter-spacing:1px}
    .top p{color:#ccc;margin:6px}
    .card{background:#161616;margin:16px;padding:20px;border-radius:16px;border:1px solid #333}
    .card h2{color:#d4af37;margin-top:0}
    .btn{display:block;margin:12px 16px;padding:16px;border-radius:12px;text-decoration:none;font-size:18px;font-weight:bold}
    .call{background:#d4af37;color:#000}
    .wa{background:#25D366;color:#fff}
    .brand{display:inline-block;border:1px solid #d4af37;color:#d4af37;padding:9px 15px;margin:5px;border-radius:20px;font-weight:bold}
    </style></head><body>
    <div class="top"><h1>MONA BATTERY</h1><p>and Electrical Works</p>
    <p>📍 Bhimpur &nbsp;|&nbsp; ⏰ 8:00 AM to 7:00 PM, All Days</p></div>

    <a class="btn call" href="tel:9524460357">📞 Call Kare: 9524460357</a>
    <a class="btn wa" href="https://wa.me/919524460357">💬 WhatsApp Par Rate Puche</a>

    <div class="card"><h2>Our Services</h2>
    <p>🔋 Battery Sale</p><p>⚡ Battery Charging</p>
    <p>🔧 Inverter / Battery Repair</p></div>

    <div class="card"><h2>Battery Brands</h2>
    <span class="brand">Exide</span><span class="brand">Tata</span>
    <span class="brand">Amaron</span><span class="brand">Subito</span>
    <span class="brand">Terbotek</span>
    <p style="color:#aaa">Rate janne ke liye call ya WhatsApp kare</p></div>
    </body></html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
