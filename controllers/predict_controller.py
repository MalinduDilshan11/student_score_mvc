from flask import Blueprint, request, render_template, session, redirect, url_for
from models.ml_model import predict_score

predict_bp = Blueprint("predict", __name__)

# -------------------------------
# Prediction Form Page
# -------------------------------
@predict_bp.route("/predict", methods=["GET", "POST"])
def predict():

    if "user" not in session:
        return redirect(url_for("login_page"))

    if request.method == "POST":
        input_data = {
            "age": int(request.form.get("age")),
            "gender": request.form.get("gender"),
            "course": request.form.get("course"),
            "study_hours": float(request.form.get("study_hours")),
            "class_attendance": float(request.form.get("class_attendance")),
            "internet_access": request.form.get("internet_access"),
            "sleep_hours": float(request.form.get("sleep_hours")),
            "sleep_quality": request.form.get("sleep_quality"),
            "study_method": request.form.get("study_method"),
            "facility_rating": request.form.get("facility_rating"),
            "exam_difficulty": request.form.get("exam_difficulty")
        }

        prediction = predict_score(input_data)

        # Clamp score
        prediction = max(0, min(100, prediction))

        # Categorize
        if prediction >= 75:
            category = "Excellent"
            message = "Outstanding performance! Keep it up."
        elif prediction >= 50:
            category = "Average"
            message = "Good effort. There is room for improvement."
        else:
            category = "Poor"
            message = "Needs improvement. Focus on study habits."

        # Save result in session
        session["prediction"] = round(prediction, 2)
        session["category"] = category
        session["message"] = message
        session["css_class"] = category.lower()   # 🔥 IMPORTANT FIX

        return redirect(url_for("predict.result"))

    return render_template("predict.html")


# -------------------------------
# Result Page
# -------------------------------
@predict_bp.route("/result")
def result():

    if "user" not in session:
        return redirect(url_for("login_page"))

    if "prediction" not in session:
        return redirect(url_for("predict.predict"))

    return render_template(
        "result.html",
        prediction=session.get("prediction"),
        category=session.get("category"),
        message=session.get("message"),
        css_class=session.get("css_class")
    )
