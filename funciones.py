import pandas as pd
import numpy as np
from scipy import stats

def imputar_media(df, columna):
    media = df[columna].mean()
    df[columna] = df[columna].fillna(media)
    return df

def imputar_mediana(df, columna):
    mediana = df[columna].median()
    df[columna] = df[columna].fillna(mediana)
    return df

def imputar_interpolacion_lineal(df, columna):
    df[columna] = df[columna].interpolate(method='linear')
    return df

def imputar_media_geometrica(df, columna):
    media_geometrica = stats.gmean(df[columna].dropna())
    df[columna] = df[columna].fillna(media_geometrica)
    return df

def imputar_media_cuadratica(df, columna):
    media_cuadratica = np.sqrt(np.mean(df[columna].dropna()**2))
    df[columna] = df[columna].fillna(media_cuadratica)
    return df

def imputar_media_armonica(df, columna):
    media_armonica = stats.hmean(df[columna].dropna())
    df[columna] = df[columna].fillna(media_armonica)
    return df

def imputar_cero(df, columna):
    df[columna] = df[columna].fillna(0)
    return df

def calcular_estadisticas(df, columna):
    estadisticas = {
        'media': df[columna].mean(),
        'mediana': df[columna].median(),
        'varianza': df[columna].var()
    }
    return estadisticas

def encontrar_elementos_vacios(df):
    elementos_vacios = df.isnull().sum()
    return elementos_vacios
