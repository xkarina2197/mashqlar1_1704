# 1-misol
class Kitob:
    def __init__(self, x, m, k):
        self.nomi = x
        self.muallif = m
        self.sahifa_soni = k

    def info(self):
        print(f"kitob nomi: {self.nomi}")
        print(f"kitob muallifi: {self.muallif}")
        print(f"kitob sahifa soni: {self.sahifa_soni}")

k1 = Kitob("O'tkan kunlar", "Abdulla Qodiriy", 300)
k1.info()

k2 = Kitob("Alkimyogar", "Paulo Coelho", 200)
k2.info()

# 2-misol
class Talaba:
    def __init__(self, x, m, k):
        self.ism = x
        self.yosh = m
        self.kurs = k

    def info(self):
        print(f"talaba ismi: {self.ism}")
        print(f"talba yoshi: {self.yosh}")
        print(f"talaba kursi: {self.kurs}")

t1 = Talaba("Ali", 20, 2)
t1.info()

# 3-misol
class Telefon:
    def __init__(self, x, m, k):
        self.model = x
        self.rang = m
        self.narx = k

    def info(self):
        print(f"Telefon modeli: {self.model}")
        print(f"Telefon rangi: {self.rang}")
        print(f"Telefon narxi: {self.narx}")

t1 = Telefon("Iphone 13", "qora", 1200)
t1.info()


# 4-misol
class Mashina:
    def __init__(self, x, m, k):
        self.marka = x
        self.rang = m
        self.yil = k

    def info(self):
        print(f"mashina markasi: {self.marka}")
        print(f"mashina rangi: {self.rang}")
        print(f"mashina yili: {self.yil}")

m1 = Mashina("Cobalt", "oq", 2022)
m1.info()


# 5-misol
class Xodim:
    def __init__(self, x, m, k):
        self.ism = x
        self.lavozim = m
        self.maosh = k

    def info(self):
        print(f"Xodim ismi: {self.ism}")
        print(f"Xodim lavozimi: {self.lavozim}")
        print(f"Xodim maoshi: {self.maosh}")

x1 = Xodim("Ali", "Dasturchi", 1000)
