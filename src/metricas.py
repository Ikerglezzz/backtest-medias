import pandas as pd 
import numpy as np 

def retorno_anualizado (retornos, dias=252):
    
    r = (retornos.mean())* dias
    r = np.exp(r)-1
    return r 

def volatilidad_anualizada (retornos,dias=252):
    
    volatilidad = retornos.std()
    
    volatilidad = volatilidad * np.sqrt(dias)
    
    return volatilidad

def sharpe (retornos):
    
    r = retorno_anualizado(retornos)
    v = volatilidad_anualizada(retornos)
    
    if np.isclose(v, 0):
        return 0.0
    
    s = r / v
    
    return s

def curva_drawdown (retornos):
    
    draw = {}
    
    draw["capital"] = np.exp((retornos.cumsum()))
    draw["maximo"] = np.maximum(draw["capital"].cummax(), 1)
    draw["drawdown"] = (draw["capital"]/ draw["maximo"]) - 1
    
    return pd.DataFrame(draw)

def drawdown_maximo (retornos):
    
    d = curva_drawdown(retornos)
    
    return d["drawdown"].min()

def resumen_retornos (retornos):
    
    res = {}
    res["retorno_anualizado"] = retorno_anualizado(retornos)
    res["volatilidad_anualizada"] = volatilidad_anualizada(retornos) 
    res["sharpe"] = sharpe(retornos)
    res["curva_drawdown"] = curva_drawdown(retornos)
    res["drawdown_maximo"] = drawdown_maximo(retornos)
    
    return res   
    