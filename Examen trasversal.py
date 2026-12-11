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

def validar_tipo (valor, permitidos):
    for tipo in permitidos:
        if valor == tipo:
            return True
    return False

def buscar_codigo(dicionario, codigo):
    for clave in dicionario:
        if clave == codigo:
            return True
    return False

def total_unidades(datos,oferta,criterios):
    total = 0
    for codigo in datos:
        if datos[codigo][1].lower() == criterios.lower():
            total += oferta [codigo][1]
    print("Total de Unidades", total)

def buscar_precio(datos, oferta,minimo,maximo):
    resultados = []
    for codigo in oferta:
        if minimo <= oferta [codigo][0] <= maximo and oferta [codigo][1]> 0:
            resultados.append(datos[codigo][0] + "--" + codigo)
        resultados.sort()
    
        if len[resultados] == 0:
            print("no hay registro")
    
        for resultado in resultados:
            print(resultado)

def actualizar_precio(oferta,codigo,precio):
    if buscar_codigo[oferta,codigo]:
        oferta [codigo][0] = precio
        return True
    return False

def agregar_registro(datos, stock, codigo, ficha, precio, unidades):
    if buscar_codigo(datos,codigo) or buscar_codigo(stock, codigo):
        return False
    datos [codigo] = ficha
    stock [codigo] = [precio, unidades]
    return True

def eliminar_registro(datos,stock,codigo):
    if buscar_codigo(datos,codigo) or buscar_codigo(stock,codigo):
        del datos [codigo]
        del stock [codigo]
        return True
    return False

while True:
    print("========== Menu Principal ==========")
    print("1. Cupos por tipo de paquete")
    print("2. Busqueda de paquetes por rango de precio")
    print("3. Actualizar precio de paquete")
    print("4. agregar paquete")
    print("5. Eliminar paquete")
    print("6. Salir")
    print("====================================")
    opcion = leer_opcion()
    if opcion == 1:
        criterios = input("ingrese el tipo de paquete a consultar: ")
        total_unidades(paquetes,oferta,criterios)

    elif opcion == 2:
        while True:
            try:
                minimo = int(input("Ingrese precio minimo: "))
                maximo = int(input("Ingrese precio maximo: "))
                if 0 <= minimo <= maximo:
                    break
                print("codigo invalido")
            except ValueError:
                print("Debe de ingresar valores enteros")
        buscar_precio(paquetes,oferta,minimo,maximo)

    elif opcion == 3:
        seguir = "s"
        while seguir == "s":
            codigo = input("ingrese el codigo del paquete: ").strip().upper
            try:
                precio = int(input("ingrese nuevo precio: "))
                if precio <= 0:
                    print("precio invalido")
                
                elif actualizar_precio(oferta,codigo,precio):
                    print("precio actualizado")

                else:
                    print("El codigo no existe")
            
            except ValueError:
                print("Debe de ingresar un numero entero")
            seguir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

    elif opcion == 5:
        
        codigo = input("ingrese el codigo que desea eliminar: ").strip().lower()
        
        if eliminar_registro(paquetes,oferta,codigo):
            print("Paquete eliminado")
        else:
            print("el codigo no existe")

    else:
        print("programa finalizado")
        break