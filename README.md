# Python2026 - Python Learning Journey

A collection of Python scripts covering core concepts from basics to OOP.

## 📁 1. Python Basics

| File | Topic | Description |
|------|-------|-------------|
| p1datattype.py | Data Types | Explore int, float, str, bool using `type()` |
| p2tupleoperations.py | Tuple Operations | Indexing, slicing, `len()`, `count()` on tuples |
| p3set.py | Sets | Auto removes duplicates; union `\|`, intersection `&`, difference `-` |
| p4list.py | Lists | `append()`, `insert()`, `remove()`, `pop()` operations |
| p5dictionaryoperations.py | Dictionary Operations | Access, `get()`, `keys()`, `values()`, `items()` |
| p6mutbleandimutbael.py | Mutable vs Immutable | Lists are mutable; strings are immutable |
| p7equalityoperator.py | Equality Operator (`==`) | Compares values of two objects |
| p8is.py | Identity Operator (`is`) | Checks if two variables point to the same object |
| p9typecasting.py | Type Casting | Convert between int, float, str using built-in functions |
| p10keywords.py | Keywords | List all Python keywords using `keyword.kwlist` |
| p11identifiers.py | Identifiers | Rules for naming variables, functions, and classes |
| p12inputandprint.py | Input & Print | Read user input with `input()` and display with `print()` |
| p13break.py | Break Statement | Exit a loop early when a condition is met |
| p14continue.py | Continue Statement | Skip current iteration and continue the loop |
| p15pass.py | Pass Statement | Placeholder that does nothing; keeps code valid |
| p16forloop.py | For Loop | Iterate over a sequence like a list |
| p17while.py | While Loop | Repeat a block while a condition is true |
| p18switch.py | Switch (match-case) | Python 3.10+ `match` statement as switch alternative |
| p19ifelseelif.py | If / Else / Elif | Conditional branching based on values |
| p20rangefuction.py | Range Function | `range(start, stop, step)` to generate number sequences |
| p21variable.py | Variables | Local and global variable scope inside functions |
| p22nolocalvarible.py | Global vs Local Variables | `nonlocal` keyword to modify outer function variables |
| p23none.py | None Type | `None` represents absence of value; type is `NoneType` |
| p24varibleshadowing.py | Variable Shadowing | Local variable hides global variable with same name |
| p25listslicing.py | List Slicing | `list[::-1]` to reverse; `[start:stop:step]` syntax |
| p26removeduplicate.py | Remove Duplicates | Using `set()`, loop, or `dict.fromkeys()` |
| p27sortandsorted.py | sort() vs sorted() | `sort()` modifies in-place; `sorted()` returns new list |
| p28nesteddictionary.py | Nested Dictionary | Dictionary inside a dictionary for structured data |
| p29listcomprehension.py | List Comprehension | Concise way to create lists: `[expr for item in list]` |
| p30dictionary.py | Dictionary Comprehension | `{key: value for item in list}` to build dictionaries |
| p31packing.py | Packing | Pack values into tuple/list; `*args` and `**kwargs` |
| p32unpacking.py | Unpacking | Unpack list/tuple into variables; `*` for rest values |
| p33mergetwodictionaries.py | Merge Two Dictionaries | Using `update()`, `**` unpacking, or `\|` operator |
| p34fuction.py | Functions | `def`, parameters, return values, `*args`, `**kwargs`, lambda |
| p35parameters.py | Parameters | Positional, default, keyword, `*args`, `**kwargs` |
| p36lambdafuction.py | Lambda Function | Anonymous one-liner functions using `lambda` |
| p37recursion.py | Recursion | Function calling itself; base condition to stop |
| p38filter.py | Filter | `filter()` with lambda to filter list elements |
| p39map.py | Map | `map()` with lambda to transform list elements |

## 📁 2. Object-Oriented Programming (OOP)

| File | Topic | Description |
|------|-------|-------------|
| p1class.py | Class | Define a class and create an object |
| p2init.py | `__init__` | Constructor to initialize object attributes |
| p3Inheritance.py | Single Inheritance | Child class inherits from one parent class |
| p3singleinheritance.py | Single Inheritance | Another example of single inheritance |
| p4mutipleinheritance.py | Multiple Inheritance | Child inherits from multiple parent classes |
| p5multilevelinheritance.py | Multilevel Inheritance | Chain of inheritance across multiple levels |
| p6hierarchicalinheritance.py | Hierarchical Inheritance | Multiple children from one parent class |
| p7hybrid.py | Hybrid Inheritance | Combination of multiple inheritance types |
| p8overriding.py | Method Overriding | Child class redefines parent class method |
| p9notoverloading.py | Method Overloading | Simulated using `*args` or default parameters |
| p10polymorphism.py | Polymorphism | Same method name, different behavior per class |
| P11encapsulation.py | Encapsulation | Hide data using private attributes (`__var`) |
| p12abstraction.py | Abstraction | Abstract class with `ABC` and `@abstractmethod` |
| p13staticmethods.py | Static Methods | `@staticmethod` — no `self` or `cls` needed |
| p14super.py | super() | Call parent class method from child using `super()` |

## 📁 3. Exception Handling

| File | Topic | Description |
|------|-------|-------------|
| p1exception.py | Exception | Basic exception — division by zero without handling |
| p2exceptionhandling.py | Exception Handling | `try`, `except`, `finally` to handle `ZeroDivisionError` |
| p3elseusedinexception.py | Else in Exception | `else` block runs when no exception is raised |
| p4mutipleexcption.py | Multiple Exceptions | Handle `ValueError`, `TypeError`, and generic `Exception` |
| p5createcustomexception.py | Custom Exceptions | Define and raise custom exception classes |

## 📁 4. Python Advanced

| File | Topic | Description |
|------|-------|-------------|
| p1iterator.py | Iterator | Use `iter()` and `next()` to manually iterate a list |
| p2iterable.py | Iterable | Iterate over a list using a `for` loop |
| p3generator.py | Generator | `yield` keyword to create a generator function |
| p4realword.py | Real World Generator | Generator yielding customer records on demand |
| p5decorators.py | Decorators | Wrap a function with `@decorator` to add behavior |
| p6shallcopy.py | Shallow Copy | `copy.copy()` — nested objects still share reference |
| p7deepcopy.py | Deep Copy | `copy.deepcopy()` — fully independent nested copy |
| p8referencecounting.py | Reference Counting | `sys.getrefcount()` to track object references |
| p9cycliccgc.py | Cyclic GC | `gc.collect()` to clean up circular references |
| p10mutiprocessing.py | Multiprocessing | Run tasks in separate processes using `Process` |
| p11multithreading.py | Multithreading | Run tasks concurrently using `threading.Thread` |
| p12synchronousprogramming.py | Synchronous Programming | Tasks run one after another using `time.sleep()` |
| p13asynchronous.py | Asynchronous Programming | Concurrent tasks using `asyncio` and `await` |

## 📁 5. Python Code Challenges

| File | Topic | Description |
|------|-------|-------------|
| p1reversestring.py | Reverse String | Reverse a string using slicing `[::-1]` |
| p2reversestring.py | Reverse String (Loop) | Reverse a string using a `for` loop |
| p3reversestring.py | Reverse String (reversed) | Reverse using `reversed()` and `join()` |
| p4revesesentcewithonlyworld.py | Reverse Words | Reverse each word in a sentence individually |
| p5palindrome.py | Palindrome Check | Check if a string reads the same forwards and backwards |
| p6primenumber.py | Prime Number | Check if a number is prime using loop |
| p7factorial.py | Factorial | Calculate factorial using a `for` loop |
| p8generatethefibonacies.py | Fibonacci Series | Generate Fibonacci sequence up to n terms |
| p9largestnumber.py | Largest Number | Find the largest number in a list |
| p10secondlargestnumber.py | Second Largest | Find the second largest number in a list |
| p11removethedupiate.py | Remove Duplicates | Remove duplicates from a list using a loop |
| p12findduplicateelements..py | Find Duplicates (Set) | Find duplicate elements using `set` |
| p13findduplicatelist.py | Find Duplicates (List) | Find duplicates using `count()` and a list |
| p14countcharacterfrequency.py | Character Frequency | Count frequency of each character using a dictionary |
| p15conutcharter.py | Character Count (Counter) | Count character frequency using `collections.Counter` |
| p16twostringangarams.py | Anagram Check (sorted) | Check anagram by comparing sorted strings |
| p17twostringangrams.py | Anagram Check (Counter) | Check anagram using `Counter` comparison |
| p18angarsms.py | Anagram Check (loop) | Check anagram by counting characters manually |
| p19countvowelsaandconstants.py | Vowels & Consonants | Count vowels and consonants in a string |
| p20sumofdigitsofnumbers.py | Sum of Digits | Sum digits of a number using loop and string method |
| p21revesenumber.py | Reverse Number | Reverse digits of a number using modulo |
| p22missthenumberinarrya.py | Missing Number | Find missing number in a sequence using sum formula |
| p23bubblesort.py | Bubble Sort | Sort a list using bubble sort algorithm |
| p24commonelements.py | Common Elements | Find common elements between two lists |
| p25unique.py | Unique Elements | Find elements that appear only once in a list |
| p26armstrong.py | Armstrong Number | Check if a number is an Armstrong number |
| p27frequencyinelementsinalist.py | Element Frequency | Count frequency of elements in a list |
| p28firstnonreapetingelemst.py | First Non-Repeating | Find the first non-repeating character in a string |

## How to Run

```bash
python 1pythonbasic/<filename>.py
python 2oop/<filename>.py
python 3exceptionhandling/<filename>.py
python 4pythonadvanced/<filename>.py
python 5pythoncode/<filename>.py
```

## Requirements

- Python 3.x
