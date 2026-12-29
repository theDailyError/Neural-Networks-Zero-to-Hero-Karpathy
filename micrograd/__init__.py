"""
`Value` Class
"""

class Value:
    def __init__(self, data, _children=(), _op='', label=''):
        self.data = data
        self._grad = 0.0
        self._prev = set(_children)
        self._op = _op
        self.label = label

    def __repr__(self):
        return f"Value(data={self.data})"

    def __add__(self, others):
        out = Value(self.data + others.data, (self, others), '+')
        return out
    
    def __mul__(self, others):
            out = Value(self.data * others.data, (self, others), '*')
            return out


def main():
    a = Value(2.0, label='a')
    b = Value(-3.0, label='b')
    c = Value(10.0, label='c')
    e = a * b; e.label =  'e'
    d = e + c; d.label = 'd'

    f = Value(-2.0, label='f')
    L = d * f; L.label = 'L'

    print(L)

if __name__ == "__main__":
    main()
    