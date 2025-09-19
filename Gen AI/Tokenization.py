import nltk
from nltk.tokenize import word_tokenize

sample_text = 'I love programming'
tokens = word_tokenize(sample_text.lower())

print('Tokens:', tokens)