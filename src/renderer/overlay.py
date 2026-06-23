import cv2
import numpy as np


def resize_png(image, width, height):
    """
    Resize a PNG image while preserving the alpha channel.
    """
    return cv2.resize(
        image,
        (width, height),
        interpolation=cv2.INTER_AREA,
    )


def overlay_png(frame, overlay, x, y):
    """
    Overlay a transparent PNG onto a BGR frame.

    Parameters
    ----------
    frame : np.ndarray
        BGR image from the video.

    overlay : np.ndarray
        BGRA PNG image.

    x : int
        X-coordinate (top-left).

    y : int
        Y-coordinate (top-left).

    Returns
    -------
    np.ndarray
        Frame with overlay applied.
    """

    if overlay is None:
        return frame

    frame_h, frame_w = frame.shape[:2]
    overlay_h, overlay_w = overlay.shape[:2]

    # Completely outside the frame
    if (
        x >= frame_w
        or y >= frame_h
        or x + overlay_w <= 0
        or y + overlay_h <= 0
    ):
        return frame

    # Clip coordinates to frame boundaries
    x1 = max(x, 0)
    y1 = max(y, 0)

    x2 = min(x + overlay_w, frame_w)
    y2 = min(y + overlay_h, frame_h)

    # Corresponding overlay coordinates
    overlay_x1 = x1 - x
    overlay_y1 = y1 - y

    overlay_x2 = overlay_x1 + (x2 - x1)
    overlay_y2 = overlay_y1 + (y2 - y1)

    # Extract regions
    roi = frame[y1:y2, x1:x2]

    overlay_crop = overlay[
        overlay_y1:overlay_y2,
        overlay_x1:overlay_x2,
    ]

    # Separate color and alpha
    overlay_rgb = overlay_crop[:, :, :3]

    alpha = overlay_crop[:, :, 3:] / 255.0

    # Blend
    blended = (
        overlay_rgb * alpha
        + roi * (1.0 - alpha)
    ).astype(np.uint8)

    frame[y1:y2, x1:x2] = blended

    return frame