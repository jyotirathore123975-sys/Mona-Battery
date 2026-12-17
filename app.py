from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html><body style="text-align:center; font-family:Arial; padding:20px;">
    <h1>MONA BATTERY</h1>
    <h3>Bhimpur, Chicholi Road</h3>
    <p>Exide Battery Seller in Bhimpur</p>
    <p>Har Prakar Ki Battery Milti Hai</p>
    <button style="padding:15px; font-size:18px;">Call Karo</button>
    <br><br>
    <button style="padding:15px; background:green; color:white;">WhatsApp Karo</button>
    </body></html>
    """
if __name__ == '__main__':
    app.run()
  
