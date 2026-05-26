class Box:
    def __init__(self,val):
        self.data = val
        self.prev = self.next = None

class DList:
    def __init__(self):
        self.head = self.tail = None

    # CRUD Operation
    # Insertion At Beginning
    def addFront(self,val):
        box = Box(val)
        if not self.head: 
            self.head = self.tail = box
        else:
            box.next = self.head
            self.head.prev = box 
            self.head = box
        print(val,"Inserted at Beginning")

    #Insert at end
    def addRear(self,val):
        box = Box(val)
        if not self.tail: self.head = self.tail = box
        else:
            self.tail.next = box 
            box.prev = self.tail
            self.tail = box
        print(val,"Inserted at End")

    #Insertion at middle
    def addMid(self,val,pos):
        if pos == 0: self.addFront(val)
        else: 
            explorer = self.head
            for _ in range(pos-1):
                if not explorer: 
                    raise IndexError("Invalid Position")
                explorer = explorer.next
            if explorer ==  self.tail: self.addRear(val)                
            else: 
                box = Box(val)
                box.next = explorer.next
                box.prev = explorer
                explorer.next.prev = box
                explorer.next = box
                print(val," Inserted at " ,pos)

    # Read / Traversal
    #head to Tail
    def readHead(self):
        explorer = self.head
        while explorer:
            print(explorer.data)
            explorer = explorer.next
        else: print("No objects are available")

    #Tail to head
    def readTail(self):
        exp = self.tail
        while exp:
            print(exp.data)        
            exp = exp.prev
        print("Reached None")

    #Update the position
    def update(self,**kwargs):
        pos = kwargs.get("pos")
        val = kwargs.get("val")

        if pos == 0: self.head.data = val
        else:
            explorer = self.head
            for _ in range(pos-1):
                if not explorer:
                    raise IndexError("Invalid position")
                explorer = explorer.next
            if explorer == self.tail: self.tail.data
            explorer.data = val
            print(val,"Replaced @ ",pos)

    #Deletion at beginning
    def __neg__(self):
        if not self.head: print("Can't Delete")
        elif self.head==self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        print("Deletion Done @ Beginning")

    #Deletion at end
    def __invert__(self):
        if not self.tail: print("Can't Delete")
        elif self.head==self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
        print("Deletion Done @ End")

    #Deletion by Position
    def __or__(self,pos):
        if not self.head: print("Can't Delete"); return
        if pos == 0: -self
        else:
            exp = self.head
            for _ in range(pos):
                if not exp: raise IndexError("Invalid Position")
                exp=exp.next
            if exp == self.tail: ~self
            else:
                exp.prev.next = exp.next
                exp.next.prev = exp.prev
                print("Deletion done @ ", pos)

#Main
dub = DList()
# dub.readHead() #else block will execute
# dub.addFront("Sonal") # inserted at begining
# # dub.addFront(22)
# # dub.addFront(True)
# # dub.addFront(5.4)
# # dub.addRear("Sonal") # inserted at end
# dub.addRear(22)
# dub.addMid(True, 1) # inserted at middle
# dub.addRear(5.4)
# # dub.update(val="Sarika",pos=1)
# dub.readHead() # prints the current added in list and then else block print
# # dub.readTail()
# -dub #Deletion at begining
dub.addRear("Sonal") 
dub.addRear(22)
dub.addRear(5.4)
dub.readHead()
# ~dub #Deletion at end
dub|1 #Deletion by pos
dub.readHead()