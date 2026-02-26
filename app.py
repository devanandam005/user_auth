from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route("/test", methods=["GET"])
def test():
    return "<h1>hello</h1>"

@app.route("/", methods=["GET"])
def home():
   
    return render_template("index.html")
@app.route("/get_data", methods = ["GET"])
def get_data():
    db = mysql.connector.conect({
        "host" : "localhost" , 
        "user" : "root",
        "password" : "admin",
        "database" : "flask_app"
    })
    cursor = db.cursor()
    cursor.execute("SELECT * FROM user_auth")
    data = cursor.fetchall()
    
if __name__ == "__main__":
    
    debug_mode = os.environ.get('APP_ENV') == 'development'
    app.run(debug=debug_mode)
