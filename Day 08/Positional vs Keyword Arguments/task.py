# Functions with input

def greet_with_name(name):
    print(f"Hello {name}")
    print(f"How do you do {name}?")


greet_with_name("Jack Bauer")

def greet_with(name, location):
    print(f"Hello, {name}!")
    print(f"How's the weather in {location}?")

greet_with(name="David", location="San Francisco")
greet_with(location="San Francisco", name="David")
