import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import datetime
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

# Importamos el módulo de conexión (este es obligatorio para que funcione)
from api_manager import obtener_historial

# --- IMPORTACIÓN SEGURA DE MÓDULOS PROPIOS ---
# Intentamos importar tu módulo de procesamiento de datos.
# Si no existe el archivo data_processing.py, el programa avisará pero NO se romperá.
try:
    from data_processing import guardar_datos_csv
    PUEDE_EXPORTAR = True
except ImportError:
    PUEDE_EXPORTAR = False
    print("⚠️  AVISO: No se encontró 'data_processing.py'. La función de exportar estará desactivada.")

# --- BLOQUE DE IMPORTACIÓN SEGURA LIBRERÍA EXTERNA ---
# Intentamos importar la librería para el mouse (mplcursors).
try:
    import mplcursors
    TIENE_CURSOR = True  # ¡Éxito! Podemos usar tooltips
except ImportError:
    TIENE_CURSOR = False # Falló, desactivamos la funcionalidad del mouse
    print("Aviso: 'mplcursors' no está instalado. Los gráficos no tendrán tooltips interactivos.")
# ------------------------------------

console = Console()

def procesar_datos(datos_crudos):
    """
    Convierte los datos crudos de la API en listas de fechas y precios.
    """
    fechas = []
    precios = []
    
    for item in datos_crudos:
        # La API devuelve fecha en milisegundos, convertimos a fecha real
        timestamp = item[0]
        precio = item[1]
        fecha_real = datetime.datetime.fromtimestamp(timestamp / 1000)
        
        fechas.append(fecha_real)
        precios.append(precio)
        
    return fechas, precios

def mostrar_grafico(fechas, precios, nombre_moneda, dias):
    """
    Crea el gráfico estilizado.
    """
    # Usamos un estilo visual limpio de matplotlib
    plt.style.use('bmh') 
    
    # Creamos la figura y los ejes
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Dibujamos la línea principal
    linea, = ax.plot(fechas, precios, label=f'Precio {nombre_moneda}', color='#2980b9')
    
    # Relleno debajo de la curva (Efecto visual)
    ax.fill_between(fechas, precios, color='#2980b9', alpha=0.2)
    
    # Configuración de títulos y ejes
    ax.set_title(f'Evolución de {nombre_moneda.upper()} - Últimos {dias} días', fontsize=14)
    ax.set_ylabel('Precio (USD)')
    ax.set_xlabel('Fecha')
    
    # Formato de dinero en el eje Y (agrega el signo $)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.2f}'))
    
    # Acomodar fechas en el eje X para que no se pisen
    fig.autofmt_xdate()
    
    # --- LOGICA DEL CURSOR INTERACTIVO ---
    if TIENE_CURSOR:
        cursor = mplcursors.cursor(linea, hover=True)
        
        @cursor.connect("add")
        def on_add(sel):
            fecha_texto = mdates.num2date(sel.target[0]).strftime('%d/%m %H:%M')
            sel.annotation.set_text(f"{fecha_texto}\n${sel.target[1]:,.2f}")
            sel.annotation.get_bbox_patch().set(fc="white", alpha=0.9)
    # -------------------------------------
    
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend()
    plt.show()

def main():
    while True:
        console.clear()
        console.print(Panel.fit("📊 [bold blue]VISUALIZADOR CRYPTO[/bold blue] 📊", border_style="blue"))
        
        console.print("\n[1] Consultar Precio y Gráfico")
        console.print("[2] Salir")
        
        opcion = Prompt.ask("\nElige una opción", choices=["1", "2"])
        
        if opcion == "2":
            console.print("[yellow]¡Adiós![/yellow]")
            break
            
        # 1. Pedir Moneda
        moneda = Prompt.ask("Ingresa la criptomoneda (ej: bitcoin, ethereum, cardano)").lower()
        
        # 2. Pedir Tiempo
        console.print("\n¿Qué historial quieres ver?")
        console.print("[1] 24 Horas")
        console.print("[2] 30 Días (Mes)")
        console.print("[3] 365 Días (Año)")
        rango = Prompt.ask("Elige", choices=["1", "2", "3"])
        
        mapa_dias = {"1": "1", "2": "30", "3": "365"}
        dias_elegidos = mapa_dias[rango]
        
        # 3. Buscar datos
        with console.status("[bold green]Consultando API de CoinGecko...[/bold green]"):
            datos = obtener_historial(moneda, dias_elegidos)
            
        if datos:
            fechas, precios = procesar_datos(datos)
            precio_actual = precios[-1]
            
            console.print(f"\n✅ [bold]Datos recibidos.[/bold]")
            console.print(f"💰 Precio actual de {moneda}: [green]${precio_actual:,.2f} USD[/green]")
            console.print("📈 Generando gráfico...")
            
            # Mostramos el gráfico
            mostrar_grafico(fechas, precios, moneda, dias_elegidos)
            
            # --- PREGUNTA PARA EXPORTAR ---
            # Solo mostramos esta opción si el archivo data_processing.py se cargó correctamente
            if PUEDE_EXPORTAR:
                if Prompt.ask("\n¿Deseas exportar estos datos a un archivo CSV?", choices=["s", "n"]) == "s":
                    guardar_datos_csv(fechas, precios, moneda)
                    Prompt.ask("\nPresiona Enter para continuar...")
            else:
                console.print("\n[dim](La exportación está desactivada porque falta data_processing.py)[/dim]")
                Prompt.ask("\nPresiona Enter para continuar...")
            # ------------------------------
            
        else:
            console.print(f"\n[bold red]Error:[/bold red] No se encontraron datos para '{moneda}'.")
            Prompt.ask("Presiona Enter para continuar...")

if __name__ == "__main__":
    main()