class login:
    
    def __init__(self, id,contra):
        self._id = id
        self.__contra = contra
    @property
    def id(self):
        return self._id

    @property
    def contra(self):
        return self.__contra 

    @contra.setter
    def contra(self, nueva_contra):
        seguridad = len(nueva_contra)
        if seguridad > 8:
           print ("contra VALIDA")
           self.__contra = nueva_contra
        else:
            print ("ContraseÃ±a invalida")



p = login(4, 2332)
p.contra = "OLALI"
print(p.contra)


