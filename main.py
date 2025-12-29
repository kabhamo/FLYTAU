from flask import Flask, render_template
from flask_scss import Scss
from extensions import db
from routes.customer_routes import customer_bp

# App
app = Flask(__name__)
Scss(app)
# configure the SQLite database, relative to the app instance folder
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+mysqlconnector://flytau_user:FlyTauStrong123!@localhost/flytau"
# register the customer blueprint
app.register_blueprint(customer_bp)
# initialize the app with the extension
db.init_app(app)


@app.route("/")
def index():
    return render_template("index.html")

@app.get("/db-test")
def db_test():
    try:
        result = db.session.execute(text("SELECT 1")).scalar()
        return {"ok": True, "result": result}
    except Exception as e:
        return {"ok": False, "error": str(e)}, 500

# Change debug mode
if __name__ in "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)


# ========== Backend Tasks ==========
# You need to add Models 
# You need to add all method services for Models
# You need to add routes for service
# ========== Frontend ========== 
# Add pages
#
# Github connection