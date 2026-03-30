from flask import Flask, render_template, request, redirect
from database import get_connection

app = Flask(__name__)

# LOGIN funcional
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        password = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM usuarios WHERE username=%s AND password=%s",
            (user, password)
        )
        result = cursor.fetchone()

        if result:
            return redirect("/productos")
        else:
            return "Credenciales incorrectas"

    return render_template("login.html")


# LISTAR PRODUCTOS
@app.route("/productos")
def productos():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos")
    data = cursor.fetchall()
    return render_template("productos.html", productos=data)


# AGREGAR PRODUCTO
@app.route("/agregar", methods=["POST"])
def agregar():
    nombre = request.form["nombre"]
    descripcion = request.form["descripcion"]
    precio = request.form["precio"]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO productos (nombre, descripcion, precio) VALUES (%s,%s,%s)",
        (nombre, descripcion, precio)
    )
    conn.commit()

    return redirect("/productos")


# ELIMINAR
@app.route("/eliminar/<int:id>")
def eliminar(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM productos WHERE id=%s", (id,))
    conn.commit()
    return redirect("/productos")


# EDITAR (mostrar formulario)
@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    conn = get_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        nombre = request.form["nombre"]
        descripcion = request.form["descripcion"]
        precio = request.form["precio"]

        cursor.execute("""
            UPDATE productos 
            SET nombre=%s, descripcion=%s, precio=%s 
            WHERE id=%s
        """, (nombre, descripcion, precio, id))
        conn.commit()

        return redirect("/productos")

    cursor.execute("SELECT * FROM productos WHERE id=%s", (id,))
    producto = cursor.fetchone()

    return render_template("editar.html", producto=producto)

@app.route("/logout")
def logout():
    return redirect("/")

# VER PROVEEDORES
@app.route("/proveedores")
def proveedores():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM proveedores")
    data = cursor.fetchall()
    return render_template("proveedores.html", proveedores=data)


# AGREGAR
@app.route("/agregar_proveedor", methods=["POST"])
def agregar_proveedor():
    nombre = request.form["nombre"]
    contacto = request.form["contacto"]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO proveedores (nombre, contacto) VALUES (%s,%s)",
        (nombre, contacto)
    )
    conn.commit()

    return redirect("/proveedores")


# ELIMINAR
@app.route("/eliminar_proveedor/<int:id>")
def eliminar_proveedor(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM proveedores WHERE id=%s", (id,))
    conn.commit()
    return redirect("/proveedores")


# EDITAR
@app.route("/editar_proveedor/<int:id>", methods=["GET", "POST"])
def editar_proveedor(id):
    conn = get_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        nombre = request.form["nombre"]
        contacto = request.form["contacto"]

        cursor.execute("""
            UPDATE proveedores 
            SET nombre=%s, contacto=%s 
            WHERE id=%s
        """, (nombre, contacto, id))
        conn.commit()

        return redirect("/proveedores")

    cursor.execute("SELECT * FROM proveedores WHERE id=%s", (id,))
    proveedor = cursor.fetchone()

    return render_template("editar_proveedor.html", proveedor=proveedor)


app.run(debug=True)

