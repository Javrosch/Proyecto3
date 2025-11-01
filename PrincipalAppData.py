from flask import Flask, request, jsonify
import pandas as pd
from funciones import calcular_estadisticas, imputar_media, imputar_mediana, imputar_interpolacion_lineal, imputar_media_geometrica, imputar_media_cuadratica, imputar_media_armonica, imputar_cero, encontrar_elementos_vacios

app = Flask(__name__)

@app.route('/imputar', methods=['POST'])
def imputar():
    
    archivo = request.files['archivo']
    df = pd.read_csv(archivo)
    columna = request.form['columna']
    metodo = request.form['metodo']

    estadisticas_antes = calcular_estadisticas(df, columna)

    elementos_vacios = encontrar_elementos_vacios(df)
    print(elementos_vacios)

    if metodo == 'media':
        df = imputar_media(df, columna)
    elif metodo == 'mediana':
        df = imputar_mediana(df, columna)
    elif metodo == 'interpolacion_lineal':
        df = imputar_interpolacion_lineal(df, columna)
    elif metodo == 'media_geometrica':
        df = imputar_media_geometrica(df, columna)
    elif metodo == 'media_cuadratica':
        df = imputar_media_cuadratica(df, columna)
    elif metodo == 'media_armonica':
        df = imputar_media_armonica(df, columna)
    elif metodo == 'cero':
        df = imputar_cero(df, columna)

    estadisticas_despues = calcular_estadisticas(df, columna)

    return jsonify({
        'estadisticas_antes': estadisticas_antes,
        'estadisticas_despues': estadisticas_despues
    })



    if _name_ == '_main_':
      app.run(host='0.0.0.0', port=5050)
