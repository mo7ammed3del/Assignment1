#1. Transform and Clean Data 

products = [" LAPTOP ", "phone ", " Tablet", "CAMERA "] 

cleaned = list(map(lambda p: p.strip().title(), products)) 

print(cleaned) 

#2. Convert Temperatures (Celsius → Fahrenheit) 

celsius = [0, 10, 20, 30, 40] 

fahrenheit = list(map(lambda c: (9/5) * c + 32, celsius)) 

print(fahrenheit) 

#3. Apply Multiple Transformations 

nums = [1, 2, 3, 4, 5] 

result = list(map(lambda x: x**2 + 10, nums)) 

print(result) 

#4. Extract First and Last Characters 

words = ["python", "lambda", "programming", "map", "function"] 

char_tuples = list(map(lambda w: (w[0], w[-1]), words)) 

print(char_tuples) 

#5. Nested Map Transformation 

marks = [[45, 80, 70], [90, 60, 100], [88, 76, 92]] 

result = list(map(lambda row: list(map(lambda x: round(x * 1.05), row)), marks)) 

print(result) 

#6. Normalize List of Numbers (0 to 1) 

numbers = [10, 20, 30, 40, 50] 

min_val = min(numbers) 

max_val = max(numbers) 

normalized = list(map(lambda x: (x - min_val) / (max_val - min_val), numbers)) 

print(normalized) 

#7. Extract Word Lengths from Sentences 

sentences = ["Hello world", "Python is fun", "Map and lambda"] 

word_lengths = list(map(lambda s: list(map(len, s.split())), sentences)) 

print(word_lengths)