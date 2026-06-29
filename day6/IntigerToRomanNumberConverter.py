class intToRomanConvertor:
    def int_to_Roman(self, num: int) -> str:
        # Predefined relational mappings for the greedy approach
        mappings = [
            (1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'),
            (100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'),
            (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')
        ]
        
        roman_numeral = ""
        
        # Iteratively subtract the largest possible value
        for value, symbol in mappings:
            while num >= value:
                roman_numeral += symbol
                num -= value
                
        return roman_numeral

# Example Usage:
converter = intToRomanConvertor()
print(converter.int_to_Roman(900)) # Output: MMMMM
