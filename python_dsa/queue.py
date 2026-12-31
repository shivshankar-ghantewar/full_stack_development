# list implementation of queue with class

class queue:
    def __init__(self):
        self.queue=[]

    def add(self,x):
        return self.queue.append(x)

    def remove(self):
        return self.queue.pop(0)

    def size(self):
        return len(self.queue)

    def front(self):
        return self.queue[0]

    def isempty(self):
        if len(self.queue)==0:
            return bool(-1)
        else:
            return bool(0)

    def printstack(self):
        return self.queue

queue1=queue()
queue1.add(20)         
queue1.add(30)         
queue1.add(40)         
queue1.add(50)
print(queue1.printstack())
queue1.remove()
print(queue1.printstack())
print(queue1.isempty())
queue1.remove()
print(queue1.front())


