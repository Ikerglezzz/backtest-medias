import numpy as np 
import pandas as pd 
from src.senal import retornos_logaritmicos,posicion


def simulacion (precios,corta,larga, costo=0.001):
    
    p = posicion(precios,corta,larga)
    retornos_log = retornos_logaritmicos(precios)
    
    retorno_bruto = p * retornos_log
    
    retorno_neto = retorno_bruto - ((p.diff().abs()) * costo)
    
    resultado = pd.DataFrame({
        "posicion": p,
        "retorno_bruto":retorno_bruto,
        "retorno_neto": retorno_neto
    })
       
    
    return resultado.iloc[larga:]

    
      