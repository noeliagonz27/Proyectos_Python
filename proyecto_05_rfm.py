# PROYECTO 05: SEGMENTACION DE CLIENTES RFM
# Autor: [Noelia González]

clientes_rfm = [
{"cliente_id": "CL01", "nombre": "Ana Silva", "frecuencia_compras": 15, 
"gasto_total": 2400.0, "dias_ultima_compra": 5},
{"cliente_id": "CL02", "nombre": "Luis Gomez", "frecuencia_compras": 8, 
"gasto_total": 950.0, "dias_ultima_compra": 20},
{"cliente_id": "CL03", "nombre": "Carla Ruiz", "frecuencia_compras": 12, 
"gasto_total": 1850.0, "dias_ultima_compra": 110},
{"cliente_id": "CL04", "nombre": "Pedro Diaz", "frecuencia_compras": 1, 
"gasto_total": 45.0, "dias_ultima_compra": 240},
{"cliente_id": "CL05", "nombre": "Elena Mora", "frecuencia_compras": 2, 
"gasto_total": 180.0, "dias_ultima_compra": 12},
{"cliente_id": "CL06", "nombre": "Jorge Pino", "frecuencia_compras": 9, 
"gasto_total": 1100.0, "dias_ultima_compra": 95},
{"cliente_id": "CL07", "nombre": "Sofia Lara", "frecuencia_compras": 20, 
"gasto_total": 3200.0, "dias_ultima_compra": 3},
{"cliente_id": "CL08", "nombre": "Mario Soto", "frecuencia_compras": 1, 
"gasto_total": 60.0, "dias_ultima_compra": 300},
]

# 1. Función para clasificar clientes según RFM
def clasificar_clientes_rfm(clientes):

    # Obtener los datos del cliente
    frecuencia = clientes["frecuencia_compras"]
    dias = clientes["dias_ultima_compra"]
    gasto_total = clientes["gasto_total"]

    if clientes["dias_ultima_compra"] >= 180:
        segmento = "Inactivo"
    elif frecuencia >= 10 and dias <= 1800 and dias <= 30:
        segmento = "VIP"
    elif frecuencia <=2 and dias <=30:
        segmento = "Nuevo"
    elif frecuencia >=8 and dias <=100:
        segmento = "Leal"
    else: 
        segmento = "En riesgo" 
        return segmento

#2. Clasificar clientes y mostrar resultados
print("\nSegmentación de Clientes RFM:\n")
for cliente in clientes_rfm:
    cliente["segmento"]= clasificar_clientes_rfm(cliente)
    print(cliente["nombre"],cliente["segmento"])

#3. Crear resumen de segmentos
resumen_segmentos = {}
for cliente in clientes_rfm:
    segmento = cliente["segmento"]
    if segmento not in resumen_segmentos:
        resumen_segmentos[segmento] = {
            "cantidad": 0,
            "gasto_total": 0
        }
    resumen_segmentos[segmento]["cantidad"] += 1
    resumen_segmentos[segmento]["gasto_total"] += cliente["gasto_total"]

#4. Mostrar resumen de segmentos
print("\nResumen de Segmentos:\n")
for segmento, datos in resumen_segmentos.items():
    print("\nSegmento:", segmento)
    print("Cantidad de Clientes:", datos["cantidad"])
    print("Gasto Total:", datos["gasto_total"], "€")

#5. Resultado general
print("\nTotal de Clientes:", len(clientes_rfm))
print(
    "FACTURACION TOTAL:", sum(cliente["gasto_total"] for cliente in clientes_rfm), "€"
)