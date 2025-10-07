menuOpciones=0

ListaAprendices=[]
while menuOpciones != 3:
    print("Bienvenidos a la empresa satrak")
    print("👋")

    print("1. presiona 1 para registrar un aprendiz: ")
    print("2. presiona 2 para ver la lista de aprendices:")
    print("3. presiona 3 para salir: ")

    menuOpciones = int(input("\ningrese la opcion que desea: "))


    if menuOpciones == 1:
        print("🖋️ Comenzaremos a crear una lista de aprendices:\n")

        diccionarioAprendices={}
       
        diccionarioAprendices["id"]=int(input("Digita el id de un aprendiz:"))
        diccionarioAprendices["nombre"]=input("Digita el nombre de un aprendiz:")
        diccionarioAprendices["edad"]=int(input("Digita la edad del aprendiz:"))
        diccionarioAprendices["telefono"]=int(input("Digita el telefono del aprendiz:"))
        

        ListaAprendices.append(diccionarioAprendices)
        print("\n Exito para la informacion✅")   
    elif menuOpciones == 2:
        print("💻 Revisaremos nuestra lista:\n")
    elif menuOpciones ==3:
        print("⏳ Estamos verificandno:\n")
    else:
        print("🚫 Aun no contamos con esa opcion...\n")