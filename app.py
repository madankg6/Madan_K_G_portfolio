from flask import Flask, render_template, request

app = Flask(__name__)

PROFILE = {
    "name": "Madan_K_G",
    "role": "Computer Science Student | AI/ML Enthusiast | Python Developer",
    "email": "madankg2006@gmail.com",
    "github": "http://github.com/madankg6",
    "linkedin": "https://www.linkedin.com/in/Madan-k-g-52a858341?utm_source=share_via&utm_content=profile&utm_medium=member_android",
    "leetcode": "https://leetcode.com/",
}

@app.route("/")
def home():
    return render_template("index.html", profile=PROFILE)

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        return render_template(
            "index.html",
            profile=PROFILE,
            contact_status="Please fill in all contact fields."
        )

    return render_template(
        "index.html",
        profile=PROFILE,
        contact_status="Thanks! Your message was received by the demo form."
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
