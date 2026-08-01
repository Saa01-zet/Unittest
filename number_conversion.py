class NumberConverter:
    def __init__(self, value=0):
        self._value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if not isinstance(new_value, (int, float)):
            raise TypeError("Значение должно быть числом")
        self._value = new_value

    def to_binary(self):
        if isinstance(self._value, float):
            return self._float_to_binary(self._value)

        if self._value < 0:
            return "-" + bin(abs(self._value))[2:]
        return bin(self._value)[2:]

    def to_octal(self):
        if isinstance(self._value, float):
            return self._float_to_octal(self._value)

        if self._value < 0:
            return "-" + oct(abs(self._value))[2:]
        return oct(self._value)[2:]

    def to_hexadecimal(self):
        if isinstance(self._value, float):
            return self._float_to_hexadecimal(self._value)

        if self._value < 0:
            return "-" + hex(abs(self._value))[2:].upper()
        return hex(self._value)[2:].upper()

    def _float_to_binary(self, num):
        sign = "-" if num < 0 else ""
        num = abs(num)

        integer_part = int(num)
        fractional_part = num - integer_part

        binary_integer = bin(integer_part)[2:] if integer_part != 0 else '0'

        binary_fractional = ''
        count = 0
        while fractional_part > 0 and count < 10:
            fractional_part *= 2
            bit = int(fractional_part)
            binary_fractional += str(bit)
            fractional_part -= bit
            count += 1

        result = binary_integer
        if binary_fractional:
            result += f".{binary_fractional}"

        return sign + result

    def _float_to_octal(self, num):
        sign = "-" if num < 0 else ""
        num = abs(num)

        integer_part = int(num)
        fractional_part = num - integer_part

        octal_integer = oct(integer_part)[2:] if integer_part != 0 else '0'

        octal_fractional = ''
        count = 0
        while fractional_part > 0 and count < 10:
            fractional_part *= 8
            digit = int(fractional_part)
            octal_fractional += str(digit)
            fractional_part -= digit
            count += 1

        result = octal_integer
        if octal_fractional:
            result += f".{octal_fractional}"

        return sign + result

    def _float_to_hexadecimal(self, num):
        sign = "-" if num < 0 else ""
        num = abs(num)

        integer_part = int(num)
        fractional_part = num - integer_part

        hex_integer = hex(integer_part)[2:].upper() if integer_part != 0 else '0'

        hex_fractional = ''
        count = 0
        hex_digits = '0123456789ABCDEF'
        while fractional_part > 0 and count < 10:
            fractional_part *= 16
            digit = int(fractional_part)
            hex_fractional += hex_digits[digit]
            fractional_part -= digit
            count += 1

        result = hex_integer
        if hex_fractional:
            result += f".{hex_fractional}"

        return sign + result

    def __str__(self):
        return f"NumberConverter(value={self._value})"