# item1.py
# Script para gestionar inventario de dispositivos de red
# --------------------------------------------

# Lista base de dispositivos
dispositivos = [
    "Router 1801", "Router 2901", "Router 2911",
    "Router 4321", "Router 4331",
    "Switch 2960", "Switch 3550", "Switch 3560", "Switch 9200",
    "Access Point Serie Catalyst 9100",
    "Access Point Serie Catalyst 9800",
    "Access Point Serie Catalyst 4800",
    "WLC Controladora Wireless Cisco 3504"
]

# Diccionario para guardar cantidades
inventario = {d: 0 for d in dispositivos}

print("="*60)
print(" INICIO DEL INVENTARIO DE DISPOSITIVOS DE RED ".center(60, "="))
print("Escribe 'Salir' o 'S' en cualquier momento para finalizar.")
print("="*60)

# Pedir cantidades de la lista base
for d in dispositivos:
    entrada = input(f"Ingrese cantidad de {d}: ").strip()
    if entrada.lower() in ("s", "salir"):
        break
    inventario[d] = int(entrada) if entrada.isdigit() else 0

# Permitir agregar dispositivos adicionales
while True:
    nuevo = input("\n¿Desea agregar otro dispositivo? (nombre o 'S' para salir): ").strip()
    if nuevo.lower() in ("s", "salir"):
        break
    cantidad = input(f"Ingrese cantidad de {nuevo}: ").strip()
    if cantidad.lower() in ("s", "salir"):
        break
    inventario[nuevo] = int(cantidad) if cantidad.isdigit() else 0

# Generar reporte
print("\n" + "="*60)
print(" REPORTE FINAL DE INVENTARIO ".center(60, "="))
print("{:<45} {:>10}".format("Dispositivo", "Cantidad"))
print("-"*60)
total = 0
for disp, cant in inventario.items():
    print("{:<45} {:>10}".format(disp, cant))
    total += cant
print("-"*60)
print("{:<45} {:>10}".format("TOTAL DE EQUIPOS", total))
print("="*60)
print(" Fin del reporte. Gracias por usar el sistema ".center(60, "="))
85555151565651
