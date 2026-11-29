import matplotlib.pyplot as plt
import src.metricas as met
import src.validacion as val
import pandas as pd

def visualizacion_capital (retornos_cruce,retornos_buy):
    
    capital_cruces = met.curva_drawdown(retornos_cruce)
    capital_buy = met.curva_drawdown(retornos_buy)
    
    fig,ax = plt.subplots(figsize=(8,4))
    
    ax.plot(capital_cruces.index,capital_cruces["capital"],label="Cruces de medias moviles")
    ax.plot(capital_buy.index,capital_buy["capital"],label="Buy & Hold")
    
    ax.set_title("Graficas de Capital")
    ax.set_ylabel("Capital")
    ax.set_xlabel("Fecha")
    
    plt.legend()
    plt.tight_layout()
    fig.savefig("../imagenes/Graficas de capital.png",dpi=150)
    
    plt.show()

def drawdown_grafica(retornos_cruce,retornos_buy):
    
    drawdown_cruce = met.curva_drawdown(retornos_cruce)
    drawdown_buy = met.curva_drawdown(retornos_buy)
    
    fig,ax = plt.subplots(figsize=(8,4))
    
    ax.plot(drawdown_cruce.index,drawdown_cruce["drawdown"],label="Cruces de medias moviles")
    ax.plot(drawdown_buy.index,drawdown_buy["drawdown"],label="Buy & Hold")
    
    ax.set_title("Graficas de drawdwon")
    ax.set_ylabel("Drawdown")
    ax.set_xlabel("Fecha")
    
    plt.legend()
    plt.tight_layout()
    fig.savefig("../imagenes/Graficas Drawdown",dpi=150)
    plt.show()
    

def heat_sharpe (precios):
    
    a,b,dic_sharpe = val.entrenamiento(precios)    
    
    serie_sharp = pd.Series(dic_sharpe).unstack()
    fig,ax = plt.subplots(figsize=(8,4))
    img = ax.imshow(serie_sharp,aspect="auto")
    fig.colorbar(img,ax=ax,label="Sharpe (entrenamiento)")
    
    ax.set_xticks(range(len(serie_sharp.columns)), serie_sharp.columns)
    ax.set_yticks(range(len(serie_sharp.index)), serie_sharp.index)
    ax.set_xlabel("Ventana larga (días)")
    ax.set_ylabel("Ventana corta (días)")
    plt.tight_layout()
    fig.savefig("../imagenes/Mapa de calor Sharpe",dpi=150)
    plt.show()
    
    
    