#Proyecto 05: Segmentación de Clientes RFM

Autor
Noelia González

Descripción
Este proyecto tiene como objetivo segmentar clientes utilizando la metodología RFM (Recencia, Frecuencia y Valor Monetario). Se clasifica a los clientes en distintos segmentos basados en su comportamiento de compra, con el fin de identificar perfiles como clientes VIP, leales, nuevos, en riesgo o inactivos.

Datos de entrada
La segmentación se realiza sobre una lista de clientes con la siguiente información:

cliente_id: Identificador único del cliente.
nombre: Nombre del cliente.
frecuencia_compras: Número total de compras realizadas.
gasto_total: Importe total gastado.
dias_ultima_compra: Días transcurridos desde la última compra.
Metodología de Segmentación RFM
Los clientes se clasifican según estas reglas:

Inactivo: Más de 180 días desde la última compra.
VIP: Al menos 10 compras y última compra en los últimos 30 días.
Nuevo: Pocas compras (2 o menos) y última compra reciente (menos de 30 días).
Leal: Compras frecuentes (8 o más) y última compra en los últimos 100 días.
En riesgo: Clientes que no encajan en los anteriores segmentos.
Contenido
Código Python para la clasificación automática de los clientes.
Resumen agregado por segmento con cantidad de clientes y gasto total.
Resultados impresos en consola.
Cómo usarlo
Definir la lista de clientes con los datos necesarios.
Ejecutar el script para clasificar y mostrar los resultados.
Analizar los segmentos para estrategias de marketing o fidelización.
Resultados esperados
Visualización individual de cada cliente con su segmento asignado.
Resumen de cuantos clientes hay en cada segmento y el total gastado.
Facturación total consolidada.

Ejemplo de salida


Segmentación de Clientes RFM:
Ana Silva VIP
Luis Gomez Leal
Carla Ruiz En riesgo
Pedro Diaz Inactivo
Elena Mora Nuevo
Jorge Pino Leal
Sofia Lara VIP
Mario Soto Inactivo
Resumen de Segmentos:
Segmento: VIP
Cantidad de Clientes: 2
Gasto Total: 5600.0 €
Segmento: Leal
Cantidad de Clientes: 2
Gasto Total: 2050.0 €
Segmento: En riesgo
Cantidad de Clientes: 1
Gasto Total: 1850.0 €
Segmento: Inactivo
Cantidad de Clientes: 2
Gasto Total: 105.0 €
Segmento: Nuevo
Cantidad de Clientes: 1
Gasto Total: 180.0 €
Total de Clientes: 8
FACTURACION TOTAL: 9735.0 €
