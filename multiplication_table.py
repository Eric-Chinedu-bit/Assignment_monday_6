"""
1. First, I created a range of numbers(x) and a range of multipliers(y).
2. Then I gave a prompt for the program to multiply each number(x) by all the multipliers(y) and write out the product.
3. Using the f string, I was able to tell the program to write out the multiplication table. 
"""



for x in range(2, 13):
    
    print(f'\nMultiplication Table of {x}:\n')
    
    for y in range(1, 13):
      print(f'{x} x {y} ={x * y}')
    