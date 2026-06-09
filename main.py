#stack
#Last In First Out(LIFO)
#First In Last Out(FILO)
#push means add element to a stack
#pop is removing an element from a stack

class Stack():
    def __init__(self,n):
        self.n=n
        self.stack=[]
    #add an element to a list
    def push(self,k):
        if len(self.stack) < self.n:
            self.stack.append(k)
        else:
            print("Stack is full")
    #remove an element from a list
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            #-1 is the index value of the last element in a list
            self.stack.pop(-1)
    #state the name of the last element in the list
    def top(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            #to access index value of a list you say list name then index value
            print(self.stack[-1])
    #state the length,len(), of the list
    def size(self):
        print(len(self.stack))
    #show the list
    def display(self):
        print(self.stack)
    
#object for the stack class

s=Stack(5)
s.push(6)
s.push(8)
s.push(12)
s.push(1)
s.push(4)

#show
s.display()

#add
s.push(53)

#last value
s.top()

#length
s.size()

#remove
s.pop()

s.display()