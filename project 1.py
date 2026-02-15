class roommates:
    def __init__(self, firstname, lastname, level, department, tribe, age, allowance):
        self.firstname = firstname
        self.lastname = lastname
        self.level = level
        self.department = department
        self.tribe = tribe
        self.age = age
        self.allowance = allowance
        self.email = firstname + "." + lastname + "@gmail.com"

    def fullname(self):
        return '{} {}'.format(self.firstname, self.lastname)

    def creditted(self):
        self.allowance = (self.allowance * pay)


kingsley = roommates("Kingsley", "Ubaegede", "100level", "Data science", "Delta igbo",17, 1000000000000)
kingsley.fullname()


David_M = roommates("David", "Omaye", "100level", "MBBS", "Igala",18, 5000000000)
David_M.fullname()


David_H = roommates("David", "hezekiah", "100level", "mass communication", "Ebira",18, 1000000)
David_H.fullname()


Joshua_A = roommates("Joshua", "Asa Benjamin", "100level", "Computer science", "hausa",15, 1000000000)
Joshua_A.fullname()


Joseph = roommates("Joseph", "Unknown", "100level", "Cyber security", "Unknown",17, 1000000000)
Joseph.fullname()


Moses = roommates("Moses", "Abraham", "100level", "Radiography", "Unknown", 20, 1000000000)
Moses.fullname()


Kolade = roommates("William", "Kolade", "100level", "Cyber security", "Yoruba", 17,  1000000000)
Kolade.fullname()


Tega = roommates("Tega", "Unknown", "100level", "Cyber security", "Unknown", 17, 1000000000)
Tega.fullname()


print("From all the documented room mates from chief seth new hostel room 15 first floor "
      "choose what u will like to ask about any of them")

print(kingsley.firstname)

name = (input("First of all input the first name of the roommate you will like to know about here: "))

print("so you will like to know about " + name)
choice = input("So choose the information you will like to know about " + name + " (a)Firstname, (b)Lastname, (c)Level, (d)Department, (e)Tribe, (f)Age, (g)Allowance per week").lower()

if choice == "a":
    print(name + "firstname as you are to know is "+ name.firstname)