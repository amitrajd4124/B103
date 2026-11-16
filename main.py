import random

#Even or Odd Function

def even_or_odd(number):
	return "Even" if number % 2 == 0 else "Odd"

#Largest of Two Numbers
def largest_of_two(first, second):
	return max(first, second)

#Sum of Numbers
def print_numbers(n):
	for number in range(1, n + 1):
		print(number)

def sum_numbers(n):
	return sum(range(1, n + 1))

#Multiplication Table
def multiplication_table(number):
	for multiplier in range(1, 11):
		print(f"{number} x {multiplier} = {number * multiplier}")

#Count Even Numbers
def count_even(numbers):
	return sum(1 for number in numbers if number % 2 == 0)

#Find Maximum
def find_max(numbers):
	iterator = iter(numbers)
	try:
		maximum = next(iterator)
	except StopIteration:
		raise ValueError("numbers must not be empty")
	for number in iterator:
		if number > maximum:
			maximum = number
	return maximum

#FizzBuzz 
def fizzbuzz():
	for number in range(1, 101):
		if number % 15 == 0:
			print("FizzBuzz")
		elif number % 3 == 0:
			print("Fizz")
		elif number % 5 == 0:
			print("Buzz")
		else:
			print(number)

#Palindrome Checker
def is_palindrome(text):
	normalized = "".join(character.lower() for character in text if character.isalnum())
	return normalized == normalized[::-1]

#Count Vowels
def count_vowels(text):
	return sum(1 for character in text.lower() if character in "aeiou")

#Second Largest Number
def second_largest(numbers):
	largest = second = None
	for number in numbers:
		if largest is None or number > largest:
			if number != largest:
				second = largest
			largest = number
		elif number != largest and (second is None or number > second):
			second = number
	if second is None:
		raise ValueError("at least two distinct numbers are required")
	return second

#Guessing Game
def guessing_game():
	answer = random.randint(1, 10)
	while True:
		try:
			guess = int(input("Guess a number from 1 to 10: "))
		except ValueError:
			print("Enter a valid integer.")
			continue
		if guess == answer:
			print("Correct!")
			return
		print("Too low." if guess < answer else "Too high.")

#      Write a function grade(marks) that:

def grade(marks):
	if marks >= 90:
		return "A"
	if marks >= 80:
		return "B"
	if marks >= 70:
		return "C"
	if marks >= 60:
		return "D"
	return "F"
