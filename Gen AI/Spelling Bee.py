from textblob import TextBlob

text = 'I love programming and machine learnig.'

blob = TextBlob(text)

corrected_text = blob.correct()

print('Original Text:', text)
print('Corrected Text:', corrected_text)