from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <html><head><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Mona Battery and Electrical Works</title>
    <style>
    body{font-family:Arial;margin:0;background:#f4f6fb;text-align:center}
    .top{background:#0b3d91;color:white;padding:25px 15px}
    .top h1{margin:0;font-size:24px}
    .card{background:white;margin:15px;padding:18px;border-radius:15px;box-shadow:0 2px 8px #ddd}
    .btn{display:block;margin:10px;padding:15px;border-radius:12px;color:white;text-decoration:none;font-size:18px;font-weight:bold}
    .call{background:#0b3d91}.wa{background:#25D366}
    .brand{display:inline-block;background:#fff3cd;padding:10px 14px;margin:5px;border-radius:20px;font-weight:bold}
    </style></head><body>
    <div class="top"><h1>🔋 Mona Battery</h1><p>and Electrical Works</p>
    <p>📍 Bhimpur | ⏰ 8:00 AM to 7:00 PM, All Days</p></div>

    <a class="btn call" href="tel:9524460357">📞 Call Kare: 9524460357</a>
    <a class="btn wa" href="https://wa.me/919524460357">💬 WhatsApp Par Rate Puche</a>

    <div class="card"><h2>Hamari Services</h2>
    <p>🔋 Battery Sale</p><p>⚡ Battery Charging</p>
    <p>🔧 Inverter / Battery Repair</p></div>

    <div class="card"><h2>Battery Brands</h2>
    <span class="brand">Exide</span><span class="brand">Tata</span>
    <span class="brand">Amaron</span><span class="brand">Subito</span>
    <span class="brand">Terbotek</span>
    <p>Rate janne ke liye call ya WhatsApp kare</p></div>
    </body></html>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
