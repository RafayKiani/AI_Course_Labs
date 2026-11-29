text = input("Paste some text:")

chars = len(text) #len used to count the number of characters in the text
words = len(text.split()) #len used to count the number of words in the text
tokens = round(chars / 4) #4 means about 4 characters per token in english #round used to round the result to the nearest integer


print(f"Characters: {chars}")
print(f"Words: {words}")
print(f"Estimated tokens: {tokens}")



pages = int(input("How many pages?"))
 #int used to convert the input to an integer
print(f"About {pages * 500} words")