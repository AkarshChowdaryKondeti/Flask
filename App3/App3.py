from flask import Flask, render_template, request, redirect, url_for

app3 = Flask(__name__)

# ---------------- HOME ----------------
@app3.route('/')
def home():
    value = "Hashtag"
    welcome_text = "Welcome to ExampleCorp! Innovating Your Future."
    featured_services = ["Web Development", "Mobile Apps", "Cloud Solutions", "Data Analytics"]
    news = ["New mobile app launched!", "Awarded Best Tech Startup 2025", "Join our upcoming webinar on AI solutions"]
    testimonials = [
        {"name": "Alice", "feedback": "Excellent service and support!"},
        {"name": "Bob", "feedback": "Highly recommend ExampleCorp for tech solutions."},
        {"name": "Carol", "feedback": "Innovative and reliable team!"}
    ]
    stats = {"Projects Completed": 120, "Happy Clients": 85, "Awards Won": 10}

    return render_template(
        "index.html",
        value=value,
        welcome_text=welcome_text,
        featured_services=featured_services,
        news=news,
        testimonials=testimonials,
        stats=stats
    )

# ---------------- ABOUT ----------------
@app3.route('/about')
def about():
    about_data = {
        "Company Overview": [
            "Founded in 2010, ExampleCorp has been delivering innovative solutions for over a decade.",
            "Our mission is to provide high-quality services to clients worldwide.",
            "Headquarters: 123 Innovation Drive, Tech City, Country"
        ],
        "Our Team": [
            "CEO: Jane Doe",
            "CTO: John Smith",
            "Lead Developer: Alice Johnson",
            "Marketing Head: Bob Brown"
        ],
        "Services": [
            "Web Development",
            "Mobile App Development",
            "Cloud Solutions",
            "Data Analytics",
            "Digital Marketing"
        ],
        "Achievements": [
            "Best Tech Startup 2015",
            "Innovation Award 2018",
            "Top 50 Tech Companies 2022",
            "ISO Certified for Quality Management"
        ]
    }
    return render_template("about.html", about_data=about_data)

# ---------------- CONTACT ----------------
@app3.route('/contact')
def contact():
    contact_groups = {
        "Emails": [
            "General: info@example.com",
            "Support: support@example.com",
            "Sales: sales@example.com",
            "Feedback: feedback@example.com"
        ],
        "Phone & Fax": [
            "Phone: +1 234 567 890",
            "Fax: +1 234 567 891",
            "Emergency: +1 987 654 321"
        ],
        "Address & Hours": [
            "Address: 123 Main Street, City, Country",
            "Working Hours: Mon-Fri 9:00 AM - 6:00 PM",
            "Customer Support: Mon-Sat 8:00 AM - 8:00 PM"
        ],
        "Social Media": [
            "Facebook: facebook.com/example",
            "Twitter: twitter.com/example",
            "Instagram: instagram.com/example",
            "LinkedIn: linkedin.com/company/example"
        ],
        "Live Chat": [
            "Available on website from 9 AM - 6 PM"
        ]
    }
    return render_template("contact.html", contact_groups=contact_groups)

# ---------------- SERVICES ----------------
@app3.route("/services")
def services():
    services_data = [
        {"title": "Web Development", "description": "Building responsive and dynamic websites.", "icon": "🌐"},
        {"title": "API Development", "description": "Creating secure RESTful APIs using Flask.", "icon": "⚙️"},
        {"title": "Database Management", "description": "Designing and maintaining efficient databases.", "icon": "🗄️"}
    ]
    return render_template("services.html", services=services_data)

# ---------------- LOGIN ----------------
@app3.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if email == "email@gmail.com" and password == "password":
            
            return redirect(url_for("services"))
        else:
            return redirect(url_for("login"))

    return render_template("login.html")

# ---------------- SIGNUP ----------------
@app3.route('/signup', methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm = request.form.get("confirm_password")

        if password == confirm:
            return render_template("up.html",name=name,email=email)
        
        # Here you would normally save user to database
        return redirect(url_for("login"))

    return render_template("signup.html")

# @app3.route("/signedup")
# def signed():
#     return render_template("up.html")

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app3.run(debug=True)
