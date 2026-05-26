from data import record, retrieve
from abc import *
from datetime import datetime

# Abstract with factory pattern
class gTax:
    @staticmethod
    def getTaxSystem():
        return api()
    @abstractmethod
    def createTaxpayer(self,**kwargs): pass
    @abstractmethod
    def updateTaxpayer(self,id,**kwargs):pass
    @abstractmethod
    def readTaxpayer(self,id):pass
    @abstractmethod
    def deleteTaxpayer(self,id):pass
    @abstractmethod
    def calculateTax(self, income, deductions):pass
    @abstractmethod
    def filter(self,criteria,value,operate):pass

class api(gTax):

    def __init__(self, name="", age=0):
        self.__name = name
        self.__age = age

    def initialize(self, name="", age=0):
        self.__name = name
        self.__age = age
    
    # TAX CALCULATION
    def calculateTax(self, income, deductions):
        if income < 0 or deductions < 0:
            return "Invalid income/deductions"

        taxable_income = max(0, income - deductions)

        if taxable_income <= 250000:
            tax = 0
        elif taxable_income <= 500000:
            tax = (taxable_income - 250000) * 0.05
        elif taxable_income <= 1000000:
            tax = 12500 + (taxable_income - 500000) * 0.20
        else:
            tax = 112500 + (taxable_income - 1000000) * 0.30

        return round(tax, 2)

    # CREATE   
    def createTaxpayer(self, **kwargs):
        collected = retrieve()

        tId = str(kwargs.get("id"))

        if tId in collected:
            return "Taxpayer ID already exists"

        income = kwargs.get("income", 0)
        deductions = kwargs.get("deductions", 0)

        tax = self.calculateTax(income, deductions)

        collected[tId] = {
            "name": self.__name,
            "age": self.__age,
            "income": income,
            "deductions": deductions,
            "tax": tax,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        }

        record(collected)
        return f"Taxpayer {tId} added"
  
    # READ
    def readTaxpayer(self, id):
        collected = retrieve()
        return collected.get(str(id), "Taxpayer not found")

    # UPDATE
    def updateTaxpayer(self, id, **kwargs):
        collected = retrieve()
        tId = str(id)

        if tId not in collected:
            return "Taxpayer ID not found"

        # Existing values
        old = collected[tId]

        income = kwargs.get("income", old["income"])
        deductions = kwargs.get("deductions", old["deductions"])

        tax = self.calculateTax(income, deductions)

        collected[tId].update({
            "name": self.__name if self.__name else old["name"],
            "age": self.__age if self.__age else old["age"],
            "income": income,
            "deductions": deductions,
            "tax": tax,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        })

        record(collected)
        return "Taxpayer updated successfully"

    # DELETE
    def deleteTaxpayer(self, id):
        collected = retrieve()
        tId = str(id)

        if tId in collected:
            del collected[tId]
            record(collected)
            return "Taxpayer deleted successfully"

        return "Taxpayer ID not found"

    # FILTER (UPDATED)
    @staticmethod
    def filter(criteria, value, operate):
        collected = retrieve()
        result = []

        for each in collected.values():
            if criteria not in each:
                continue

            try:
                field_value = each[criteria]

                if operate == "eq" and field_value == value:
                    result.append(each)
                elif operate == "ne" and field_value != value:
                    result.append(each)
                elif operate == "gt" and field_value > value:
                    result.append(each)
                elif operate == "lt" and field_value < value:
                    result.append(each)
                elif operate == "ge" and field_value >= value:
                    result.append(each)
                elif operate == "le" and field_value <= value:
                    result.append(each)

            except:
                continue  # skip invalid comparisons

        return result