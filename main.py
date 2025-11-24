from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        try:
            nombre = request.form['nombre']
            edad = int(request.form['edad'])
            compras = int(request.form['compras'])
            valorTarros = 9000

            if edad <= 0:
                error = "Error: La edad debe ser un número positivo"
                return render_template('ejercicio1.html', error=error)

            if compras <= 0:
                error = "Error: Las compras deben ser un número positivo"
                return render_template('ejercicio1.html', error=error)

            sinDescuento = compras * valorTarros

            if edad < 18:
                descuento = 0
            elif 18 <= edad <= 30:
                descuento = 15
            else:
                descuento = 25

            conDescuento = sinDescuento * (descuento / 100)
            total = sinDescuento - conDescuento

            return render_template('ejercicio1.html', nombre=nombre, edad=edad, compras=compras, sinDescuento=sinDescuento, conDescuento=conDescuento, total=total)
        except ValueError:
            error = "Ingrese valores validos para edad y compras"
            return render_template('ejericio1.html', error=error)
    return render_template('ejercicio1.html')


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        try:
            nombre = request.form['nombre']
            password = request.form['password']

            registrados = {
                "juan": "admin",
                "pepe": "user"
            }
            if nombre in registrados:
                if registrados[nombre] == password:
                    if nombre == "juan":
                        mensaje = f"Bienvenido administrador {nombre}"
                    else:
                        mensaje = f"Bienvenido usuario {nombre}"
                    return render_template('ejercicio2.html', mensaje=mensaje, nombre=nombre)
                else:
                    error = "Password incorrecto"
                    return render_template('ejercicio2.html', error=error)
            else:
                error = "usuario no encontrado"
                return render_template(ejercicio2.html, error=error)
        except Exception as e:
            error = "Error en el proceso de autenticacion"
            return render_template('ejercicio2.html', error=error)

    return render_template('ejercicio2.html')


if __name__ == '__main__':
    app.run(debug=True)
