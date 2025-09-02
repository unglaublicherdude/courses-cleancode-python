from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class Position:
    x: int
    y: int
    z: int


@dataclass
class Vector:
    x: int
    y: int
    z: int


class MovementListener:
    def on_completed(self, new_position: Position):
        pass


class Automaton(ABC):
    @abstractmethod
    def move(self, v: Vector, movement_listener: MovementListener):
        pass

    @abstractmethod
    def startup(self):
        pass

    @abstractmethod
    def shutdown(self):
        pass


class Robot(Automaton):
    def __init__(self, initial_position: Position):
        self.current_position = initial_position
        self.started = False
        self.battery = 0

    def move(self, v: Vector, movement_listener: MovementListener):
        self.current_position.x += v.x
        self.current_position.y += v.y
        self.current_position.z += v.z
        movement_listener.on_completed(self.current_position)

    def startup(self):
        if self.battery > 3500:
            self.started = True

    def shutdown(self):
        self.started = False


class Drone(Automaton):
    def __init__(self, initial_position: Position):
        self.current_position = initial_position

    def move(self, v: Vector, movement_listener: MovementListener):
        pass

    def startup(self):
        pass

    def shutdown(self):
        pass

# Uncomment to add Staubsauger implementation
# class Staubsauger(Automaton):
#     def __init__(self, initial_position: Position):
#         self.current_position = initial_position
#
#     def move(self, v: Vector, movement_listener: MovementListener):
#         pass
#
#     def startup(self):
#         pass
#
#     def shutdown(self):
#         pass


class Client1:
    def __init__(self, automaton: Automaton):
        self.automaton = automaton

    def do_stuff(self):
        automaton = self.automaton
        automaton.startup()
        automaton.move(
            Vector(2, 7, 1),
            MovementListener()
        )
        automaton.shutdown()
