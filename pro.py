class Roman:
    def __init__(self, num):
        self.num = num
    
    def convert(self):
        number = self.num
        values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
        roman = ""
        i = 0
        while i < len(values):
            while number >= values[i]:
                roman += symbols[i]
                number -= values[i]
            i += 1
        return roman
n=int(input("Enter a number:"))
print(Roman(n).convert())