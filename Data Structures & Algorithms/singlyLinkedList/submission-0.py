# Singly Linked List Node
class ListNode:
    def __init__(self, val, next_node=None):
        self.val = val
        self.next = next_node

class LinkedList:
    head = None
    
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    
    def get(self, index: int) -> int:
        if index < 0 or index > (self.size-1):
            return -1
        itr = 0
        itr_ptr = self.head
        while itr != index:
            itr_ptr = itr_ptr.next
            itr += 1
        return itr_ptr.val

    def insertHead(self, val: int) -> None:
        node = ListNode(val, self.head)
        if self.head is None:
            self.tail = node
        self.head = node
        self.size += 1

    def insertTail(self, val: int) -> None:
        node = ListNode(val, None)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def remove(self, index: int) -> bool:

        if index < 0 or index > (self.size-1):
            return False
        if index == 0:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            self.size -= 1
            return True
        
        itr = 0
        itr_ptr = self.head
        while itr < index - 1:
            itr_ptr = itr_ptr.next
            itr += 1
        
        itr_ptr.next = itr_ptr.next.next
        if index == self.size - 1:
            self.tail = itr_ptr
        self.size -= 1
        return True

    def getValues(self) -> List[int]:
        result = []
        ptr = self.head
        while ptr:
            result.append(ptr.val)
            ptr = ptr.next
        return result
