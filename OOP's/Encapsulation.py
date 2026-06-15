class BankAccount:
  def __init__(self,name,balance):
    self.name = name 
    self.balance = balance #public 
    self._balance = balance #protected
    self.__balance = balance #private

  def get_balance(self): #getter 
      return self.__balance
    
  def set_balance(self,newBalance): #setter
      self.__balance = newBalance

acc1 = BankAccount("Jatin",100_000)

acc1.set_balance(200_000)
print(acc1.name,acc1.get_balance())
print(acc1.name,acc1._BankAccount__balance)#we can also call it like this 