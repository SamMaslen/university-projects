from flask import render_template, url_for, request, redirect, flash
from shop import app, db
from shop.models import Products, Cart, User, CartItem, Wishlist
from shop.forms import RegistrationForm, LoginForm
from flask_login import login_user, current_user, logout_user


@app.route("/")
@app.route("/frontpage/<string:query>")
def frontpage(query=""):
    products = []
    if query == "price-low-to-high":
        products = Products.query.order_by(Products.price).all()
    elif query == "price-high-to-low":
        products = Products.query.order_by(Products.price.desc())
    elif query == "weight-low-to-high":
        products = Products.query.order_by(Products.weight).all()
    elif query == "weight-high-to-low":
        products = Products.query.order_by(Products.weight.desc())
    else:
        products = Products.query.all()

    if request.args.get("addCart") is not None and current_user.is_authenticated:
        idproducts = request.args.get("addCart")
        product = Products.query.get(idproducts)
        cart = Cart.query.filter_by(user_id=current_user.id, idproducts=idproducts).first()
        if cart is not None:
            cart.quantity += 1
            cart.totalprice += product.price
            db.session.commit()
        else:
            cart = Cart(user_id=current_user.id, idproducts=idproducts, quantity=1, totalprice=product.price)
            db.session.add(cart)
            db.session.commit()

        flash("Item added to cart!")

    if request.args.get("addWishlist") is not None and current_user.is_authenticated:
        idproducts = request.args.get("addWishlist")
        wishlist = Wishlist.query.filter_by(user_id=current_user.id, product_id=idproducts).first()
        if wishlist is not None:
            db.session.commit()
        else:
            wishlist = Wishlist(user_id=current_user.id, product_id=idproducts)
            db.session.add(wishlist)
            db.session.commit()

        flash("Item added to wishlist!")

    if request.args.get("addCart") is not None and not current_user.is_authenticated:
        flash("Please login or create an account!")

    if request.args.get("addWishlist") is not None and not current_user.is_authenticated:
        flash("Please login or create an account!")

    return render_template("frontpage.html", products=products)


@app.route("/product/<int:product_id>")
def product(product_id):
    product = Products.query.get_or_404(product_id)

    return render_template("product.html", title="Product", product=product)


@app.route("/register", methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data, password=form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Registration Successful!')
        return redirect(url_for('frontpage'))
    return render_template('register.html', title='Register', form=form)


@app.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user is not None and user.verify_password(form.password.data):
            login_user(user)
            flash('Login Successful!')
            return redirect(url_for('frontpage'))
        else:
            flash('Invalid email address or password, try again.')
    return render_template('login.html', title='Login', form=form)


@app.route("/logout")
def logout():
    logout_user()
    flash('Logout Successful!')
    return redirect(url_for('frontpage'))


@app.route("/wishlist")
def wishlist():
    if current_user.is_authenticated:

        if request.args.get("remove") is not None:
            wishlistID = request.args.get("remove")
            Wishlist.query.filter_by(user_id=current_user.id, product_id=wishlistID).delete()
            db.session.commit()
            flash("Item removed from wishlist!")

        if request.args.get("removeall") is not None:
            Wishlist.query.filter_by(user_id=current_user.id).delete()
            db.session.commit()
            flash("Wishlist successfully emptied!")

        userwishlist = Wishlist.query.filter_by(user_id=current_user.id)
        userwishlistitems = []
        for item in userwishlist:
            userwishlistitems.append(item.product_id)
        itemsinwishlist = Products.query.filter(Products.idproducts.in_(userwishlistitems))

        return render_template("wishlist.html", title="Wishlist", itemsinwishlist=itemsinwishlist)

    return redirect(url_for("frontpage"))


@app.route("/cart")
def cart():
    if current_user.is_authenticated:

        if request.args.get("increase") is not None:
            cartID = request.args.get("increase")
            cart = Cart.query.get(cartID)
            cart.totalprice += (cart.totalprice / cart.quantity)
            cart.quantity += 1
            db.session.commit()
            flash("Quantity increased!")

        if request.args.get("decrease") is not None:
            cartID = request.args.get("decrease")
            cart = Cart.query.get(cartID)
            if cart.quantity == 1:
                Cart.query.filter_by(id=cartID).delete()
            else:
                cart.totalprice -= (cart.totalprice / cart.quantity)
                cart.quantity -= 1
            db.session.commit()
            flash("Quantity decreased!")

        if request.args.get("remove") is not None:
            cartID = request.args.get("remove")
            Cart.query.filter_by(id=cartID).delete()
            db.session.commit()
            flash("Item removed from cart!")

        if request.args.get("removeall") is not None:
            Cart.query.filter_by(user_id=current_user.id).delete()
            db.session.commit()
            flash("Cart successfully emptied!")

        usercart = Cart.query.filter_by(user_id=current_user.id)
        usercartitems = []
        totalprice = 0
        totalproducts = 0
        for cart in usercart:
            product = Products.query.get(cart.idproducts)
            cartitem = CartItem(product, cart)
            usercartitems.append(cartitem)
            totalprice += cart.totalprice
            totalproducts += cart.quantity

        return render_template("cart.html", title="Shopping Cart", usercartitems=usercartitems, totalprice=totalprice, totalproducts=totalproducts)

    return redirect(url_for("frontpage"))


@app.route("/checkout", methods=['GET', 'POST'])
def checkout():
    if current_user.is_authenticated:
        if request.method == "POST":
            carts = Cart.query.filter_by(user_id=current_user.id)
            carts.delete()
            db.session.commit()
            return redirect(url_for("order"))

        else:
            if request.args.get("proceed") is not None and request.args.get("totalprice") is not None:
                totalprice = float(request.args.get("totalprice"))
                return render_template("checkout.html", title="Checkout", totalprice=totalprice)
            else:
                flash("Please double check your order!")
                return redirect(url_for("cart"))

    flash("Please login or create an account to view this page.")
    return redirect(url_for("frontpage"))


@app.route("/order")
def order():
    if current_user.is_authenticated:
        return render_template("order.html", title="Order")

    return redirect(url_for("frontpage"))
