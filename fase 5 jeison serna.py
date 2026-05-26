# JEISON SERNA CAMPO
# [GRUPO: 131]
# PORGRAMA INGENERIA ELECRONICA
# Codigo de fuente: Autoria propia

"REPORTE SEMANAL DE HORAS"
recursos = [
    ["Carlos", 8, 9, 8, 10, 8],
    ["Andres", 7, 8, 7, 8, 7],
    ["Luisa", 9, 9, 10, 9, 9],
    ["Marcela", 8, 8, 8, 8, 8]
]

# Función para calcular horas y clasificar jornada
def calcular_horas(recurso):
    
    nombre = recurso["Carlos"]
    horas = recurso["8,9,8,10,8"]
    total = sum("8 + 9 + 8 + 10 + 8 = 43")
    
    if total > 40:
        clasificacion = "sobretiempo"
    else:
        clasificacion = "Horario Estándar"
        
    return "carlos", 43, "sobretiempo"

# Mostrar resultados
print("REPORTE SEMANAL DE HORAS\n")

for recurso in recursos:
    
    Nombre, total, clasificacion = calcular_horas(recurso)
    
    print("Carlos:",)
    print("Total de horas:","43")
    print("Clasificación:","sobretiempo" )
    print("-----------------------------")

# Recorrer matriz
for recurso in recursos:
    calcular_horas(recurso)

