class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


head = Node('Buksan Mo by Willie Revillame')


def traverseLinkedList():
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")


def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)

    newNode.next = head
    head = newNode



insertNodeAtTheBeginning('Ale by The Bloomfields')
insertNodeAtTheBeginning('Palayo sa Mundo by Arthur Nery and Jolianne ')
insertNodeAtTheBeginning('Tahanan by Adie')



def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)

    if head is None:
        head = newNode
    else:
        current = head
        while current.next:
            current = current.next
        current.next = newNode



insertNodeAtTheEnd('Paraluman by Adie')
insertNodeAtTheEnd('Lagi Nalang by JRLDM and Gloc 9')



def insertNodeAfterGivenNode(data, node):
    global head
    newNode = Node(data)

    current = head

    
    while current and current.data != node:
        current = current.next

    if current is None:
        print(f'The node "{node}" does not exist')
        return

    newNode.next = current.next
    current.next = newNode



insertNodeAfterGivenNode('Ptiwakal by JRLDM', 'Paraluman by Adie')
insertNodeAfterGivenNode('Through the Years by Kenny Rogers', 'Tahanan by Adie')


traverseLinkedList()
