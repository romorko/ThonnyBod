from math import sqrt
from random import randint
import turtle


class Bod:

    def __init__(self, x_daj: int = 0, y_daj: int = 0):
        self.x: int = x_daj
        self.y: int = y_daj

    def __str__(self) -> str:
        obsah = f"[{self.x:2};{self.y:2}]"
        return f"{obsah:10}"

    def vrat_vzdialenost(self, other: "Bod |None" = None) -> float:
        if other is None:
            other = Bod(0, 0)

        if not type(other) is Bod:
            raise TypeError("Nespravny typ dat!")
        return sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)

    def __add__(self, other):
        if type(other) is Bod:
            return Bod(self.x + other.x, self.y + other.y)
        if type(other) is int:
            return Bod(self.x + other, self.y + other)
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if type(other) is Bod:
            return Bod(self.x - other.x, self.y - other.y)
        if type(other) is int:
            return Bod(self.x - other, self.y - other)
        return NotImplemented

    def __mul__(self, other: int) -> "Bod":
        if isinstance(other, int):
            return Bod(self.x * other, self.y * other)
        else:
            return NotImplemented

    def __rmul__(self, other: int) -> "Bod":
        if isinstance(other, int):
            return Bod(self.x * other, self.y * other)
        else:
            return NotImplemented

    @property
    def x(self):
        return self._x

    @x.setter
    def x(self, other):
        if not type(other) is int:
            raise TypeError("Nespravny typ dat pre suradnicu x! Vyzadovany je int.")
        else:
            self._x = other

    @property
    def y(self):
        return self._y

    @y.setter
    def y(self, other):
        if not type(other) is int:
            raise TypeError("Nespravny typ dat pre suradnicu y! Vyzadovany je int")
        else:
            self._y = other


def nacitaj_bod(nazov: str):
    x_temp = int(input(f"Zadaj suradnicu x bodu {nazov}:"))
    y_temp = int(input(f"Zadaj suradnicu y bodu {nazov}:"))
    return Bod(x_temp, y_temp)


def generuj_bod(od: int = 0, do: int = 20) -> "Bod":
    x_temp = randint(od, do)
    y_temp = randint(od, do)
    return Bod(x_temp, y_temp)


def porovnaj(a: "Bod") -> int:
    return a.vrat_vzdialenost()


def kresli_osi(pero_os, pocet_dielkov: int, rozlisenie_x: int, rozlisenie_y: int):
    pero_os.teleport(-rozlisenie_x // 2, 0)
    pero_os.forward(rozlisenie_x)
    pero_os.teleport(0, -rozlisenie_y // 2)
    pero_os.lt(90)
    pero_os.forward(rozlisenie_y)
    for k in (1, -1):
        cislo_os = 0
        sirka_dielika = rozlisenie_x // (2 * pocet_dielkov) * k
        for i in range(sirka_dielika, rozlisenie_x // 2 * k, sirka_dielika):
            pero_os.setheading(90)
            pero_os.teleport(i, -3)
            pero_os.fd(6)
            pero_os.write(cislo_os := cislo_os + k)
        cislo_os = 0
        pero_os.setheading(0)
        sirka_dielika = rozlisenie_y // (2 * pocet_dielkov) * k
        for j in range(sirka_dielika, rozlisenie_y // 2 * k, sirka_dielika):
            pero_os.teleport(-3, j)
            pero_os.fd(6)
            pero_os.up()
            pero_os.fd(6)
            pero_os.down()
            pero_os.write(cislo_os := cislo_os + k)



def ciarkovana_ciara(
    pero_ciara, x1: int, y1: int, x2: int, y2: int, dlzka: int
) -> None:
    pass


def main():
    tabula = turtle.Screen()
    rozl_x = 1024
    rozl_y = 768
    gen_od = -10
    gen_do = 10
    tabula.screensize(rozl_x, rozl_y)
    tabula.setup(rozl_x + 50, rozl_y + 50)
    tabula.title("Vygenerovane body")
    pero = turtle.Turtle()
    pero.pensize(2)
    pero.pencolor("blue")

    body = list()
    # tabula.tracer(0)

    for _ in range(5):
        body.append(generuj_bod(gen_od, gen_do))

    # body1 = [generuj_bod(1,20) for _ in range(10)]
    body.sort(key=porovnaj)

    kresli_osi(pero, gen_do, rozl_x, rozl_y)
    pero.setheading(0)

    pero.lt(-90)
    pero.color("black")
    # vytvori body, napise k nim suradnice s poradim a spoji ciarou s pociatkom + napise vzdialenost
    p_x = rozl_x // (2 * gen_do)
    p_y = rozl_y // (2 * gen_do)
    for index, i in enumerate(body):
        x_sur: int = i.x * p_x
        y_sur: int = i.y * p_y
        pero.teleport(x_sur, y_sur)
        pero.dot(10, "red")
        pero.teleport(x_sur, y_sur + 5)
        pero.write(f" {index+1}->{i}", align="left", font=("Courier", 12, "bold"))
        pero.color("red")
        pero.teleport(x_sur // 2, y_sur // 2)
        pero.write(
            f"{i.vrat_vzdialenost():.2f}", align="left", font=("Courier", 12, "bold")
        )
        pero.color("black")
        pero.teleport(x_sur, y_sur)
        pero.color("red")
        pero.setposition(0, 0)
        pero.color("black")
    #
    #         k = 0
    #         if i.y > 0:
    #             while k < i.y * p_y:
    #                 pero.teleport(i.x * p_x, k)
    #                 k += 10
    #                 pero.setposition(i.x * p_x, k)
    #                 k += 10
    #         elif i.y < 0:
    #             while k > i.y * p_y:
    #                 pero.teleport(i.x * p_x, k)
    #                 k -= 10
    #                 pero.setposition(i.x * p_x, k)
    #                 k -= 10
    #
    #         k = 0
    #         if i.x > 0:
    #             while k < i.x * p_x:
    #                 pero.teleport(k, i.y * p_y)
    #                 k += 10
    #                 pero.setposition(k, i.y * p_y)
    #                 k += 10
    #         elif i.x < 0:
    #             while k > i.x * p_x:
    #                 pero.teleport(k, i.y * p_y)
    #                 k -= 10
    #                 pero.setposition(k, i.y * p_y)
    #                 k -= 10
    #     tabula.update()
    #     for i in body:
    #         print(f"{i} {i.vrat_vzdialenost():6.2f}")
    tabula.mainloop()


if __name__ == "__main__":
    main()
