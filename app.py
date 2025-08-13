class Calculator:
    def __init__(self, x, y):
      self.x = x
      self.y = y

    def addition(self):
      return self.x + self.y

if __name__ == '__main__':
  obj = Calculator(10, 2)
  print(obj.addition())
