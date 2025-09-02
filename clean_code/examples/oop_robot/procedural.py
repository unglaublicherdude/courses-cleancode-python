from typing import Optional, Any


class Position:
    # Define Position class as needed
    pass


class AutomatonDto:
    def __init__(self, started: bool = False, current_position: Optional[Position] = None, battery: int = 0):
        self.started = started
        self.current_position = current_position
        self.battery = battery


class RobotDto(AutomatonDto):
    pass


class DroneDto(AutomatonDto):
    def __init__(self, started: bool = False, current_position: Optional[Position] = None, battery: int = 0):
        super().__init__(started, current_position, battery)
        self.camera_stream: Any = None


# class StaubsaugerDto(AutomatonDto):
#     pass


class Controller:
    def __init__(self, automaton: AutomatonDto):
        self.automaton = automaton

    def start(self):
        automaton = self.automaton
        if not automaton.started:
            if isinstance(automaton, DroneDto):
                if automaton.battery > 4500:
                    automaton.camera_stream = []
                    automaton.started = True
            elif isinstance(automaton, RobotDto):
                if automaton.battery > 3500:
                    automaton.started = True
            # Adding a new Dto class will require to add another case

    def move(self):
        automaton = self.automaton
        if not automaton.started:
            if isinstance(automaton, DroneDto):
                pass
            elif isinstance(automaton, RobotDto):
                pass

    def find_sarah_connor(self):
        automaton = self.automaton
        if isinstance(automaton, RobotDto):
            pass
