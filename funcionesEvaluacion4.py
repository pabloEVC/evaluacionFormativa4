def validar_Pass(usuario):
    passUsuario=input("ingrese contraseña: ")
    if len(passUsuario)<8:
        print("la contraseña debe ser mayor a 8 caracteres y alfanumerico")
        return False
    elif not any (c.isdigit() for c in passUsuario):
        print("la contraseña debe ser mayor a 8 caracteres y alfanumerico")
        return False
    elif not any (c.isalpha() for c in passUsuario):
        print("la contraseña debe ser mayor a 8 caracteres y alfanumerico")
        return False
    elif " " in passUsuario:
        print("la contraseña debe ser mayor a 8 caracteres y alfanumerico")
        return False
    return True
def ingresar_Usuario(usuario):
    
    nombreUsuario=input("ingrese un nombre de usuario: ").title()
    if nombreUsuario in usuario:
        print("usuario ya ingresado")
        return
    
    sexoUsuario=input("ingrese sexo M/F: ").upper()
    if "M" or "F" in sexoUsuario:
        
        print("debe ingresar M o F")
    else:
        return
    
    
    contraseña=input("ingrese contraseña: ")
    if not validar_Pass:
        print("la contraseña debe alfanumerica y sin espacios ")
        return
    
    usuario[nombreUsuario]={"sexo": sexoUsuario , "password": contraseña}
    

    

def buscar_Usuario(usuario):
    nombreUsuario=input("ingrese usuario: ").title()

    if nombreUsuario in usuario:
        print("usuario encontrado")
        print("nombre:", nombreUsuario)
        print("sexo: ",usuario[nombreUsuario]["sexo"])
        print("contraseña: ",usuario[nombreUsuario]["password"])
    else:
        print("usuario no encontrado")
def eliminar_usuario(usuario):
    nombreUsuario=input("escriba el usuario a eleminar").title()
    if nombreUsuario in usuario:
        del usuario[nombreUsuario]
        print("usuario eliminado")
    else:
        print("el usuario no existe")