class PuestoTrabajo:
    def __init__(self, codigo, descripcion, areaSolicitante, plazasRequeridas, sueldo):
        self.codigo           = codigo
        self.descripcion      = descripcion
        self.areaSolicitante  = areaSolicitante
        self.plazasRequeridas = plazasRequeridas
        self.sueldo           = sueldo
 
    def mostrar(self):
        print("  Código          :", self.codigo)
        print("  Descripción     :", self.descripcion)
        print("  Área Solicitante:", self.areaSolicitante)
        print("  Plazas          :", self.plazasRequeridas)
        print("  Sueldo          : S/.", self.sueldo)
        print("  Total requerido : S/.", self.plazasRequeridas * self.sueldo)
        print("  " + "-"*38)
 
lista = []
 
def validarString(valor, campo):
    while True:
        if len(valor) >= 3:
            return valor
        print("  ERROR:", campo, "debe tener al menos 3 letras.")
        valor = input("  Ingrese " + campo + ": ")
 
def validarEnteroPositivo(campo):
    while True:
        try:
            valor = int(input("  Ingrese " + campo + ": "))
            if valor > 0:
                return valor
            print("  ERROR:", campo, "debe ser mayor a 0.")
        except:
            print("  ERROR: Ingrese un número entero válido.")
 
def validarFloatPositivo(campo):
    while True:
        try:
            valor = float(input("  Ingrese " + campo + ": "))
            if valor > 0:
                return valor
            print("  ERROR:", campo, "debe ser mayor a 0.")
        except:
            print("  ERROR: Ingrese un número válido.")
 
 
def AgregaPuesto():
    print("\n  === AGREGAR PUESTO DE TRABAJO ===")
 
    # Leer datos
    codigo = validarEnteroPositivo("código")
    descripcion = validarString(input("  Ingrese descripción: "), "descripción")
    areaSolicitante = validarString(input("  Ingrese área solicitante: "), "área solicitante")
    plazasRequeridas = validarEnteroPositivo("plazas requeridas")
    sueldo = validarFloatPositivo("sueldo")
 
    for p in lista:
        if p.codigo == codigo:
            print("  ERROR: Ya existe un puesto con ese código.")
            return
        if p.descripcion.lower() == descripcion.lower():
            print("  ERROR: Ya existe un puesto con esa descripción.")
            return
        if p.areaSolicitante.lower() == areaSolicitante.lower():
            print("  ERROR: Ya existe un puesto con esa área solicitante.")
            return
 
    nuevo = PuestoTrabajo(codigo, descripcion, areaSolicitante, plazasRequeridas, sueldo)
    lista.append(nuevo)
    print("   Puesto registrado correctamente.")
 
 
def MostrarTodo():
    print("\n  === LISTA DE PUESTOS (sin ordenar) ===")
    if len(lista) == 0:
        print("  No hay puestos registrados.")
        return
    for p in lista:
        p.mostrar()
 
 
def BorraPuesto():
    print("\n  === BORRAR PUESTO ===")
    if len(lista) == 0:
        print("  No hay puestos registrados.")
        return
 
    codigo = validarEnteroPositivo("código a eliminar")
 
    n = len(lista)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if lista[j].codigo < lista[j + 1].codigo:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
 
    encontrado = False
    i = 0
    while i < len(lista):
        if lista[i].codigo == codigo:
            print("  Eliminando puesto:")
            lista[i].mostrar()
            lista.pop(i)
            encontrado = True
        else:
            i += 1
 
    if encontrado:
        print("  " \
              " Puesto(s) eliminado(s) correctamente.")
    else:
        print("  No se encontró ningún puesto con código", codigo)
 
 
def BuscaSueldo():
    print("\n  === BUSCAR POR SUELDO ===")
    if len(lista) == 0:
        print("  No hay puestos registrados.")
        return
 
    for i in range(1, len(lista)):
        key = lista[i]
        j = i - 1
        while j >= 0 and lista[j].sueldo < key.sueldo:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = key
 
    sueldo = validarFloatPositivo("sueldo a buscar")
 
    izq = 0
    der = len(lista) - 1
    indice = -1
 
    while izq <= der:
        mid = (izq + der) // 2
        if lista[mid].sueldo == sueldo:
            indice = mid
            break
        elif lista[mid].sueldo < sueldo:
            der = mid - 1
        else:
            izq = mid + 1
 
    if indice == -1:
        print("  No se encontró ningún puesto con sueldo S/.", sueldo)
        return
 
    inicio = indice
    while inicio > 0 and lista[inicio - 1].sueldo == sueldo:
        inicio -= 1
 
    fin = indice
    while fin < len(lista) - 1 and lista[fin + 1].sueldo == sueldo:
        fin += 1
 
    print("  Puestos encontrados con sueldo S/.", sueldo)
    for i in range(inicio, fin + 1):
        lista[i].mostrar()
 
 
def PuestosAContratar():
    print("\n  === PUESTOS A CONTRATAR ===")
    if len(lista) == 0:
        print("  No hay puestos registrados.")
        return
 
    presupuesto = validarFloatPositivo("presupuesto total a invertir")
 
    n = len(lista)
    for i in range(n - 1):
        max_idx = i
        for j in range(i + 1, n):
            total_j   = lista[j].plazasRequeridas   * lista[j].sueldo
            total_max = lista[max_idx].plazasRequeridas * lista[max_idx].sueldo
            if total_j > total_max:
                max_idx = j
        lista[i], lista[max_idx] = lista[max_idx], lista[i]
 
    print("  Lista ordenada por total requerido (mayor a menor):")
    print("  Presupuesto disponible: S/.", presupuesto)
    print("  " + "="*38)
 
    acumulado = 0
    contratados = 0
    for p in lista:
        total = p.plazasRequeridas * p.sueldo
        if acumulado + total <= presupuesto:
            acumulado += total
            contratados += 1
            p.mostrar()
            print("  Acumulado hasta aquí: S/.", acumulado)
        else:
            break
 
    if contratados == 0:
        print("  El presupuesto no alcanza para ningún puesto.")
    else:
        print("  Total de puestos a contratar:", contratados)
        print("  Total invertido            : S/.", acumulado)
 

def cargarDatosPrueba():
    lista.append(PuestoTrabajo(101, "Desarrollador Backend",  "Tecnología",    3, 4500.0))
    lista.append(PuestoTrabajo(205, "Analista de Datos",      "Inteligencia",  2, 3800.0))
    lista.append(PuestoTrabajo(310, "Diseñador UX",           "Marketing",     1, 3200.0))
    lista.append(PuestoTrabajo(412, "Gerente de Proyectos",   "Administración",2, 6000.0))
    lista.append(PuestoTrabajo(508, "Soporte Técnico",        "Sistemas",      4, 2500.0))
    lista.append(PuestoTrabajo(615, "Contador Senior",        "Finanzas",      1, 3800.0))
    print("  ✔ 6 puestos de prueba cargados.")
 
def menu():
    cargarDatosPrueba()
    while True:
        print("\n" + "="*45)
        print("   GESTIÓN DE PUESTOS DE TRABAJO")
        print("="*45)
        print("  1 - AgregaPuesto()")
        print("  2 - MostrarTodo()")
        print("  3 - BorraPuesto()")
        print("  4 - BuscaSueldo()")
        print("  5 - PuestosAContratar()")
        print("  6 - Salir")
        print("="*45)
 
        opcion = input("  Seleccione una opción: ")
 
        if opcion == "1":
            AgregaPuesto()
        elif opcion == "2":
            MostrarTodo()
        elif opcion == "3":
            BorraPuesto()
        elif opcion == "4":
            BuscaSueldo()
        elif opcion == "5":
            PuestosAContratar()
        elif opcion == "6":
            print("\n  ¡Hasta luego!\n")
            break
        else:
            print("  Opción inválida. Intente nuevamente.")
menu()