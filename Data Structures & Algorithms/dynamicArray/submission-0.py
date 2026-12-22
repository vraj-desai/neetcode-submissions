class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.arr = [None]*capacity


    def get(self, i: int) -> int:
        if i < 0 or i >= self.size:
            raise IndexError("Out of bounds")
        return self.arr[i]


    def set(self, i: int, n: int) -> None:
        if i < 0 or i >= self.size:
            raise IndexError("Out of bounds")
        self.arr[i] = n

    def pushback(self, n: int) -> None:
        if self.size == self.capacity:
            self.resize()
        self.arr[self.size] = n
        self.size += 1

    def popback(self) -> int:
        curr = self.arr[self.size-1]
        self.arr[self.size-1] = None
        self.size -= 1
        return curr

    def resize(self) -> None:
        new_arr = [None] * self.capacity*2
        self.capacity *= 2
        for i in range(self.size):
            new_arr[i] = self.arr[i]
        self.arr = new_arr

    def getSize(self) -> int:
        return self.size
    
    def getCapacity(self) -> int:
        return self.capacity
