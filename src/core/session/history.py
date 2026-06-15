"""Session History
"""

class History(list):
    """Commands history.

    This class is a specialisation of the list() obj, designed
    to store command line strings only.

    It maintains a `size` property which gives the full size (in bytes)
    of all strings in array.

    To do it, the class operates overriding append(), pop() and clear()
    methods to keep the current size updated in real time.

    """
    MAX_SIZE = 10000
    size = 0

    def append(self, string):
        if not isinstance(string, str):
            raise ValueError("Only strings could be added to history")
        while len(self) >= self.MAX_SIZE:
            self.pop(0)
        self.size += len(string)
        super().append(string)

    def pop(self, index=-1):
        try:
            self.size -= len(self[index])
        except IndexError:
            pass
        super().pop(index)

    def clear(self):
        self.size = 0
        super().clear()

    def filter_by_prefix(self, prefix):
        """Return a list of commands that start with the given prefix.

        The original order is preserved. Case-sensitive. An empty prefix
        matches every entry (equivalent to ``list(self)``). The internal
        queue is not modified.

        :param prefix: The prefix string to filter by.
        :type prefix: str
        :returns: A new list of matching command strings.
        :rtype: list
        """
        if not isinstance(prefix, str):
            raise ValueError("prefix must be a string")
        if prefix == "":
            return list(self)
        return [cmd for cmd in self if cmd.startswith(prefix)]
