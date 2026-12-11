paquetes = {
    'TW001': ['Calibre Express', 'relax', 7,True, False, 'Santiago'],
    'TW002': ['Aventura Patagonia', 'aventura', 10, False, True, 'Puerto Montt'],
    'TW003': ['Europa Cultural', 'Cultural', 15,True, True, 'Santiago'],
    'TW004': ['Altiplano Trek', 'aventura', 8,False, True, 'Arica'],
    'TW005': ['Playa Relax', 'relax', 5,True, False, 'La serena'],
    'TW006': ['Santiago Historico', 'Cultural', 3, True, False, 'Santiago'],

}

oferta = {
    'TW001': [850000, 20],
    'TW002': [850000, 12],
    'TW003': [2990000, 0],
    'TW004': [480000, 8],
    'TW005': [390000, 15],
    'TW006': [180000, 25],
}
def leer_opcion():
    while True:
        try:
            opcion = int (input("ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
        except ValueError:
            pass
        print("Debe seleccionar una opcion valida")

def validar_texto (texto):
    return texto.strip() !=""

def validar_sn(valor):
    return valor == "s" or valor == "n"

