from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_POR_TARRO = 9000


def formatear_valor(moneda):
    return f"${moneda:,.0f}".replace(",", ".")


def calcular_compra(edad, cantidad_tarros):
    total_sin_descuento = cantidad_tarros * PRECIO_POR_TARRO
    if edad < 18:
        descuento_porcentaje = 0
    elif edad <= 30:
        descuento_porcentaje = 15
    else:
        descuento_porcentaje = 25
    valor_descuento = int(total_sin_descuento * descuento_porcentaje / 100)
    total_final = total_sin_descuento - valor_descuento
    return total_sin_descuento, descuento_porcentaje, valor_descuento, total_final


def validar_usuario(nombre_usuario, contrasena):
    if nombre_usuario == 'juan' and contrasena == 'admin':
        return 'Bienvenido administrador juan'
    if nombre_usuario == 'pepe' and contrasena == 'user':
        return 'Bienvenido usuario pepe'
    return 'Usuario o contraseña incorrectos'


@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    error = ''
    valores = {'nombre': '', 'edad': '', 'tarros': ''}
    if request.method == 'POST':
        valores['nombre'] = request.form.get('nombre', '').strip()
        edad_texto = request.form.get('edad', '').strip()
        tarros_texto = request.form.get('tarros', '').strip()
        valores['edad'] = edad_texto
        valores['tarros'] = tarros_texto

        if not valores['nombre']:
            error = 'Por favor ingresa tu nombre.'
        else:
            try:
                edad = int(edad_texto)
            except ValueError:
                error = 'La edad debe ser un número entero.'
                edad = None
            if error == '':
                if edad is None or edad < 0:
                    error = 'La edad debe ser un número positivo.'
        if error == '':
            try:
                cantidad_tarros = int(tarros_texto)
            except ValueError:
                error = 'La cantidad de tarros debe ser un número entero.'
                cantidad_tarros = None
            if error == '' and (cantidad_tarros is None or cantidad_tarros <= 0):
                error = 'La cantidad de tarros debe ser mayor que cero.'

        if error == '':
            total_sin_descuento, porcentaje_descuento, valor_descuento, total_final = calcular_compra(
                edad, cantidad_tarros
            )
            datos = {
                'titulo': 'Resultado Ejercicio 1',
                'nombre': valores['nombre'],
                'edad': edad,
                'tarros': cantidad_tarros,
                'total_sin_descuento': formatear_valor(total_sin_descuento),
                'porcentaje_descuento': f'{porcentaje_descuento}%',
                'valor_descuento': formatear_valor(valor_descuento),
                'total_final': formatear_valor(total_final),
                'volver_ejercicio': '/ejercicio1',
            }
            return render_template('resultado.html', datos=datos)

    return render_template('ejercicio1.html', error=error, valores=valores)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    error = ''
    valores = {'usuario': ''}
    if request.method == 'POST':
        usuario = request.form.get('usuario', '').strip()
        contrasena = request.form.get('contrasena', '').strip()
        valores['usuario'] = usuario

        if not usuario or not contrasena:
            error = 'Por favor ingresa el usuario y la contraseña.'
        else:
            mensaje = validar_usuario(usuario, contrasena)
            datos = {
                'titulo': 'Resultado Ejercicio 2',
                'mensaje': mensaje,
                'volver_ejercicio': '/ejercicio2',
            }
            return render_template('resultado.html', datos=datos)

    return render_template('ejercicio2.html', error=error, valores=valores)


if __name__ == '__main__':
    app.run(debug=True)
