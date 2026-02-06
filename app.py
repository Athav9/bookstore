from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Library storage (temporary memory)
library = []

# Home page - show all books
@app.route("/")
def home():
    return render_template("index.html", books=library)

# Add book page
@app.route("/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]
        category = request.form["category"]

        book = {
            "title": title,
            "author": author,
            "category": category
        }

        library.append(book)
        return redirect(url_for("home"))

    return render_template("add_book.html")

if __name__ == "__main__":
    app.run(debug=True)
