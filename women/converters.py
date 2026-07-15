class EvenIntConverter:
    regex = '\d*[02468]'

    def to_python(self, value):
            return int(value)

    def to_url(self, value):
        return str(value)


class HexConverter:
    regex = '[0-9a-z]{4}'

    def to_python(self, value):
        value = int(value, 16)
        return value

    def to_url(self, value):
        return str(value)


class IntegerConverter:
    regex = '[0-9]+'

    def to_python(self, value):
        value = hex(int(value))
        return value

    def to_url(self, value):
        return str(value)

