class Node :
    def __init__(self, data) :
        self.data = data
        self.next = None
class linkedList :
    def __init__(self) :
        self.head = None
    def insert (self, data):
        newNode = Node(data)
        if self.head is None :
            self.head = newNode
            return
        currentNode = self.head
        while True :
            if currentNode.next == None :
                currentNode.next = newNode
                break
            currentNode = currentNode.next
    def printList(self):
        currentNode = self.head
        while True:
            if currentNode.next is None:
                print(currentNode.data)
                return 
            print(currentNode.data, "->", end="")
            currentNode = currentNode.next
    def reverseLL (self):
        prev = None 
        current = self.head
        while current.next is not None:
            nextNode = current.next
            current.next = prev
            prev = current
            current = nextNode
        current.next = prev
        self.head = current
        return
    def middleLL(self) :
        s = self.head
        f = self.head
        c=0
        while f.next is not None:
            c+=1
            if c%2==0:
                s=s.next
            f=f.next
        return s.data

            


ll = linkedList()
n = int(input("Enter number of nodes: "))
for i in range(n):
    data = int(input("Enter node data: "))
    ll.insert(data)
    
ll.printList()
ll.reverseLL()
ll.printList()
print("Middle element is:", ll.middleLL())