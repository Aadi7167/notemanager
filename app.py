from flask import Flask, render_template, request,redirect,flash
from flask_moment import Moment
import os
from dotenv import load_dotenv
app = Flask(__name__)
moment = Moment(app)
from pymongo import MongoClient
from datetime import datetime
from bson.objectid import ObjectId
app_path = os.path.join(os.path.dirname(__file__), '.')
dotenv_path = os.path.join(app_path, '.env')
load_dotenv(dotenv_path)
connection_string = os.environ.get("CONNECTIONSTRING")
app.secret_key = os.environ.get("SECRETKEY")

cluster = MongoClient(connection_string)
database = cluster["mydatabase"]
collection = database["notes"]

#changed info
@app.route("/", methods = ["GET","POST"])
def index():
    if request.method == "GET":
        # fruits = ["Apple","Banana","Pear"]
        allnotes = collection.find({})
        allnotes = list(allnotes)
        return render_template("index.html",allnotes = allnotes)
    else:
        note = request.form["note"]
        collection.insert_one({"note":note, "timestamp":datetime.utcnow()})
        return redirect("/")


@app.route("/delete")
def delete_notes():
    print(request.args, "HELLO")
    noteId = request.args["note_id"]
    collection.delete_one({"_id":ObjectId(noteId)})
    return redirect("/")


if __name__ == "__main__":
    app.run(host = "0.0.0.0", port = 5000,debug=True)
