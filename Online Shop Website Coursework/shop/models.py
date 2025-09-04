from shop import db, login_manager
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin


class Products(db.Model):
    idproducts = db.Column(db.Integer, primary_key=True)
    names = db.Column(db.String(100), nullable=False)
    descriptions = db.Column(db.String(100), nullable=False)
    weight = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Integer, nullable=False)
    moredesc = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return f"Products('{self.names}', '{self.price}')"


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(15), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))

    def __repr__(self):
        return f"User('{self.username}', '{self.email}')"

    @property
    def password(self):
        raise AttributeError('Password is not a readable attribute')

    @password.setter
    def password(self, password):
        self.password_hash = generate_password_hash(password)

    def verify_password(self, password):
        return check_password_hash(self.password_hash, password)


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


class Wishlist(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("products.idproducts"), nullable=False)

    def __repr__(self):
        return f"Wishlist('{self.user_id}', '{self.product_id}', '{self.totalprice})"


class Cart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    idproducts = db.Column(db.Integer, db.ForeignKey("products.idproducts"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    totalprice = db.Column(db.Float, nullable=False)

    def __repr__(self):
        return f"Cart('{self.user_id}', '{self.product_id}', '{self.totalprice}')"


class CartItem():
    product = Products()
    cart = Cart()

    def __init__(self, product, cart):
        self.product = product
        self.cart = cart
