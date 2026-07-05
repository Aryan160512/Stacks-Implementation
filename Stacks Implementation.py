class Stack():
    def __init__(self):
        self.stackList = []
        self.topOfStack = 0

    def push(self, dataToBeAdded):
        self.stackList.append(dataToBeAdded)
        print(f'{dataToBeAdded} has been added')
        self.topOfStack += 1

    def pop(self, list1, list2):
        if list1[-1] == list2[-1]:
            valueRemoved = 


# userInput = input('Enter a message with brackets: ')

# openBrackets = []
# closeBrackets = []

# if '{'
