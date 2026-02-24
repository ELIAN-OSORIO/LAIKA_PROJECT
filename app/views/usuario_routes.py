from flask import Blueprint, render_template, request

usuario_bp = Blueprint("usuario", __name__)

@usuario_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        # lógica de autenticación
        pass

    return render_template("usuario/login.html")