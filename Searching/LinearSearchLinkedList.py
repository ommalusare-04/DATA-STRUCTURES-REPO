# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert node at the end
    def insert(self, data):
        newnode = Node(data)

        if self.head is None:
            self.head = newnode
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = newnode
    def display(self):
        temp=self.head
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()
        
    # Linear Search
    def linear_search(self, key):

        temp = self.head
        pos = 1

        while temp is not None:

            if temp.data == key:
                print("Element found at position:", pos)
                return

            temp = temp.next
            pos += 1

        print("Element not found")


# Main program
l = LinkedList()

l.insert(10)
l.insert(20)
l.insert(30)
l.insert(40)
l.insert(50)
l.display()
key = int(input("Enter element to search: "))

l.linear_search(key)