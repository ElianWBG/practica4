def funcion_a(funcion_b):
    def funcion_c(*args, **kwargs):
        print ("="*40)
        funcion_b(*args,**kwargs)
        print("="*40)
        return
    return funcion_c
    
@funcion_a
def Titulo():
    print("ACTUALIZANDO PRODUCTO")
    return  

class Producto():
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self._precio = precio
        self.__stock = stock
    @property
    def precio(self):
        return self._precio

    @property
    def stock(self):
        return self.__stock


 
    @precio.setter
    def precio(self, n_precio):
        Titulo()
        if n_precio > 0:
            print ("Precio valido")
            self._precio = n_precio
        else:
            print ("precio no valido")

           
    @stock.setter
    def stock(self,n_stock):
        Titulo()
        if n_stock > 0:
            print("stock valido")
            self.__stock = n_stock
        else:
            print ("stock invalido")


    def mostrar_productos(self):
        print(f"Nombre: {self.nombre}.| Precio: {self._precio}. | Stock: {self.__stock}")
        return

producto = Producto("Camisa", 100, 20)

print(producto.nombre)
print(producto.precio)
print(producto.stock)

producto.precio = -100  
producto.precio = 500   

producto.stock = -10    
producto.stock = 50     