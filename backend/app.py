from flask import Flask ,request,render_template,jsonify
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv('MONGO_URI')

# Create a new client and connect to the server
client = MongoClient(MONGO_URI)
print(f"MONGO_URI: {MONGO_URI}")


db = client.test 
collection=db['my_flask_app']

app = Flask(__name__)

@app.route("/submit", methods=['post'])
def submit():
    form_data= dict(request.json)

    collection.insert_one(form_data)

    return "Data submited successfully..."


@app.route('/api')
def view():
    data=collection.find()
    data=list(data)
    for item in data:
        print(item)
        del item['_id']
    data={
            'data':data
        }
    
    return jsonify(data)

if __name__ == "__main__":
    app.run(host='0.0.0.0',port=9000,debug=True)
    