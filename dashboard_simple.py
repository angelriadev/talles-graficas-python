#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dashboard de Análisis de Ventas - Versión Simplificada
Curso: Diseño Funcional - Semestre VIII
FESC - Ingeniería de Software
Fecha: 21 de Noviembre de 2025

INSTRUCCIONES:
-------------
1. Lee todo el código antes de empezar
2. Completa las secciones marcadas con TODO
3. Ejecuta el código paso a paso para verificar
4. Personaliza colores y estilos al final
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ============================================================================
# PASO 1: CARGAR LOS DATOS
# ============================================================================
print("=" * 60)
print("PASO 1: CARGANDO DATOS")
print("=" * 60)

# TODO: Descomenta la siguiente línea para cargar los datos
df = pd.read_csv('sales_data_2024.csv')

# EJEMPLO DE DATOS (mientras completas el TODO anterior)
#df = pd.DataFrame({
#   'Date': pd.date_range('2024-01-01', periods=30, freq='D'),
#  'Product': ['Laptop Pro X1', 'Mouse', 'Teclado', 'Monitor', 'Webcam'] * 6,
#'Region': ['Norte', 'Sur', 'Este', 'Oeste', 'Centro'] * 6,
#'Sales': np.random.randint(100000, 1000000, 30),
#'Quantity': np.random.randint(1, 10, 30)
#})

print("✅ Datos cargados")
print(f"   Total de registros: {len(df)}")
print(f"   Columnas: {df.columns.tolist()}")

# ============================================================================
# PASO 2: PREPARAR LA FIGURA PRINCIPAL
# ============================================================================
print("\n" + "=" * 60)
print("PASO 2: CREANDO DASHBOARD")
print("=" * 60)

# Crear una figura grande para nuestro dashboard
fig = plt.figure(figsize=(14, 8))
fig.suptitle('DASHBOARD DE VENTAS - DISEÑO FUNCIONAL',
             fontsize=16, fontweight='bold', color='#C5282F')

# ============================================================================
# PASO 3: CREAR 4 GRÁFICAS BÁSICAS
# ============================================================================

# GRÁFICA 1: Ventas por Producto (Superior Izquierda)
ax1 = plt.subplot(2, 2, 1)

ventas_por_producto = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
top_10 = ventas_por_producto.head(10)

# Convertir a millones
top_10_millones = top_10 / 1_000_000

# Graficar
x_pos = range(len(top_10_millones))
ax1.bar(x_pos, top_10_millones.values, color='#FF5733')

# Etiquetas
ax1.set_xticks(x_pos)
ax1.set_xticklabels(top_10_millones.index, rotation=30, fontsize=8)

ax1.set_title('Top 10 Productos por Ventas (millones USD)')
ax1.set_ylabel('Ventas (Millones)')



print("✅ Gráfica 1: Ventas por Producto creada")

# ------------------------------------
# GRÁFICA 2: Distribución por Región (Superior Derecha)
# ------------------------------------
ax2 = plt.subplot(2, 2, 2)  # 2 filas, 2 columnas, posición 2

# TODO: Calcula las ventas por región
ventas_por_region = df.groupby('Region')['Sales'].sum()

# TODO: Crea una gráfica de pastel
# Pista: usa ax2.pie(valores, labels=etiquetas, autopct='%1.1f%%')
colores = ['#C5282F', '#0077BE', '#28A745', '#FFC107', '#6C757D']
ax2.pie(ventas_por_region.values,
        labels=ventas_por_region.index,
        colors=colores,
        autopct='%1.1f%%')
ax2.set_title('Distribución por Región')

print("✅ Gráfica 2: Distribución por Región creada")

# GRÁFICA 3: Tendencia de Ventas (Inferior Izquierda)
ax3 = plt.subplot(2, 2, 3)

ventas_diarias = df.groupby('Date')['Sales'].sum()

# Convertir a millones
ventas_diarias_millones = ventas_diarias / 1_000_000

# Línea de tendencia
ax3.plot(ventas_diarias_millones.index, ventas_diarias_millones.values,
         color='#8E44AD', linewidth=2, marker='o', markersize=4)

ax3.set_title('Tendencia de Ventas Diarias (millones USD)')
ax3.set_xlabel('Fecha')
ax3.set_ylabel('Ventas (Millones)')
ax3.grid(True, alpha=0.3)

# Mostrar una fecha por semana
ax3.set_xticks(ventas_diarias_millones.index[::7])
ax3.tick_params(axis='x', rotation=30, labelsize=8)



print("✅ Gráfica 3: Tendencia de Ventas creada")

# ------------------------------------
# GRÁFICA 4: Top 5 Productos Más Vendidos (Inferior Derecha)
# ------------------------------------
ax4 = plt.subplot(2, 2, 4)

# Top 5 productos más vendidos (ya ordenados en ventas_por_producto)
top_5_productos = ventas_por_producto.nlargest(5)

# Convertir a millones
top_5_millones = top_5_productos / 1_000_000

y_pos = range(len(top_5_millones))
ax4.barh(y_pos, top_5_millones.values, color="#4A47A3")

ax4.set_yticks(y_pos)
ax4.set_yticklabels(top_5_millones.index)

ax4.set_title('Top 5 Productos Más Vendidos (millones USD)')
ax4.set_xlabel('Ventas (Millones)')


print("✅ Gráfica 4: Top 5 Productos creada")

# ============================================================================
# PASO 4: AJUSTAR EL LAYOUT
# ============================================================================
plt.tight_layout()

# ============================================================================
# PASO 5: GUARDAR Y MOSTRAR
# ============================================================================
print("\n" + "=" * 60)
print("PASO 5: GUARDANDO DASHBOARD")
print("=" * 60)

# TODO: Guarda el dashboard como imagen
# Pista: usa plt.savefig('nombre_archivo.png', dpi=150)
plt.savefig('mi_dashboard_ventas.png', dpi=150, bbox_inches='tight')
print("✅ Dashboard guardado como 'mi_dashboard_ventas.png'")

# Mostrar el dashboard
plt.show()

print("\n" + "=" * 60)
print("¡FELICITACIONES! HAS COMPLETADO TU PRIMER DASHBOARD")
print("=" * 60)

# ============================================================================
# EJERCICIOS ADICIONALES (OPCIONAL)
# ============================================================================
"""
RETOS PARA MEJORAR TU DASHBOARD:
--------------------------------
1. Cambia los colores de las gráficas
2. Agrega más información a los títulos
3. Modifica el tamaño de la figura
4. Experimenta con diferentes tipos de gráficas
5. Agrega una quinta gráfica con información adicional

PREGUNTAS DE COMPRENSIÓN:
-------------------------
1. ¿Qué hace la función groupby()?
2. ¿Para qué sirve tight_layout()?
3. ¿Cómo cambiarías el tamaño de la figura?
4. ¿Qué diferencia hay entre plot() y bar()?
5. ¿Cómo agregarías una leyenda a las gráficas?
"""