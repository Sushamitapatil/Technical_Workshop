class Patient:
    _instance = None
    #class members
    _name = ""
    _address = ""
    _age = 0
    _contact = 0
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Patient, cls).__new__(cls)
        return cls._instance

    def register(self, name, addr, age, cont):
        self._name = name
        self._address = addr
        self._age = age
        self._contact = cont
    def __str__(self):
        return "Name: " + self._name + "\nAddress: " + self._address + "\nAge: " + str(self._age) + "\nContact: " + str(self._contact)

p1 = Patient()
p1.register("Ton", "123 Main St", 30, "555-1234")
p2 = Patient()
p1.register("Jane", "456 Elm St", 25, "555-5678")
p1._age=34 # Recent changes shows the output
print(p1)
print(p2)


