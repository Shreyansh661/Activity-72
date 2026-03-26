class India():

    def Capital(self):
        print("India- Capital = Delhi")

    def Language(self):
        print("India- Language = Hindi")

    def TypeOfCountry(self):
        print("India- Type of County= Developing")

class US():

    def Capital(self):
        print("US- Capital = Washington DC")
    
    def Language(self):
        print("US- Language = English")

    def TypeOfCountry(self):
        print("US- Type of County= Developed")
us = US()
india = India()

for i in (us,india):
    i.Capital()
    i.Language()
    i.TypeOfCountry()
    print()