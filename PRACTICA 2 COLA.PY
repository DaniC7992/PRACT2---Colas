class Order:
    def __init__(self, qtty, customer):
        self.qtty = qtty
        self.customer = customer

    def print(self):
        print(f"     Customer: {self.customer}")
        print(f"     Quantity: {self.qtty}")
        print("     ------------")

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None



class QueueInterface:
    def size(self):
        pass

    def isEmpty(self):
        pass

    def front(self):
        pass

    def enqueue(self, info):
        pass

    def dequeue(self):
        pass



class Queue(QueueInterface):
    def __init__(self):
        self.front_node = None
        self.rear_node = None
        self._size = 0

    def size(self):
        return self._size

    def isEmpty(self):
        return self._size == 0

    def front(self):
        if self.front_node is None:
            return None
        return self.front_node.data

    def enqueue(self, info):
        new_node = Node(info)
        if self.rear_node is None:
            self.front_node = self.rear_node = new_node
        else:
            self.rear_node.next = new_node
            self.rear_node = new_node
        self._size += 1

    def dequeue(self):
        if self.front_node is None:
            return None
        removed = self.front_node.data
        self.front_node = self.front_node.next
        if self.front_node is None:
            self.rear_node = None
        self._size -= 1
        return removed

    def printInfo(self):
        print("********** QUEUE DUMP **********")
        print(f" Size: {self._size}")
        node = self.front_node
        index = 1
        while node is not None:
            print(f" ** Element {index}")
            node.data.print()  
            node = node.next
            index += 1
        print("*******************************")



if __name__ == "__main__":
    q = Queue()
    q.enqueue(Order(20, "cust1"))
    q.enqueue(Order(30, "cust2"))
    q.enqueue(Order(40, "cust3"))
    q.enqueue(Order(50, "cust4"))
    q.printInfo()
