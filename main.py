from ensurepip import bootstrap

from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

from flask_bootstrap import Bootstrap5


app = Flask(__name__)
bootstrap =Bootstrap5(app)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///library-books.db"
app.config["SQLALCHEMY_TRACK_MODIFICATION"] = False

db = SQLAlchemy(app)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key= True)
    book = db.Column(db.String(250), unique=True, nullable=False)
    author = db.Column(db.String(250), nullable=False)
    rating = db.Column(db.Float, nullable=False)


@app.route('/')
def home():
    total_books = db.session.query(Book).all()
    return render_template("index.html", books=total_books)


@app.route("/add", methods=["GET","POST"])
def add():
    if request.method == "POST":
        new_book = Book(
            book= request.form["title"],
            author=request.form["author"],
            rating=request.form["rating"]
        )
        db.session.add(new_book)
        db.session.commit()
        return redirect(url_for("home"))
    return render_template("add.html")

# Edit Function
@app.route("/edit", methods=["GET", "POST"])
def edit_rating():
    if request.method == "POST":
        book_id = request.form["id"]
        book_to_update = Book.query.get(book_id)
        book_to_update.rating = request.form["rating"]
        db.session.commit()
        return redirect(url_for('home'))
    book_id = request.args.get('id')
    book_selected = Book.query.get(book_id)
    return render_template("edit.html", book=book_selected)

# delete function
@app.route("/delete")
def delete():
    book_id = request.args.get('id')
    # delete a record
    book_to_delete = Book.query.get(book_id)
    if book_to_delete:
        db.session.delete(book_to_delete)
        db.session.commit()
    else:
        return render_template('Not_found.html')
    return redirect(url_for('home'))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        total_books_index = db.session.query(Book).count()
        total_books = db.session.query(Book).all()

    app.run(debug=True)