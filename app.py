from flask import Flask, session, render_template, redirect, url_for
from controllers.auth_controller import auth_bp
from controllers.predict_controller import predict_bp
from models.user import create_users_table

app = Flask(__name__)
app.secret_key = "secret_key_for_session"

# Initialize database
create_users_table()

# Register controllers (Blueprints)
app.register_blueprint(auth_bp)
app.register_blueprint(predict_bp)

# --------------------------------------------------
# Home Route – ALWAYS show login page first
# --------------------------------------------------
@app.route("/")
def home():
    return redirect(url_for("login_page"))

# --------------------------------------------------
# Authentication Views
# --------------------------------------------------
@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/register")
def register_page():
    return render_template("register.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login_page"))

# --------------------------------------------------
# Run App
# --------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
