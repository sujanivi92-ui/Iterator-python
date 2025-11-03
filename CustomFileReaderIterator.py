# ==========================================
# Custom File Reader Iterator
# ==========================================

class FileReaderIterator:
    def __init__(self, filename, chunk_size=3):
        """
        Initialize the file reader iterator.
        :param filename: Name of the file to read
        :param chunk_size: Number of lines to read per iteration
        """
        self.file = open(filename, "r")  # Open the file in read mode
        self.chunk_size = chunk_size     # Number of lines per chunk

    def __iter__(self):
        """Return the iterator object."""
        return self

    def __next__(self):
        """
        Reads the next chunk of lines from the file.
        Closes the file automatically when reading is complete.
        """
        lines = [self.file.readline().strip() for _ in range(self.chunk_size)]
        
        # If no lines left (end of file), stop iteration
        if not any(lines):
            self.file.close()
            raise StopIteration
        
        return lines


# ------------------------------------------
# Example Usage
# ------------------------------------------

# Create a sample file for testing
with open("sample.txt", "w") as file:
    file.write(
        "Line 1\nLine 2\nLine 3\nLine 4\n"
        "Line 5\nLine 6\nLine 7\nLine 8\n"
    )

# Using the iterator
reader = FileReaderIterator("sample.txt", chunk_size=2)

print(next(reader))  # ['Line 1', 'Line 2']
print(next(reader))  # ['Line 3', 'Line 4']
print(next(reader))  # ['Line 5', 'Line 6']
print(next(reader))  # ['Line 7', 'Line 8']

# Once finished, StopIteration will automatically close the file
