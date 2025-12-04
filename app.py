from flask import Flask, request, render_template
import pickle
import pandas as pd

app = Flask(__name__)

# Load model and training columns
with open("salary_model.pkl", "rb") as f:
    model, columns = pickle.load(f)


# Dropdown options
# Gender always show male & female
gender_options = ['male', 'female']

# Education options fixed
education_options = ['high school', "bachelor's degree", "master's degree", 'PhD']

# Job Title options from training columns (pick columns starting with Job Title_)
job_options = [col.replace("Job Title_", "") for col in columns if col.startswith("Job Title_")]


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    if request.method == "POST":
        # Get form data
        data = {
        "Age": [int(request.form["Age"])],
        "Gender": [request.form["Gender"]],
        "Education Level": [request.form["Education Level"]],
        "Job Title": [request.form["Job Title"]],
        "Years of Experience": [int(request.form["Years of Experience"])]
}


        df = pd.DataFrame(data)

        # One-hot encode like training
        df_encoded = pd.get_dummies(df)

        # Add missing columns from training
        for col in columns:
            if col not in df_encoded:
                df_encoded[col] = 0

        # Ensure same column order
        df_encoded = df_encoded[columns]

        # Predict
        prediction = model.predict(df_encoded)[0]
        prediction = round(prediction, 2)

    return render_template(
        "index.html",
        prediction=prediction,
        gender_options=gender_options,
        education_options=education_options,
        job_options=job_options
    )

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
