from flask import Flask ,request,render_template
from datetime import datetime
import requests

BACKEND_URL = 'http://0.0.0.0:9000'
app = Flask(__name__)

@app.route("/")
def home():
    day_of_week = datetime.now().strftime('%A')

    current_time_object = datetime.now().strftime('%H:%M:%S')

    return render_template('index.html',day_of_week=day_of_week, current_time_object=current_time_object)

@app.route("/submit", methods=['post'])
def submit():
    form_data= dict(request.form)

    requests.post(BACKEND_URL + '/submit', json=form_data)

    return "Data submited successfully..."

@app.route("/get_data")
def get_data():
    response=requests.get(BACKEND_URL+'/view')
    return response.json()



if __name__ == "__main__":
    app.run(host='0.0.0.0',port=8000,debug=True)
    