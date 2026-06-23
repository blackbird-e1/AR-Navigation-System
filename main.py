import cv2

from src.video import load_video
from src.video import create_writer
from src.video import release

from src.navigation import Navigation
from src.assets import AssetManager

from src.renderer.renderer import render

from src.config import (
    VIDEO_PATH,
    OUTPUT_PATH,
    ROUTE_PATH,
    DESTINATION,
)


def main():

    cap = load_video(VIDEO_PATH)

    navigation = Navigation(ROUTE_PATH)

    assets = AssetManager()

    fps = cap.get(cv2.CAP_PROP_FPS)

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    writer = create_writer(
        OUTPUT_PATH,
        fps,
        width,
        height,
    )

    frame_number = 0

    while True:

        success, frame = cap.read()

        if not success:
            break

        current_time = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000

        state = navigation.current_instruction(current_time)

        cat_image = assets.get(state["instruction"])

        frame = render(
            frame=frame,
            cat_image=cat_image,
            destination=DESTINATION,
            distance=state["distance"],
            frame_number=frame_number,
        )

        writer.write(frame)

        frame_number += 1

    release(cap, writer)

    print("Finished!")


if __name__ == "__main__":
    main()