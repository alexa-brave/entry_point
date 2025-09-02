# мы также можем импортировать под другим именем через as
import entry_point.module as my_lib
from entry_point.module import greet

__all__ = (
    "my_lib",
    "greet",
)


from entry_point import my_lib, greet

my_lib.greet()
# => Welcome to my application!

greet()
# => Welcome to my application!