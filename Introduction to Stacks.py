class Stacks():
    def __init__(self, limit):
        self.stackList = []
        self.limitToHold = limit
        self.topOfStack = 0

    def push(self):
        if self.topOfStack >= self.limitToHold:
            print('No more values can be added')

        else: 
            userValue = int(input('Enter a number: '))
            self.stackList.append(userValue)
            print(f'The item {userValue} has been added')
            self.topOfStack += 1

    def pop(self):
        if len(self.stackList) == 0:
            print('No more items in the list')

        else:
            valuePopped = self.stackList.pop(-1)
            print(f'The item {valuePopped} has been removed')
            self.topOfStack -= 1

    def stackDetails(self):
        print(f'Stack: {self.stackList}')
        print(f'Limit: {self.limitToHold} values')
        print(f'Last Value: {self.stackList[self.topOfStack - 1]}')


myStack = Stacks(5)

myStack.push()
myStack.push()
myStack.push()
myStack.push()

myStack.stackDetails()
myStack.pop()
myStack.stackDetails()
    
