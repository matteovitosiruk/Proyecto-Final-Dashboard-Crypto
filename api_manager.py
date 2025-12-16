import requests

def obtener_historial(moneda_id, dias):
    """
    Consulta la API de CoinGecko para obtener el historial de precios.
    
    Args:
        moneda_id (str): El ID de la criptomoneda (ej: 'bitcoin', 'ethereum').
        dias (str): Rango de tiempo ('1', '30', '365', etc).
        
    Returns:
        list: Lista de datos [timestamp, precio] o None si hay error.
    """
    url = f"https://api.coingecko.com/api/v3/coins/{moneda_id}/market_chart"
    parametros = {
        'vs_currency': 'usd',
        'days': dias
    }
    
    try:
        # Hacemos la petición a la API
        respuesta = requests.get(url, params=parametros)
        
        # Verificamos si hubo errores (ej: 404 No Encontrado)
        respuesta.raise_for_status()
        
        # Convertimos la respuesta JSON a un diccionario de Python
        datos = respuesta.json()
        
        # Retornamos solo la lista de precios
        return datos.get('prices', [])
    
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")
        return None

# BLOQUE DE PRUEBA (Esto solo se ejecuta si corres este archivo directamente)
if __name__ == "__main__":
    print("Probando conexión con Bitcoin (últimos 30 días)...")
    datos = obtener_historial("bitcoin", "30")
    
    if datos:
        print(f"¡Éxito! Se obtuvieron {len(datos)} puntos de datos.")
        print(f"Primer dato (Fecha/Precio): {datos[0]}")
        print(f"Último dato (Fecha/Precio): {datos[-1]}")
    else:
        print("Falló la prueba.")