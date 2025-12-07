from solar_system import SolarSystem
import turtle
from sun import Sun
from planet import Planet

class Simulation:
    def __init__(self, solar_system: SolarSystem,
                 width: int, height: int,
                 num_periods: int):
        self.__solar_system = solar_system
        self.__width = width
        self.__height = height
        self.__num_periods = num_periods
        self.__t = turtle.Turtle()
        self.__t.hideturtle()
        self.__screen = turtle.Screen()
        self.__screen.setup(width=self.__width, height=self.__height)
        self.__screen.bgcolor("black")
        self.__screen.tracer(0)  # speed up orbit drawing
        self.__t.clear()

    def run(self):
        self.__solar_system.show_planets()
        for a_move in range(self.__num_periods):
            self.__solar_system.move_planets()
            self.__solar_system.show_planets()
            self.__screen.update()
        self.freeze()

    def freeze(self):
        self.__screen.exitonclick()

if __name__ == '__main__':
    solar_system = SolarSystem()
    simulation = Simulation(solar_system, 500, 500, 2500)

    sol = Sun("SOL", 5000, 1000000000000000, 5800, 0, 0)

    solar_system.add_sun(sol)

    comet = Planet("Comet", 50.0, 100.0, 75, 0, 75, 20.0, 0.0, "white")
    solar_system.add_planet(comet)

    earth = Planet("Earth", 1000.0, 1.0e12, 100.0, 100.0, 0, 0, 25.83, "blue")
    solar_system.add_planet(earth)

    simulation.run()