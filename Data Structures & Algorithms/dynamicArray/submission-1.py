class DynamicArray:
    
    def __init__(self, capacity: int):
        self._array = [0] * capacity
        self._size = 0
        self._capacity = capacity


    def get(self, i: int) -> int:
        return self._array[i]


    def set(self, i: int, n: int) -> None:
        self._array[i] = n


    def pushback(self, n: int) -> None:
        if self._size == self._capacity:
            self.resize()
        
        self._array[self._size] = n
        self._size += 1


    def popback(self) -> int:
        self._size -= 1
        return self._array[self._size]
 

    def resize(self) -> None:
        new_capacity = self._capacity * 2
        new_array = [0] * new_capacity

        for i in range(self._size):
            new_array[i] = self._array[i]

        self._array = new_array
        self._capacity = new_capacity


    def getSize(self) -> int:
        return self._size
        
    
    def getCapacity(self) -> int:
        return self._capacity
