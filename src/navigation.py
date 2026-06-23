import json


class Navigation:

    def __init__(self, route_path):

        with open(route_path, "r") as f:
            self.route = json.load(f)

    def current_instruction(self, current_time):

        instruction = self.route[0]

        for point in self.route:
            if current_time >= point["time"]:
                instruction = point
            else:
                break

        return instruction