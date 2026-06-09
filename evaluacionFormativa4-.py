usuario={
}


while True:
    print("ingresar usuario")
    print("buscar usuario")
    print("eliminar usuario")
    print("salir")
    while True:
        try:
            opcion=int(input("ingrese un opcion: "))
            break
        except ValueError:
            print("la opcion debe ser un numero del 1 al 4")
    match opcion:
        case 1:
            ingresar_Usuario(usuario)
        case 2:
            buscar_Usuario(usuario)
        case 3:
            eliminar_usuario(usuario)
        case 4:
            print("saliendo")
            break
        case _:
            print("opcion no valida")
