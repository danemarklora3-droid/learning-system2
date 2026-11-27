"""OOP Quest - Flask backend. Run: pip install -r requirements.txt && python app.py"""
from flask import Flask, jsonify, render_template, abort

app = Flask(__name__, static_folder="public", static_url_path="")

# ---- tiny helpers to describe the "memory world" shown next to the code ----
def c(t, r=None): return dict(k="class", t=t, i="📐", r=r or [])          # blueprint card
def o(t, r=None, i="🧸"): return dict(k="obj", t=t, i=i, r=r or [])       # object card
def s(line, say, world, out=None): return dict(line=line, say=say, world=world, out=out)
def q(text, opts, a, why): return dict(q=text, o=opts, a=a, why=why)

# ---------------- Level 1: class & object ----------------
H = c("House")
h1, h2 = o("home1", [], "🏠"), o("home2", [], "🏠")
L1 = dict(
    id=1, title="Blueprints & Houses", icon="🏠", tagline="Class and object",
    story="An architect draws ONE blueprint, then builders can make as many houses as they like from it. "
          "The blueprint is a class. Each real house is an object.",
    code="class House:\n    pass\n\nhome1 = House()\nhome2 = House()",
    steps=[
        s(1, "`class House:` draws a BLUEPRINT. You can't live in a blueprint; it is only the plan every house will follow.", [H]),
        s(2, "`pass` means \"nothing inside yet\". Python needs something in the block, so we say pass. An empty plan is still a valid plan.", [H]),
        s(4, "`House()` builds a REAL house from the blueprint and we name it `home1`. This house is an object (also called an instance).", [H, h1]),
        s(5, "Same blueprint, second house. Objects are separate: painting home1 would not change home2.", [H, h1, h2]),
    ],
    quiz=[
        q("In the house example, what is the class?", ["The blueprint", "A finished house", "The builder"], 0, "The class is the plan. Houses built from it are objects."),
        q("How many objects can one class make?", ["Only one", "As many as you want", "Exactly two"], 1, "One blueprint, unlimited houses."),
    ])

# ---------------- Level 2: __init__, self, attributes ----------------
D = c("Dog", [["method", "__init__(name, age)"]])
rex0, rex1 = o("rex", [], "🐶"), o("rex", [["name", "Rex"]], "🐶")
rex2 = o("rex", [["name", "Rex"], ["age", 3]], "🐶")
luna = o("luna", [["name", "Luna"], ["age", 1]], "🐕")
L2 = dict(
    id=2, title="Adopt a Dog", icon="🐶", tagline="__init__, self and attributes",
    story="When a puppy is adopted, you fill in a form: name and age. __init__ is that form. "
          "Attributes are the facts written on the puppy's collar.",
    code='class Dog:\n    def __init__(self, name, age):\n        self.name = name\n        self.age = age\n\nrex = Dog("Rex", 3)\nluna = Dog("Luna", 1)\nprint(rex.name)',
    steps=[
        s(1, "We draw the Dog blueprint.", [c("Dog")]),
        s(2, "`def __init__` teaches the blueprint what to do the moment a dog is born. `self` means \"this new dog\". `name` and `age` are the form questions.", [D]),
        s(6, "`Dog(\"Rex\", 3)` creates a blank dog and Python runs __init__ automatically with name=\"Rex\", age=3. We call the dog `rex`.", [D, rex0]),
        s(3, "`self.name = name` writes the answer onto THIS dog, like writing Rex on his collar.", [D, rex1]),
        s(4, "`self.age = age` does the same for age. Rex is ready.", [D, rex2]),
        s(7, "Luna goes through the same three steps with her own answers. She and Rex are separate dogs.", [D, rex2, luna]),
        s(8, "`rex.name` means \"look inside rex and read name\". The dot is how you open an object.", [D, rex2, luna], "Rex"),
    ],
    quiz=[
        q("When does __init__ run?", ["When you call Dog(...)", "When the program ends", "Only if you call it yourself"], 0, "Python calls it automatically when an object is created."),
        q("What does `self` mean inside __init__?", ["The class", "The object being created", "The name"], 1, "self is the specific object we are filling in."),
    ])

# ---------------- Level 3: methods ----------------
C0 = c("Car", [["method", "__init__()"], ["method", "drive()"]])
car = lambda f: o("my_car", [["fuel", f]], "🚗")
L3 = dict(
    id=3, title="Drive a Car", icon="🚗", tagline="Methods",
    story="A car has facts (how much fuel) and actions (drive). Actions are methods: functions that belong to an object and can change its facts.",
    code='class Car:\n    def __init__(self):\n        self.fuel = 10\n\n    def drive(self):\n        self.fuel -= 4\n        print("Vroom! Fuel left:", self.fuel)\n\nmy_car = Car()\nmy_car.drive()\nmy_car.drive()',
    steps=[
        s(1, "Blueprint for a Car.", [c("Car")]),
        s(2, "__init__ sets up every new car.", [c("Car", [["method", "__init__()"]])]),
        s(5, "`def drive(self)` adds an ACTION. Because it is inside the class, every car can drive.", [C0]),
        s(9, "`Car()` builds the car. __init__ ran and line 3 gave it a full tank: fuel = 10.", [C0, car(10)]),
        s(10, "`my_car.drive()` presses the gas pedal. Python jumps into drive with self = my_car.", [C0, car(10)]),
        s(6, "`self.fuel -= 4` means fuel = fuel - 4. Driving burned some fuel.", [C0, car(6)]),
        s(7, "`print` shows the new fuel level.", [C0, car(6)], "Vroom! Fuel left: 6"),
        s(11, "Second drive. The car remembers its own fuel from last time.", [C0, car(6)]),
        s(6, "6 - 4 = 2.", [C0, car(2)]),
        s(7, "Printed again. The fuel is getting low.", [C0, car(2)], "Vroom! Fuel left: 2"),
    ],
    quiz=[
        q("What is a method?", ["A function that belongs to a class", "A variable", "A file"], 0, "Methods are functions defined inside a class."),
        q("After two drive() calls, what is fuel?", ["10", "6", "2"], 2, "10 - 4 - 4 = 2. The object keeps its state between calls."),
    ])

# ---------------- Level 4: encapsulation ----------------
A = c("Account", [["method", "__init__()"], ["method", "withdraw()"]])
acc = lambda b: o("acc", [["__balance 🔒", b]], "🏦")
L4 = dict(
    id=4, title="The Bank Vault", icon="🏦", tagline="Encapsulation",
    story="You can't walk into a bank and grab cash. You ask the teller, who checks the rules first. "
          "Encapsulation hides the data and lets only methods change it safely.",
    code='class Account:\n    def __init__(self, balance):\n        self.__balance = balance\n\n    def withdraw(self, amount):\n        if amount <= self.__balance:\n            self.__balance -= amount\n        else:\n            print("Not enough money!")\n\nacc = Account(100)\nacc.withdraw(30)\nacc.withdraw(500)',
    steps=[
        s(1, "The blueprint has two parts: __init__ to open the account and withdraw to take money out.", [A]),
        s(11, "`Account(100)` opens an account. In line 3 the two underscores in `__balance` make it PRIVATE, like money locked in a vault.", [A, acc(100)]),
        s(12, "`withdraw(30)` is the teller. All money changes go through this method.", [A, acc(100)]),
        s(6, "The rule check: is 30 <= 100? Yes, so the withdrawal is allowed.", [A, acc(100)]),
        s(7, "The vault updates: 100 - 30 = 70.", [A, acc(70)]),
        s(13, "Now someone asks for 500.", [A, acc(70)]),
        s(6, "Is 500 <= 70? No, so we skip to the else part.", [A, acc(70)]),
        s(9, "Denied. The balance stays 70. The rule protected the data.", [A, acc(70)], "Not enough money!"),
    ],
    quiz=[
        q("What does __balance (two underscores) signal?", ["It is private to the class", "It is a constant", "It is a method"], 0, "Double underscores mark an attribute as private."),
        q("Why use withdraw() instead of changing the balance directly?", ["It is shorter", "It can enforce rules", "It is faster"], 1, "Methods can validate before changing data."),
    ])

# ---------------- Level 5: inheritance ----------------
P = c("Animal", [["method", "__init__()"], ["method", "eat()"]])
Dg = c("Dog (is an Animal)", [["method", "bark()"], ["inherits", "__init__, eat"]])
rx = o("rex", [["name", "Rex"]], "🐶")
L5 = dict(
    id=5, title="The Family Tree", icon="🌳", tagline="Inheritance",
    story="Children inherit traits from their parents. A Dog is a kind of Animal, so it gets everything Animals can do and may add its own tricks.",
    code='class Animal:\n    def __init__(self, name):\n        self.name = name\n\n    def eat(self):\n        print(self.name, "is eating")\n\nclass Dog(Animal):\n    def bark(self):\n        print("Woof!")\n\nrex = Dog("Rex")\nrex.eat()\nrex.bark()',
    steps=[
        s(1, "Animal is the PARENT class. It knows how to start (__init__) and eat.", [P]),
        s(8, "`Dog(Animal)` means Dog inherits from Animal. The brackets name the parent.", [P, Dg]),
        s(9, "Dog adds its own skill, bark(), which plain animals don't have.", [P, Dg]),
        s(12, "`Dog(\"Rex\")` has no __init__ of its own, so Python uses the parent's. Rex gets his name.", [P, Dg, rx]),
        s(13, "`rex.eat()` isn't in Dog, so Python looks in the parent and finds it.", [P, Dg, rx], "Rex is eating"),
        s(14, "`bark()` is Dog's own method.", [P, Dg, rx], "Woof!"),
    ],
    quiz=[
        q("In class Dog(Animal), which is the parent?", ["Dog", "Animal", "Both"], 1, "The class in brackets is the parent."),
        q("Can rex use eat() even though Dog doesn't define it?", ["No", "Yes, inherited from Animal", "Only after copying it"], 1, "Python searches the parent class when a method is missing."),
    ])

# ---------------- Level 6: polymorphism ----------------
Dc = c("Dog", [["method", "speak()"]]); Cc = c("Cat", [["method", "speak()"]])
L6 = dict(
    id=6, title="One Button, Many Sounds", icon="🔊", tagline="Polymorphism",
    story="A TV remote has one Power button, but it works on any TV brand. Polymorphism means the same method name does the right thing for each kind of object.",
    code='class Dog:\n    def speak(self):\n        print("Woof!")\n\nclass Cat:\n    def speak(self):\n        print("Meow!")\n\nfor pet in [Dog(), Cat()]:\n    pet.speak()',
    steps=[
        s(1, "Dog knows how to speak().", [Dc]),
        s(5, "Cat also has speak() but does something different.", [Dc, Cc]),
        s(9, "The loop takes each pet in turn. First pet is a Dog.", [Dc, Cc, o("pet", [["is a", "Dog"]], "🐶")]),
        s(10, "`pet.speak()` doesn't care what the pet is; it just presses the speak button.", [Dc, Cc, o("pet", [["is a", "Dog"]], "🐶")]),
        s(3, "Dog's version runs.", [Dc, Cc, o("pet", [["is a", "Dog"]], "🐶")], "Woof!"),
        s(9, "Next pet is a Cat.", [Dc, Cc, o("pet", [["is a", "Cat"]], "🐱")]),
        s(10, "Same line, same method name, different object.", [Dc, Cc, o("pet", [["is a", "Cat"]], "🐱")]),
        s(7, "Cat's version runs. One call, many behaviours: that is polymorphism.", [Dc, Cc, o("pet", [["is a", "Cat"]], "🐱")], "Meow!"),
    ],
    quiz=[
        q("What is polymorphism?", ["Same method name, different behaviour per object", "Hiding data", "Copying a class"], 0, "One interface, many forms."),
        q("Why can the loop call speak() on both pets?", ["Both classes define speak()", "They share a parent", "Python guesses"], 0, "Each class provides its own speak()."),
    ])

LEVELS = [L1, L2, L3, L4, L5, L6]

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/levels")
def levels():
    return jsonify([{k: l[k] for k in ("id", "title", "icon", "tagline")} for l in LEVELS])

@app.get("/api/levels/<int:lid>")
def level(lid):
    for l in LEVELS:
        if l["id"] == lid:
            return jsonify(l)
    abort(404)

if __name__ == "__main__":
    app.run(debug=True)
