from flask import Flask, render_template, request, redirect, url_for, flash
from forms import SubscriptionForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'

@app.route('/', methods=['GET', 'POST'])
def subscribe():
    form = SubscriptionForm()
    if form.validate_on_submit():
        name = form.name.data
        email = form.email.data
        frequency = form.frequency.data
        flash('Subscribed successfully!', 'success')
        return redirect(url_for('subscribe'))
    return render_template('subscribe.html', form=form)

if __name__ == '__main__':
    app.run(debug=False)
