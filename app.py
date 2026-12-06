from flask import Flask
from flask_sqlalchemy import SQLAlchemy

#initialize application 
app = Flask(__name__)

#database 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db = SQLAlchemy(app)

#product model
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    buy_price = db.Column(db.Integer, nullable=False)    
    sell_price = db.Column(db.Integer, nullable=False)   
    quantity = db.Column(db.Integer, nullable=False, default=0)

    
#create database
with app.app_context():
    db.create_all()

#run server
if __name__ == '__main__':
    app.run(debug=True)

