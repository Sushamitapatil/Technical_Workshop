class Team:
    def __init__(self):
        self.__rankings = ["india","USA"]
    def trans(self,position=0):
        if position!=0: return self.__rankings[position]               
        else: return self.__rankings
class Bowlers:
    def __init__(self):
        self.__bowlers = ["Jadeja","ABD Villars"]
    def trans(self,position=0):        
        if position!=0: return self.__bowlers[position]
        else: return self.__bowlers

class ICC:
    @staticmethod
    def see(which):
        if which == "Team": return Team()
        else: return Bowlers()

#main Execution
stat = ICC.see("Team")
print(stat.trans())
stat = ICC.see("Bowlers")
print(stat.trans(1))