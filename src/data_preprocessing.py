import pandas as pd

def clean_data(file_path):
    """
    Función para limpiar datasets de COVID-19
    """
    df = pd.read_csv(file_path)
    
    # Convertir columnas de fecha a datetime si es necesario
    for col in df.columns[4:]:  # asumiendo que las primeras 4 columnas no son fechas
        df[col] = pd.to_numeric(df[col], errors='coerce')
    
    # Rellenar valores nulos con 0
    df = df.fillna(0)
    
    return df