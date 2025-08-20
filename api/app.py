from flask import Flask, render_template, request
from diary_backend import add_entry, search_entries


app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    entry = ""
    query = ""
    print("Processing request...")
    if request.method == "POST":
        if "add_entry" in request.form:
            entry = request.form.get("entry", "")
            if entry:
                add_entry(entry)
        elif "search" in request.form:
            query = request.form.get("query", "")
            if query:
                results = search_entries(query)
    return render_template("index.html", entry=entry, query=query, results=results)

if __name__ == "__main__":
    app.run(debug=True)