import numpy as np 
import src.validacion as val
import src.metricas as met

def remuestreo(retornos_cruces,semilla):
    
    rng = np.random.default_rng(semilla)
    
    sharpes = []
    
    for _ in range(2000):
        muestra = rng.choice(retornos_cruces,size=len(retornos_cruces),replace=True)
        sharpes.append(met.sharpe(muestra))
        
    bajo,alto = np.percentile(sharpes,[2.5,97.5])
    
    return bajo,alto
    
    
    