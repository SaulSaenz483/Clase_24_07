class Node:
    def __init__(self, contenido):
        self.data = contenido
        self.next = None #Nono == NULL

class ListaSimplementeEnlazada:
    def __init__(self):
        self.head = None

    def insertarAlFinal(self, contenido):
        nuevoNodo= Node(contenido) #Genera el nodo con el dato
        if self.head is None: #Si la lista está vacía
            self.head = nuevoNodo #El nodo creado se convierte en el primer nodo de la lista
        else:
            actual= self.head #Se crea un nodo temporal para recorrer la lista
            while actual.next is not None:
                actual = actual.next #Se recorre la lista
            actual.next = nuevoNodo

    def insertarAlInicio(self, contenido):
        nuevoNodo= Node(contenido)
        if self.head is None: #Si la lista está vacía
            self.head = nuevoNodo
        else:
            nuevoNodo.next = self.head #Enlaza
            self.head = nuevoNodo #Mueve head
        return self.head

    def insertarAlMedio(self, contenido, posicion):
        nuevoNodo= Node(contenido)

        if posicion == 0 or self.head is None: #Si la posicion es 0 o head es None lo inserta al inicio
            nuevoNodo.next = self.head
            self.head = nuevoNodo
            return self.head

        anterior = self.head #Crea un temporal de anterior
        contador = 0
        while contador < posicion - 1 and anterior.next is not None: #Recorre mientras contador sea menor a la posicion - 1 y anterior.next sea diferente a None
            anterior= anterior.next
            contador += 1 #Aumenta el contador en 1
        nuevoNodo.next= anterior.next #Actualiza el valor de nuevo nodo por anterior
        anterior.next= nuevoNodo #Actualiza el valor de anterior a nuevo noodo
        return self.head


        
    def display(self):
        actual=self.head
        while actual:
            print(actual.data, end="->")
            actual=actual.next
        print("None")

Lista1=ListaSimplementeEnlazada()
Lista1.insertarAlFinal(10)
Lista1.insertarAlFinal(20)
Lista1.insertarAlFinal(30)
Lista1.insertarAlFinal(40)
Lista1.insertarAlFinal(50)
Lista1.insertarAlFinal(60)
Lista1.insertarAlInicio(90)
Lista1.insertarAlMedio(10,4)
Lista1.display()

#Insertar al inicio
#Insertar al medio
"""

class Node:
    def __init__(self, contenido):
        self.data = contenido
        self.next = None

class ListaSimplementeEnlazada:
    def __init__(self):
        self.inicio = None
    def insertarAlFinal(self, contenido):
        nuevoNodo= Node(contenido)
        if self.inicio is None:
            self.inicio = nuevoNodo
        else:
            actual=self.inicio
            while actual.next is not None:
                actual = actual.next
            actual.next = nuevoNodo
        return self.inicio
    def Display(self):
        actual=self.inicio
        while actual:
            print(actual.data, end="->")
            actual=actual.next
        print("None")
    def eliminarEnPosicion(self, posicion):
        # Lista vacía
        if self.inicio is None:
            print("La lista está vacía.")
            return
        # Eliminar el primer nodo
        if posicion == 0:
            self.inicio = self.inicio.next
            return
        actual = self.inicio
        contador = 0
        # Buscar el nodo anterior a la posición
        while actual.next is not None and contador < posicion - 1:
            actual = actual.next
            contador += 1
        # Verificar si la posición existe
        if actual.next is None:
            print("Posición fuera de rango.")
            return
        # Saltar el nodo que se desea eliminar
        actual.next = actual.next.next

    def eliminarAlInicio(self):
        if self.inicio is None:
            print("Lista Vacia")
            return
        self.inicio= self.inicio.next

Lista1=ListaSimplementeEnlazada()
Lista1.insertarAlFinal(10)
Lista1.insertarAlFinal(20)
Lista1.insertarAlFinal(30)
Lista1.insertarAlFinal(40)
Lista1.eliminarAlInicio()
Lista1.eliminarEnPosicion(1)
Lista1.Display()
"""
