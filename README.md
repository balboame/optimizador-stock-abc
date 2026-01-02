# 📦 Optimizador de Inventario (Análisis ABC con Python)

Este proyecto automatiza la clasificación de inventario utilizando la **Ley de Pareto (Regla 80/20)** para identificar los productos críticos de una empresa y generar estrategias de compra diferenciadas.

## 💼 El Problema de Negocio
En la gestión de inventarios, tratar a todos los productos por igual genera dos problemas costosos:
1.  **Quiebres de stock** en productos clave (pérdida de ventas).
2.  **Capital inmovilizado** en productos que no rotan (costo de oportunidad).

El objetivo de este script es segmentar el catálogo automáticamente para priorizar la inversión en los artículos que realmente mueven la aguja financiera.

## 🛠️ Solución Técnica
Desarrollé un script en Python que simula el ciclo completo de un Analista de Datos:
1.  **Ingesta:** Carga datos crudos de ventas desde Excel.
2.  **Procesamiento:** Calcula ingresos totales y acumulados.
3.  **Algoritmo ABC:**
    * **Categoría A (Vitales):** El 80% de los ingresos.
    * **Categoría B (Importantes):** El siguiente 15%.
    * **Categoría C (Triviales):** El último 5%.
4.  **Output:** Genera un reporte en Excel con una columna de "Acción Sugerida" para el equipo de Compras.

## 📊 Visualización de Resultados
El script genera gráficos para entender la distribución del inventario y el impacto de Facturación de un vistazo:

![Gráfico de Pareto](grafico_pareto.png)

> **Insight Clave:** Como se ve en el gráfico, un pequeño grupo de productos (Clase A) es responsable de la gran mayoría de la facturación, validando la Ley de Pareto.

## 🚀 Cómo ejecutar este proyecto

### Prerrequisitos
* Python 3.8+
* Librerías listadas en `requirements.txt`

### Instalación
```bash

pip install -r requirements.txt
