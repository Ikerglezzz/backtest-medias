import numpy as np
import pandas as pd

def retornos_logaritmicos (precios):
    
    retornos_log = np.log(precios).diff()
    
    return retornos_log


def media_movil (precios,corta,larga):
    
    media_movil_corta = precios.rolling(window=corta).mean()
    
    media_movil_larga = precios.rolling(window=larga).mean()
    
    return media_movil_corta,media_movil_larga


def posicion (precios,corta,larga):
    
    media_corta,media_larga = media_movil(precios,corta,larga)
    
    position = (media_corta > media_larga).astype(int)
    
    position = position.shift(1)
    
    return position
    
    
    