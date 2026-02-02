from flask import Flask, render_template, request, redirect, url_for
app=Flask(__name__)
@app.route('/')
def home():
    return render_template('login.html')
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        uname=request.form.get('uname')
        password=request.form.get('password')
        if uname=="hashtag" and password=="google":
            return redirect(url_for('form'))
        else:
            return "Invalid Username or Password"
    return render_template('login.html')

@app.route('/form',methods=['GET','POST'])
def form():
    if request.method=='POST':
        list=[]
        student_data={
            'name':request.form.get('name'),
            'roll':request.form.get('roll'),
            'class':request.form.get('class'),
            'section':request.form.get('section'),
            'dob':request.form.get('dob'),
            'gender':request.form.get('gender'),
            'email':request.form.get('email'),
            'phone':request.form.get('phone')
        }
        return render_template('user.html',student=student_data)
    return render_template('form.html')
@app.route('/user/<data>')
def user(data):
    return "user name is {{data}}"
if __name__=="__main__":
    app.run(debug=True,port=8000)

@app.route('/user/<data>')
def user(data):
    return "user name is{{data}}"