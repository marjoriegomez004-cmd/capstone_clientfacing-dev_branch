from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Login page
@app.route('/')
def login():
    return render_template('login.html')

# Register page
@app.route('/register')
def register():
    return render_template('register.html')

# Patient page (optional)
@app.route('/patient')
def patient():
    return render_template('patient.html')

# Schedule page (optional)
@app.route('/schedule')
def schedule():
    return render_template('schedule.html')

# Program and Events page (optional)
@app.route("/program")
def program():
    return render_template("program.html")

# Schedule page (optional)
@app.route('/about')
def about():
    return render_template('about.html')

# Example: handle registration form submission
@app.route('/register', methods=['POST'])
def register_post():
    # Here you can get form data and save to a database
    # For example:
    # username = request.form['username']
    # password = request.form['password']
    # Save to database...
    
    # After registering, redirect to patient page
    return redirect(url_for('patient'))


if __name__ == '__main__':
    app.run(debug=True)


