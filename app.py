from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/premio', methods=['POST'])
def premio():
    value1 = request.form['value1']
    value2 = int(request.form['value2'])
    value3 = int(request.form['value3'])
    value4 = int(request.form['value4'])
    
    numero_ganador = random.randint(1, 100)
    
    if numero_ganador == value2:
        resultado = premio 
        print("Ganaste el premio completo :)")
    elif numero_ganador == value3:
        resultado = premio * 0.5
        print("Ganaste la mitad del premio")
    elif numero_ganador == value4:
        resultado = premio * 0.1
        print("Ganaste solo el 10% del premio")
    else:
        resultado = 0
        print("No ganaste nada, suerte para la proxima :(")
        
    return render_template('premio.html', resultado = resultado, numero = numero_ganador)
    
    
if __name__ == '__main__':
    app.run()