class Employee:
    def __init__(self):
      print('Employee created')


    def __del__(self):
        print('Destructor called:')

e1=Employee()
del e1
e2 = Employee()
