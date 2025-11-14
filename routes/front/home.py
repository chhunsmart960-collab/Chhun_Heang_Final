import requests
from flask import render_template, redirect, url_for
from app import app
from form.contact import ContactForm


# ------------------------------
# Home Page
# ------------------------------
@app.route('/')
def home():
    return render_template('frontend/home.html')


# ------------------------------
# Contact Page
# ------------------------------
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    form = ContactForm()

    if form.validate_on_submit():
        name = form.name.data
        email = form.email.data
        subject = form.subject.data
        message = form.message.data

        # Telegram Bot Settings (move to config later for security)
        token = '8357218455:AAFfuMegyh4FNndtosVzpvh1qD5_11rjzBY'
        chat_id = '-5075010958'
        url = f"https://api.telegram.org/bot{token}/sendMessage"

        payload = {
            "chat_id": chat_id,
            "text": (
                f"NAME : {name}\n"
                f"EMAIL : {email}\n"
                f"SUBJECT : {subject}\n"
                f"MESSAGE : {message}"
            )
        }

        headers = {
            "accept": "application/json",
            "content-type": "application/json"
        }

        requests.post(url, json=payload, headers=headers)

        return redirect(url_for('home'))

    return render_template('frontend/pages/contact.html', form=form)


# ------------------------------
# Shop Page
# ------------------------------
@app.route('/shop')
def shop():
    return render_template('frontend/pages/shop.html')


# ------------------------------
# About Page
# ------------------------------
@app.route('/about')
def about():
    return render_template('frontend/pages/about.html')


# ------------------------------
# Product Detail (Static)
# ------------------------------
@app.route('/product_detail')
def product_detail():
    return render_template('frontend/pages/product/product_detail.html')
