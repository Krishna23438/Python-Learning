# Design & create an online store for products(name,price)
# Track total products being created.
# Create a static method to calculate discount on each product based on a % parameter 


class Product():
  count = 0
  def __init__(self,name,price):
    self.name = name
    self.price  = price
    Product.count += 1

  def get_info(self):
    print(f"The name of the product is {self.name} and it's price is {self.price}")

  @classmethod
  def get_count(cls):
    print(f"Total products in store = {cls.count}")

  @staticmethod
  def get_discounted_price(price,discount):
    print(f"The discounted price is: {price - (price*discount/100)}  ")

p1 = Product("Smartphone",10_000)
p2 = Product("Laptop",50_000)
p3 = Product("Pen",10)
    

p1.get_discounted_price(p1.price,15)