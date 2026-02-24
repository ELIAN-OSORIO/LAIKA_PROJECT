from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    current_app,
    flash,
)

from app.services.order_service import OrderService
from .decorators import login_required

auth_bp = Blueprint("auth", __name__)

order_service = OrderService()


@auth_bp.route("/", methods=["GET", "POST"])
def login():

    if "user" in session:
        return redirect(url_for("auth.dashboard"))

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        static_user = current_app.config["STATIC_USER"]

        if email == static_user["email"] and password == static_user["password"]:
            session["user"] = email
            flash(f"¡Bienvenido, {email}!", "success")
            return redirect(url_for("auth.dashboard"))

        return render_template("usuario/login.html", error="Credenciales incorrectas")

    return render_template("usuario/login.html")


@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.login"))


@auth_bp.route("/dashboard")
@login_required
def dashboard():
    products = order_service.get_all_items()
    return render_template("usuario/dashboard.html", products=products)


@auth_bp.route("/scan/cutting", methods=["POST"])
@login_required
def scan_cutting():
    scanned_code = request.form.get("code")

    order_service = OrderService()
    success = order_service.mark_cutting_completed(scanned_code)

    if success:
        return {"status": "ok"}, 200
    else:
        return {"status": "error"}, 400
