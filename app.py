from flask import Flask,jsonify,request
from flask_bcrypt import Bcrypt
from pymongo import MongoClient
from flask_cors import CORS


app=Flask(__name__)
CORS(app)
bcrypt=Bcrypt(app)
client=MongoClient("mongodb://localhost:27017/")
mydb=client["newDB"]
users=mydb["Users"]
@app.route('/register',methods=['POST'])
def signup():
    data=request.get_json()
    username=data.get("username")
    email=data.get("email")
    password=data.get("password")

    if users.find_one({"email":email}):
        return jsonify({"message":"email already exists"}),400
    
    hashed_pwd=bcrypt.generate_password_hash(password).decode('utf-8')
    users.insert_one({"username":username,"email":email,"password":hashed_pwd})
    return jsonify({"message":"account created successfully"}),200

    
@app.route('/login',methods=['POST'])
def login():
    data=request.get_json()
    email=data.get("email")
    password=data.get("password")

    user=users.find_one({"email":email})
    # if not user:
    #     return jsonify({"message": "Email not found"}), 404

    if user:
        if bcrypt.check_password_hash(user["password"],password):
            return jsonify({"message":"login was successful"}),200
        else:
            return jsonify({"message":"wrong password,enter correctly"})
    return jsonify({"message":"invalid credentials"}),401

if(__name__=="__main__"):
    app.run(debug=True)








