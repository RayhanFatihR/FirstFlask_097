# Mengimpor Flask untuk membuat aplikasi web
# request digunakan untuk mengambil data dari URL dan form
# render_template untuk menampilkan file HTML
from flask import Flask, request, render_template

# escape digunakan untuk mengamankan input user dari XSS
from markupsafe import escape

# Membuat objek aplikasi Flask
app = Flask(__name__)

# Akan menampilkan file index.html
@app.route('/')
def hello_world():
    return render_template('index.html')

# Route /hello
# Mengambil parameter dari URL (GET)
# Contoh: /hello?name=Rayhan&age=20
@app.route('/hello')
def hello():
    # Mengambil parameter 'name' dari URL
    # Jika tidak ada, default = "Flask"
    name = request.args.get("name", "Flask")

    # Mengambil parameter 'age' dari URL
    # Jika tidak ada, default = "unknown"
    age = request.args.get("age", "unknown")

    # escape() digunakan agar input aman dari script berbahaya
    return f"Hello, {escape(name)}! and You are {age} years old."

# Route /form
# Hanya menerima metode POST (biasanya dari form HTML)
@app.route('/form', methods=['POST'])
def hello_post():
    # Inisialisasi variabel
    name = ""
    age = ""

    # Mengecek apakah request menggunakan metode POST
    if request.method == 'POST':
        # Mengambil data 'name' dari form HTML
        name = request.form.get('name')

        # Mengambil data 'age' dari form HTML
        age = request.form.get('age')

    # Mengirim data ke file display.html
    return render_template('display.html', name=name, age=age)

# Menjalankan aplikasi Flask
# debug=True agar error ditampilkan saat development
if __name__ == '__main__':
    app.run(debug=True)
