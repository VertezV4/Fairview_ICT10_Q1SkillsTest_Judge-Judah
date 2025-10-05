from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/calculate', methods=['POST'])
def calculate():
    items = request.form.getlist('item')
    total = sum(int(price) for price in items)
    name = request.form.get('name')
    address = request.form.get('address')
    contact = request.form.get('contact')

    return f"""
    <h2>Purchase Summary</h2>
    <p>Name: {name}</p>
    <p>Address: {address}</p>
    <p>Contact: {contact}</p>
    <p>Total: ₱ {total}</p>
    <a href="/">Go Back</a>
    """

@app.route('/')
def index():
    return render_template("index.html")

if __name__ == '__main__':
    app.run(debug=True)
