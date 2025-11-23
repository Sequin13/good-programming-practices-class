class BaseFunctions:
    def is_palindrome(self, text: str) -> bool:
        text = text.lower().replace(" ", "")
        text_reversed = text[::-1]
        if text_reversed == text:
            return True
        return False

    def fibonacci(self, n: int) -> int:
        if n <= 1:
            return n
        else:
            return self.fibonacci(n - 1) + self.fibonacci(n - 2)

    def count_vowels(self, text: str) -> int:
        vowels = ['a', 'e', 'i', 'o', 'u', 'y']
        counter = 0
        for l in text:
            if l in vowels:
                counter += 1
        return counter

    def calculate_discount(self, price: float, discount: float) -> float:
        if discount > 1 or discount < 0 or price < 0:
            raise ValueError()
        final_price = price - (price * discount)
        return final_price

    def flatten_list(self, nested_list: list) -> list:
        result = []
        for item in nested_list:
            if isinstance(item, list):
                result.extend(self.flatten_list(item))
            else:
                result.append(item)
        return result

    def word_frequencies(self, text: str) -> dict:
        result_dict = {}
        used_letters = []
        text = text.lower().replace(" ", "")
        for letter in text:
            if letter in used_letters:
                result_dict[letter] = result_dict[letter].value + 1
            else:
                result_dict[letter] = 1
        return result_dict

bf = BaseFunctions()
print(bf.word_frequencies("132423"))
