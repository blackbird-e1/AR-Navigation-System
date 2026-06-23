import cv2


def load_video(path):
    cap = cv2.VideoCapture(path)

    if not cap.isOpened():
        raise Exception(f"Cannot open video: {path}")

    return cap


def create_writer(path, fps, width, height):
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")

    return cv2.VideoWriter(
        path,
        fourcc,
        fps,
        (width, height),
    )


def release(cap, writer):
    cap.release()
    writer.release()