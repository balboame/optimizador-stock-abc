import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker

# --- PASO 1: SIMULACIÓN DE DATOS (INPUT) ---
print("1. Generando archivo de origen simulado...")
datos_excel = {
    'Codigo': ['X1', 'X2', 'X3', 'X4', 'X5', 'X6', 'X7', 'X8', 'X9', 'X10'],
    'Descripcion': ['Notebook Pro', 'Mousepad', 'Teclado', 'Monitor 4K', 'Cable USB',
                    'Silla Gamer', 'Memoria RAM', 'Camara Web', 'Microfono', 'Disco Externo'],
    'Precio': [1200, 5, 40, 300, 3, 250, 80, 50, 90, 110],
    'Ventas_Unidades': [50, 200, 100, 60, 500, 40, 120, 80, 70, 90]
}
df = pd.DataFrame(datos_excel)
# Simulamos que guardamos y leemos el archivo
df.to_excel("reporte_ventas_enero.xlsx", index=False)
df = pd.read_excel("reporte_ventas_enero.xlsx")
print("✅ Datos cargados correctamente.\n")

# --- PASO 2: PROCESAMIENTO (LÓGICA ABC) ---
print("2. Calculando métricas y segmentación ABC...")
df['Ingreso_Total'] = df['Precio'] * df['Ventas_Unidades']
df = df.sort_values(by='Ingreso_Total', ascending=False)

ingreso_total = df['Ingreso_Total'].sum()
df['Participacion_Pct'] = (df['Ingreso_Total'] / ingreso_total) * 100
df['Acumulado_Pct'] = df['Participacion_Pct'].cumsum()

def clasificar_abc(acumulado):
    if acumulado <= 80: return 'A'
    elif acumulado <= 95: return 'B'
    else: return 'C'

df['Categoria_ABC'] = df['Acumulado_Pct'].apply(clasificar_abc)

# Lógica de acción para el equipo de compras
def sugerir_accion(categoria):
    if categoria == 'A': return 'REVISIÓN SEMANAL (CRÍTICO)'
    elif categoria == 'B': return 'Revisión Mensual'
    else: return 'Automatizar / No Priorizar'

df['Accion_Sugerida'] = df['Categoria_ABC'].apply(sugerir_accion)

# --- PASO 3: GENERACIÓN DE REPORTE (OUTPUT) ---
print("3. Exportando resultados...")
columnas_finales = ['Codigo', 'Descripcion', 'Precio', 'Ventas_Unidades', 
                    'Ingreso_Total', 'Categoria_ABC', 'Accion_Sugerida']
df[columnas_finales].to_excel("Reporte_ABC_Procesado.xlsx", index=False)
print("✅ Excel 'Reporte_ABC_Procesado.xlsx' generado.")

# --- PASO 4: VISUALIZACIÓN Y GUARDADO DE IMAGEN ---
print("4. Generando gráfico para el reporte...")
sns.set_theme(style="whitegrid")
df_resumen = df.groupby('Categoria_ABC')['Ingreso_Total'].sum().reset_index()

fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(14, 6))

# Gráfico 1: Cantidad
sns.countplot(data=df, x='Categoria_ABC', order=['A', 'B', 'C'], palette='viridis', hue='Categoria_ABC', legend=False, ax=axes[0])
axes[0].set_title("Cantidad de Productos (SKUs)", fontsize=14, fontweight='bold')
for container in axes[0].containers: axes[0].bar_label(container)

# Gráfico 2: Dinero
sns.barplot(data=df_resumen, x='Categoria_ABC', y='Ingreso_Total', order=['A', 'B', 'C'], palette='viridis', hue='Categoria_ABC', legend=False, ax=axes[1])
axes[1].set_title("Impacto en Facturación ($)", fontsize=14, fontweight='bold')
axes[1].yaxis.set_major_formatter(ticker.FuncFormatter(lambda x, pos: '${:,.0f}'.format(x)))

plt.tight_layout()
# GUARDAMOS LA IMAGEN PARA EL README
plt.savefig("grafico_pareto.png") 
print("✅ Imagen 'grafico_pareto.png' guardada exitosamente.")