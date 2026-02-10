import mysql.connector

# conn=mysql.connector.connect(host='localhost',username='root', password='Kisan@123', database='farmer')
# my_cursor=conn.cursor()

# conn.commit()
# conn.close

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__, static_url_path='/static')

# Dummy users dictionary (replace with actual authentication logic)
users = {
    'priyanka': 'kisan@123',
    'himani': 'apple@123'
}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login_post():
    username = request.form['username']
    password = request.form['password']

    if username in users and users[username] == password:
        # Successful login, redirect to dashboard
        return redirect(url_for('login_get'))

    else:
        # Failed login, redirect back to login page
        return redirect(url_for('index'))
    
    
    
@app.route('/login')
def login_get():
    return render_template('login.html')

@app.route('/seeds')
def seeds():
    return render_template('seeds.html')

@app.route('/fertilizer')
def fertilizer():
    return render_template('fertilizer.html')

@app.route('/farmmachinery')
def farmmachinery():
    return render_template('farmmachinery.html')

@app.route('/program')
def program():
    return render_template('program.html')

@app.route('/scheme')
def scheme():
    return render_template('scheme.html')

@app.route('/wheat')
def wheat():
    return render_template('wheat.html')

@app.route('/wheathindi')
def wheathindi():
    return render_template('wheathindi.html')

@app.route('/wheatmarathi')
def wheatmarathi():
    return render_template('wheatmarathi.html')

@app.route('/maize')
def maize():
    return render_template('maize.html')

@app.route('/maizehindi')
def maizehindi():
    return render_template('maizehindi.html')

@app.route('/maizemarathi')
def maizemarathi():
    return render_template('maizemarathi.html')

@app.route('/rice')
def rice():
    return render_template('rice.html')

@app.route('/ricehindi')
def ricehindi():
    return render_template('ricehindi.html')

@app.route('/ricemarathi')
def ricemarathi():
    return render_template('ricemarathi.html')

@app.route('/pulses')
def pulses():
    return render_template('pulses.html')

@app.route('/pulseshindi')
def pulseshindi():
    return render_template('pulseshindi.html')

@app.route('/pulsesmarathi')
def pulsesmarathi():
    return render_template('pulsesmarathi.html')

@app.route('/jute')
def jute():
    return render_template('jute.html')

@app.route('/jutehindi')
def jutehindi():
    return render_template('jutehindi.html')

@app.route('/jutemarathi')
def jutemarathi():
    return render_template('jutemarathi.html')

@app.route('/sugarcane')
def sugarcane():
    return render_template('sugarcane.html')

@app.route('/sugarcanehindi')
def sugarcanehindi():
    return render_template('sugarcanehindi.html')

@app.route('/sugarcanemarathi')
def sugarcanemarathi():
    return render_template('sugarcanemarathi.html')

@app.route('/pesticide')
def pesticide():
    return render_template('pesticide.html')

@app.route('/farmeq')
def farmeq():
    return render_template('farmeq.html')

@app.route('/Cropmanagement')
def Cropmanagement():
    return render_template('Cropmanagement.html')

@app.route('/cropmanagementhindi')
def cropmanagementhindi():
    return render_template('cropmanagementhindi.html')

@app.route('/cropmanagementmarathi')
def cropmanagementmarathi():
    return render_template('cropmanagementmarathi.html')

@app.route('/riskmanagement')
def riskmanagement():
    return render_template('riskmanagement.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')

@app.route('/About')
def About():
    return render_template('About.html')

if __name__ == '__main__':
    app.run(debug=True)