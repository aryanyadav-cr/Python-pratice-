# class Student:
#     class_year = 2026
#     num_students = 0

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#         Student.num_students += 1


# student1 = Student("Arun", 30)
# student2 = Student("Aman", 35)

# # print(f"Graduating class of {Student.class_year} has {Student.num_students} students")
# print(student1.name)
# print(student2.name)

# class Student:
#     class_year = 2026
#     num_students = 0

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         Student.num_students += 1

#     def get_name(self):
#         return self.name


# student1 = Student("Arun", 30)
# student2 = Student("Aman", 35)

# print(student1.get_name())
# print(student2.get_name())

########Inharitance

# class Animal:
#     def __init__(self,name):
#         self.name = name
#         self.is_alive = True
#     def eat(self):
#         print(f"{self.name} is eating")

#     def sleep(self):
#         print(f"{self.name} is asleep")
# class Dog(Animal):
#     pass
# class Cat(Animal):
#     pass
# class Mouse(Animal):
#     pass

# dog = Dog("It's a dog")
# cat = Cat("It's a cat")
# mouse = Mouse("It's a mouse")

# dog.eat()
# cat.eat()
# mouse.eat()


#Multiple and multilevel inheritance

#Multiple
# class Pray:
#     def __init__(self):
#         print("the animal is fleeing")
# class Predator:
#     def __init__(self):
#         print("the animal is hunting")
# class Rabbit(Pray):
#     pass
# class Hawk(Predator):
#     pass
# class Fish(Pray , Predator):
#     pass

# rabbit = Rabbit()
# hawk = Hawk()
# fish = Fish()

#multilevel inheritance
class Animal:
     def __init__(self,name):
         self.name = name
     def eat(self):
        print(f"{self.name} is eating")

     def sleep(self):
        print(f"{self.name} is asleep")
class Pray(Animal):
    def flee(self):
        print("the animal is fleeing")
class Predator(Animal):
    def hunt(self):
        print("the animal is hunting")
class Rabbit(Pray):
    pass
class Hawk(Predator):
    pass
class Fish(Pray , Predator):
    pass

rabbit = Rabbit("Kong Rabbit")
hawk = Hawk("FlyHawk")
fish = Fish("Blasttoys")

hawk.sleep()