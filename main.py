class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, key_string):
        if not isinstance(key_string, str):
            raise TypeError('Key must be a string')

        unicode_sum = 0
        for char in key_string:
            unicode_sum += ord(char)

        return unicode_sum

    def add(self, key, value):
        unicode_key = ''
        try:
            unicode_key = self.hash(key)
        except TypeError as e:
            pass

        if unicode_key not in self.collection.keys():
            self.collection[unicode_key] = {}

        self.collection[unicode_key][key] = value

    def remove(self, key):
        unicode_key = ''
        try:
            unicode_key = self.hash(key)
        except TypeError as e:
            pass

        if unicode_key in self.collection.keys():
            if key in self.collection[unicode_key].keys():
                del self.collection[unicode_key][key]
        else:
            pass

    def lookup(self, key):
        unicode_key = ''
        try:
            unicode_key = self.hash(key)
        except TypeError as e:
            pass

        if unicode_key in self.collection.keys():
            if key in self.collection[unicode_key].keys():
                return self.collection[unicode_key][key]
        return None

if __name__ == '__main__':
    pass