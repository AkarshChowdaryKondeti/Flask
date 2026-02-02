from flask import Flask
from flask import render_template

app2=Flask(__name__)

@app2.route("/")
@app2.route("/home")
def home():
    return render_template('home.html')

@app2.route("/about")
def about():
    return render_template('about.html')

@app2.route("/contact")
def contact():
    return render_template('contact.html')

@app2.route("/login")
def login():
    return render_template('login.html')

@app2.route("/simple")
def simple():
    return render_template('simple.html')

@app2.route("/index")
def index():
    return render_template('index.html')

@app2.route("/about/<name>")
def about_name(name):
    return render_template('about.html',name=name)

@app2.route('/list')
def list():
    items = [
    {"id": 1, "name": "Item 1", "price": 9.99, "status": "active"},
    {"id": 2, "name": "Item 2", "price": 14.50, "status": "inactive"},
    {"id": 3, "name": "Item 3", "price": 7.25, "status": "active"},
    {"id": 4, "name": "Item 4", "price": 22.00, "status": "active"},
    {"id": 5, "name": "Item 5", "price": 5.99, "status": "inactive"},
    {"id": 6, "name": "Item 6", "price": 18.75, "status": "active"},
    {"id": 7, "name": "Item 7", "price": 12.40, "status": "active"},
    {"id": 8, "name": "Item 8", "price": 30.00, "status": "inactive"},
    {"id": 9, "name": "Item 9", "price": 3.50, "status": "active"},
    {"id": 10, "name": "Item 10", "price": 44.99, "status": "active"},
    {"id": 11, "name": "Item 11", "price": 6.80, "status": "inactive"},
    {"id": 12, "name": "Item 12", "price": 27.30, "status": "active"},
    {"id": 13, "name": "Item 13", "price": 19.99, "status": "active"},
    {"id": 14, "name": "Item 14", "price": 8.60, "status": "inactive"},
    {"id": 15, "name": "Item 15", "price": 11.00, "status": "active"},
    {"id": 16, "name": "Item 16", "price": 24.95, "status": "active"},
    {"id": 17, "name": "Item 17", "price": 2.99, "status": "inactive"},
    {"id": 18, "name": "Item 18", "price": 16.40, "status": "active"},
    {"id": 19, "name": "Item 19", "price": 9.75, "status": "active"},
    {"id": 20, "name": "Item 20", "price": 55.00, "status": "inactive"},
    {"id": 21, "name": "Item 21", "price": 13.30, "status": "active"},
    {"id": 22, "name": "Item 22", "price": 21.99, "status": "active"},
    {"id": 23, "name": "Item 23", "price": 4.49, "status": "inactive"},
    {"id": 24, "name": "Item 24", "price": 17.89, "status": "active"},
    {"id": 25, "name": "Item 25", "price": 10.00, "status": "active"}
]

    return render_template("list.html",items=items)


@app2.route("/base")
def base():
    return render_template('base.html')


if __name__=='__main__':
    app2.run(debug=True)