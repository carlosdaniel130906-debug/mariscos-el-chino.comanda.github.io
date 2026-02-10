from flask import Flask, render_template, request, redirect

app = Flask(__name__)

menu = {
    "Tostada pulpo": 90,
    "Tostada pescado": 60,
    "Tostada camarón": 75,
    "Aguachile": 220,
    "Taco camarón": 65,
    "Taco pescado": 50,
    "Lisa frita": 150,
    "Caldo largo": 150,
    "Camarones empanizados": 180,
    "Pescado empanizado": 150,
    "Bebida": 30
}

mesas = {}
mesa_activa = None


@app.route("/", methods=["GET", "POST"])
def index():
    global mesa_activa

    if request.method == "POST":
        accion = request.form.get("accion")

        # Crear mesa
        if accion == "crear_mesa":
            nombre = request.form.get("nombre")
            if nombre:
                mesa_activa = nombre
                mesas[nombre] = {
                    "pedidos": [],
                    "total": 0,
                    "cuenta_separada": False
                }

        # Agregar pedido
        elif accion == "agregar_pedido":
            platillo = request.form.get("platillo")
            precio = menu[platillo]
            mesas[mesa_activa]["pedidos"].append({
                "nombre": platillo,
                "precio": precio,
                "seleccionado": False
            })
            mesas[mesa_activa]["total"] += precio

        # Activar cuenta separada
        elif accion == "activar_separada":
            mesa = request.form.get("mesa")
            mesas[mesa]["cuenta_separada"] = True

        # Seleccionar / deseleccionar pedido
        elif accion == "seleccionar":
            mesa = request.form.get("mesa")
            index = int(request.form.get("index"))
            pedido = mesas[mesa]["pedidos"][index]
            pedido["seleccionado"] = not pedido["seleccionado"]

        return redirect("/")

    return render_template(
        "menu.html",
        menu=menu,
        mesas=mesas,
        mesa_activa=mesa_activa
    )


if __name__ == "__main__":
    app.run(debug=True)
