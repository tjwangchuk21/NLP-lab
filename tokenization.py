import nltk
from nltk.tokenize import word_tokenize, sent_tokenize

nltk.download("punkt")
nltk.download("punkt_tab")

text = """Natural Language Processing (NLP) is a field of AI that helps computers understand human language.
Python makes it easy to work with NLP thanks to libraries like NLTK and TextBlob."""

sentences = sent_tokenize(text)

print("Sentences:")
for s in sentences:
    print("-", s)

words = word_tokenize(text)

print("\nWords:")
print(words)