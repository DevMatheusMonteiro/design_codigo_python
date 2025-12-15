class MyClass():
    def __init__(self, value: str):
        self.__private_value = value  # Private attribute

    def get_private_value(self) -> str:
        return self.__private_value  # Public method to access private attribute

    def __private_method(self) -> str:
        return f"Private method accessed, value is {self.__private_value}"  # Private method
    
    def public_method(self) -> str:
        return self.__private_method()  # Public method that uses private method
# Example usage
obj = MyClass("Hello, World!")
print(obj.get_private_value())  # Accessing private attribute via public method
print(obj.public_method())  # Accessing private method via public method
# print(obj.__private_value)  # Direct access to private attribute (not recommended)
print(obj.__private_method())  # Direct access to private method (not recommended)