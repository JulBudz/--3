class StringFormatter:
    def __init__(self, separators=' '):
        self.separators = separators

    def split_words(self, text):
        for sep in self.separators:
            text = text.replace(sep, ' ')

        return text.split()

    def remove_short_words(self, text, n):
        words = self.split_words(text)
        result = [word for word in words if len(word) >= n]
        return ' '.join(result)

    def replace_digits(self, text):
        result = ''

        for ch in text:
            if ch.isdigit():
                result += '*'
            else:
                result += ch

        return result

    def add_spaces(self, text):
        return ' '.join(text)

    def sort_by_length(self, text):
        words = self.split_words(text)
        words.sort(key=len)
        return ' '.join(words)

    def sort_lexicographically(self, text):
        words = self.split_words(text)
        words.sort()
        return ' '.join(words)


formatter = StringFormatter()

text = 'Hello 123 Python world abc'

print(formatter.remove_short_words(text, 5))
print(formatter.replace_digits(text))
print(formatter.add_spaces(text))
print(formatter.sort_by_length(text))
print(formatter.sort_lexicographically(text))