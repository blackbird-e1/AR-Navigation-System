import cv2
import os


class AssetManager:

    def __init__(self):

        self.images = {
            "forward": cv2.imread(
                os.path.join("assets", "cat_forward.png"),
                cv2.IMREAD_UNCHANGED,
            ),
            "left": cv2.imread(
                os.path.join("assets", "cat_left.png"),
                cv2.IMREAD_UNCHANGED,
            ),
            "right": cv2.imread(
                os.path.join("assets", "cat_right.png"),
                cv2.IMREAD_UNCHANGED,
            ),
            "arrived": cv2.imread(
                os.path.join("assets", "cat_arrived.png"),
                cv2.IMREAD_UNCHANGED,
            ),
        }

    def get(self, instruction):
        return self.images[instruction]