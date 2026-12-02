import os
from flask import Flask, render_template, request

from cv_extractor import extract_cv

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024


@app.route("/")
def upload():
    return render_template("upload.html", error="")


@app.route("/profile", methods=["POST"])
def profile():
    pasted_cv = request.form.get("cv_text", "").strip()
    cv_file = request.files.get("cv")

    cv_text = pasted_cv


    if cv_file and cv_file.filename != "":
        extension = os.path.splitext(cv_file.filename)[1].lower()
        if extension != ".txt":
            return render_template("upload.html", error="Please upload a valid document (.txt)")
        cv_text = cv_file.read().decode("utf-8", errors="ignore")

    if cv_text.strip() == "":
        return render_template("upload.html", error="Please upload a CV or paste your CV text")

    cv = extract_cv(cv_text)
    return render_template("profile.html", cv=cv)


if __name__ == "__main__":
    app.run(debug=True)
