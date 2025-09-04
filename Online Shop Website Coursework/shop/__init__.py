from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

app = Flask(__name__)
app.config["SECRET_KEY"] = "c97716eec2bca2bdff04b4d6f609c848a0afc35c23253807"
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://c2075689:Zigzag1234@csmysql.cs.cf.ac.uk:3306/c2075689_coursework"
db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)

from shop import routes