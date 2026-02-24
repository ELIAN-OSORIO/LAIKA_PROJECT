from flask import Blueprint, render_template
from app.services.product_service import ProductService

product_bp = Blueprint("product", __name__)
service = ProductService()


@product_bp.route("/products")
def product_list():
    products = service.get_all()
    return render_template("product/list.html", products=products)
