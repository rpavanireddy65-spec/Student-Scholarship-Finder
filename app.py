from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Demonstration scholarship records.
# Verify real scheme details before using them.

scholarships = [

    {
        "name": "Merit Scholarship",
        "description": "For students with strong academic performance.",
        "benefit": "Up to ₹20,000 (demo)",
        "education": ["Undergraduate"],
        "state": ["All"],
        "category": ["All"],
        "max_income": 500000,
        "link": "https://scholarships.gov.in"
    },

    {
        "name": "Post Matric Scholarship",
        "description": "Financial assistance for eligible students.",
        "benefit": "As per scheme rules",
        "education": ["Undergraduate", "Postgraduate"],
        "state": ["All"],
        "category": ["SC", "ST", "OBC"],
        "max_income": 300000,
        "link": "https://scholarships.gov.in"
    },

    {
        "name": "Rural Student Scholarship",
        "description": "Demonstration opportunity for rural students.",
        "benefit": "Up to ₹15,000 (demo)",
        "education": ["Intermediate", "Undergraduate"],
        "state": ["Andhra Pradesh", "Telangana"],
        "category": ["All"],
        "max_income": 400000,
        "link": "https://scholarships.gov.in"
    },

    {
        "name": "Women Education Scholarship",
        "description": "Demonstration scholarship supporting education.",
        "benefit": "Up to ₹25,000 (demo)",
        "education": ["Undergraduate", "Postgraduate"],
        "state": ["All"],
        "category": ["All"],
        "max_income": 500000,
        "link": "https://www.aicte-india.org"
    },

    {
        "name": "EWS Education Scholarship",
        "description": "Demonstration financial assistance opportunity.",
        "benefit": "Up to ₹10,000 (demo)",
        "education": ["Intermediate", "Undergraduate"],
        "state": ["All"],
        "category": ["EWS"],
        "max_income": 250000,
        "link": "https://scholarships.gov.in"
    }

]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/find-scholarships", methods=["POST"])
def find_scholarships():

    data = request.get_json()

    try:

        education = data.get("education")
        state = data.get("state")
        category = data.get("category")
        income = float(data.get("income"))

        if income < 0:
            return jsonify({"error": "Invalid income"}), 400

        matching = []

        for scholarship in scholarships:

            education_match = (
                education in scholarship["education"]
            )

            state_match = (
                "All" in scholarship["state"]
                or state in scholarship["state"]
                or state == "Other"
            )

            category_match = (
                "All" in scholarship["category"]
                or category in scholarship["category"]
            )

            income_match = (
                income <= scholarship["max_income"]
            )

            if (
                education_match
                and state_match
                and category_match
                and income_match
            ):

                matching.append({
                    "name": scholarship["name"],
                    "description": scholarship["description"],
                    "benefit": scholarship["benefit"],
                    "education": ", ".join(
                        scholarship["education"]
                    ),
                    "category": ", ".join(
                        scholarship["category"]
                    ),
                    "link": scholarship["link"]
                })

        return jsonify(matching)

    except (ValueError, TypeError):
        return jsonify({"error": "Please enter valid details"}), 400


if __name__ == "__main__":
    app.run(debug=True)