from flask import Flask, redirect, render_template, request, url_for
from pydantic import ValidationError

from app_factory import build_container
from domain.dispatch_order import DispatchItem, DispatchOrder


def build_flask_app() -> Flask:
    container = build_container()
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "omni-logistic-connect-mvp"

    @app.get("/")
    def index():
        return redirect(url_for("tracking_page"))

    @app.get("/tracking")
    def tracking_page():
        shipment_id = request.args.get("shipment_id", "").strip()
        shipment = None
        error = None

        if shipment_id:
            try:
                shipment = container.tracking_controller.consult_shipment(shipment_id)
            except Exception as exc:  # Flask demo UI maps app errors to a visible message.
                detail = getattr(exc, "detail", str(exc))
                error = detail.strip("'")

        return render_template(
            "tracking.html",
            shipment=shipment,
            shipment_id=shipment_id,
            error=error,
        )

    @app.route("/dispatch", methods=["GET", "POST"])
    def dispatch_page():
        result = None
        error = None
        form_data = {
            "dispatch_id": "",
            "shipment_id": "",
            "warehouse_id": "",
            "item_sku": "",
            "item_quantity": "1",
        }

        if request.method == "POST":
            form_data = {
                "dispatch_id": request.form.get("dispatch_id", "").strip(),
                "shipment_id": request.form.get("shipment_id", "").strip(),
                "warehouse_id": request.form.get("warehouse_id", "").strip(),
                "item_sku": request.form.get("item_sku", "").strip(),
                "item_quantity": request.form.get("item_quantity", "1").strip(),
            }

            try:
                quantity = int(form_data["item_quantity"])
                order = DispatchOrder(
                    dispatch_id=form_data["dispatch_id"],
                    shipment_id=form_data["shipment_id"],
                    warehouse_id=form_data["warehouse_id"],
                    items=[DispatchItem(sku=form_data["item_sku"], quantity=quantity)],
                )
                result = container.dispatch_controller.create_dispatch(order)
            except ValueError:
                error = "La cantidad del item debe ser un numero entero valido."
            except ValidationError:
                error = "Todos los campos del despacho son obligatorios y la cantidad debe ser mayor que cero."

        return render_template(
            "dispatch.html",
            result=result,
            error=error,
            form_data=form_data,
        )

    return app


app = build_flask_app()
