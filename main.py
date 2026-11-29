from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash
import database as db

app = Flask(__name__)
app.secret_key = 'mama-biashara-secret-change-me'


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        full_name = request.form['full_name']
        phone_number = request.form['phone_number']
        email = request.form['email']
        password = request.form['password']

        if db.get_user_by_email(email):
            flash('That email is already registered. Please log in.')
            return redirect(url_for('register'))

        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        db.insert_user((full_name, phone_number, email, hashed_password))
        flash('Account created! You can now log in.')
        return redirect(url_for('home'))

    return render_template('register.html')


if __name__ == '__main__':
    app.run(debug=True)