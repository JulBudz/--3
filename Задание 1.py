class Fraction:
    def __init__(self, num, den):
        self.__num = num
        self.__den = den
        self.reduce()

    def __str__(self):
        return f"{self.__num}/{self.__den}"

    def reduce(self):
        g = Fraction.gcd(abs(self.__num), abs(self.__den))
        self.__num //= g
        self.__den //= g

    @staticmethod
    def gcd(n, m):
        if m == 0:
            return n
        return Fraction.gcd(m, n % m)

    def __neg__(self):
        return Fraction(-self.__num, self.__den)

    def __invert__(self):
        return Fraction(self.__den, self.__num)

    def __pow__(self, power):
        return Fraction(self.__num ** power, self.__den ** power)

    def __float__(self):
        return self.__num / self.__den

    def __int__(self):
        return self.__num // self.__den


frac = Fraction(7, 2)

print(-frac)
print(~frac)
print(frac ** 2)
print(float(frac))
print(int(frac))
