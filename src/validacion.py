import pandas as pd 
import numpy as np
import src.metricas as mr
import src.simulacion as sim


def corte (retornos):
    
    c = len(retornos)
    c = round((c * .70))
    
    return retornos.index[c]


def entrenamiento (precios):
    
    fecha_prueba = corte(precios)
    serie_entrenamiento = precios[precios.index < fecha_prueba]
    
    pares = []
    
    for a in range(5,61,5):
        for b in range(50,251,10):
            if a < b :
                pares.append((a,b))
    
    sharpe_dic = {}
    fecha_inicio = serie_entrenamiento.index[250]
            
    for a,b in pares:
        serie_sim = sim.simulacion(serie_entrenamiento,a,b)
        serie_neto = serie_sim["retorno_neto"]
        serie_neto = serie_neto[serie_neto.index >= fecha_inicio]
        sharpe_neto = mr.sharpe(serie_neto)
        
        sharpe_dic[(a,b)] = sharpe_neto
        
    maximo = max(sharpe_dic, key=sharpe_dic.get)
        
    return sharpe_dic[maximo],maximo,sharpe_dic
        
        
    
def prueba_estrategia (precios,corta,larga):
    
    fecha_prueba = corte(precios)
    
    estrategia_medias = sim.simulacion(precios,corta,larga)
    
    retornos_estrategia_medias = estrategia_medias["retorno_neto"]
    
    retornos_estrategia_medias = retornos_estrategia_medias[retornos_estrategia_medias.index >= fecha_prueba]
    
    sharpe_estra_medias = mr.sharpe(retornos_estrategia_medias)
    
    retornos_buy = sim.retornos_logaritmicos(precios)
    retornos_buy = retornos_buy[retornos_buy.index >= fecha_prueba]
    
    sharpe_buy = mr.sharpe(retornos_buy)
    
    return sharpe_estra_medias,sharpe_buy,retornos_estrategia_medias,retornos_buy
    
    
    
    
    

