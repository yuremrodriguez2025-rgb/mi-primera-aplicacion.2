from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', titulo="Inicio - Alto al Bullying")

@app.route('/acuerdos')
def acuerdos():
    return render_template('acuerdos.html', titulo="Acuerdos de Convivencia")

@app.route('/situaciones')
def situaciones():
    return render_template('situaciones.html', titulo="Situaciones de Bullying")

@app.route('/compromiso', methods=['GET', 'POST'])
def compromiso():
    mensaje_respuesta = None
    eleccion_usuario = None
    mensajes = {
        'no_callado': "I choose to defend, not just watch. Silence protects the bully, not the victim.",
        'respeto': "I pledge to treat every classmate with kindness, empathy, and respect every single day.",
        'apoyo': "I commit to standing by anyone who feels excluded and reporting bullying to a trusted adult."
    }
    if request.method == 'POST':
        eleccion_usuario = request.form.get('eleccion')
        mensaje_respuesta = mensajes.get(eleccion_usuario)
    return render_template(
        'compromiso.html',
        titulo="Commitment - My Anti-Bullying Pledge",
        mensaje_respuesta=mensaje_respuesta,
        eleccion_usuario=eleccion_usuario
    )

@app.route('/recursos')
def recursos():
    return render_template('recursos.html', titulo="Recursos y Ayuda")

if __name__ == '__main__':
    app.run(debug=True)
