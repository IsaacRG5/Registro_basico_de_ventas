def validate_name(nombre):
    if nombre == "":
        print("El nombre no puede estar vacio") 
        return False
    elif nombre.isnumeric():
        print("El nombre no puede ser solo numero")
        return False
    return True
                

                                                                
def validate_precio(precio_unitario):
    if precio_unitario < 0:
        print("El numero no puede ser negativo")
        return False
    return True
                

def validate_cantidad(cantida_compra):
    if cantida_compra < 0:
        print("La cantidad debe de ser mayor a 0")
        return False
    return True

        
print("""
------------Registro de ventas------------
1.Registrar un nuevo producto
2.salir
""")  
try:   
    opcion = int(input("Que accion deseas realizar: "))
            
    
    match opcion:
        case 1: 
            
            while True:
                nombre = input("Nombre del cliente: ")
                if validate_name(nombre):
                    break
            
            while True:   
                precio_unitario = float(input("Precio del producto: "))
                if validate_precio(precio_unitario):
                    break
            
            while True:
                cantida_compra = int(input("Ingrese la cantiadad de compra: "))
                if validate_cantidad(cantida_compra):
                    break
            

            vip = input("Eres vip ? si/no: ").strip().lower()
            
            descuento = 10
            subtotal = precio_unitario*cantida_compra
            
            if vip == "si":
                total = subtotal - (subtotal*descuento)/100
            else:
                total = subtotal
            
                    
            
            print("---------------------------------------")
            print("--------------Factura------------------")
            print("---------------------------------------")
            
            print(f"Nombre del cliente {nombre}")
            print(f"Precio del producto {precio_unitario}")
            print(f"Cantidad de compra del producto {cantida_compra}")
            print(f"Es cliente vip? {vip}")
            print(f"Total a pagar es de: {total}")
            
        case 2:
            print("Saliendo del sistema...")


        case _:
            print("Opción inválida")
                        
except ValueError:
        print("ERROR")