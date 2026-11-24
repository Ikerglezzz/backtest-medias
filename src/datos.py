import yfinance as yf
import pandas as pd
from pathlib import Path

CARPETA = Path("data")


def descargar_cierre (ticker, inicio="2010-01-01"):
    nombre = ticker.replace("^","")
    ruta = CARPETA / f"{nombre}.csv"
    
    if ruta.is_file():
        close = pd.read_csv(ruta,index_col=0,parse_dates=True).squeeze("columns")
        close.name = ticker
        return close
    
    datos = yf.download(ticker,start=inicio,auto_adjust=True)
    if datos.empty:
        raise ValueError(f"No se pudieron descargar datos de {ticker}")
    close = datos[("Close",ticker)]
    close.name = ticker
    
    CARPETA.mkdir(exist_ok=True)
    close.to_csv(ruta)
    return close

def revisar_datos (serie):
    
    serie_analysis = {}
    serie_analysis["rows"] = len(serie)
    
    serie_analysis["date_min"] = serie.index.min()
    serie_analysis["date_max"] = serie.index.max()
    
    serie_analysis["duplicates"] = int(serie.index.duplicated().sum())
    
    serie_analysis["nulls"] = int(serie.isnull().sum())
    
    serie_analysis["price_0"] = int((serie <= 0).sum()) 
    
    serie_analysis["index_sorted"] = serie.index.is_monotonic_increasing
    
    serie_analysis["max_gap_days"] = serie.index.to_series().diff().max().days
    
    return serie_analysis
    
    
    
    
    
    
    
    
    

    