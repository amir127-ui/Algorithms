class NDArray:

    def __init__(self, shape):

        if not isinstance(shape, (list, tuple)):
            raise TypeError("Shape must be a list or tuple")

        if len(shape) == 0:
            raise ValueError("Shape cannot be empty")

        for size in shape:
            if isinstance(size, bool) or not isinstance(size, int):
                raise TypeError("Dimensions must be integers")

            if size <= 0:
                raise ValueError("Dimensions must be positive")

        self.shape = tuple(shape)
        self.ndim = len(shape)

        total = 1

        for size in shape:
            total *= size

        self.data = [None] * total

    def get_offset(self, indices):

        if not isinstance(indices, (list, tuple)):
            raise TypeError("Indices must be a list or tuple")

        if len(indices) != self.ndim:
            raise ValueError("Invalid number of indices")

        offset = 0

        for i in range(self.ndim):

            index = indices[i]

            if isinstance(index, bool) or not isinstance(index, int):
                raise TypeError("Index must be an integer")

            if index < 0 or index >= self.shape[i]:
                raise IndexError("Index out of range")

            offset = offset * self.shape[i] + index

        return offset

    def assign(self, indices, value):

        offset = self.get_offset(indices)
        self.data[offset] = value

    def read(self, indices):

        offset = self.get_offset(indices)
        return self.data[offset]
    
arr = NDArray((2, 3, 4))
arr.assign((1, 2, 3), 29)
print(arr.read((1, 2, 3)))