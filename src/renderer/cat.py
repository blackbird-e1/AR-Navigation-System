import cv2

from src.renderer.overlay import resize_png
from src.renderer.overlay import overlay_png

from src.renderer.animation import get_bobbing_offset

from src.renderer.styles import CAT_WIDTH
from src.renderer.styles import CAT_HEIGHT


def draw_cat(
    frame,
    cat_image,
    frame_number,
):
    """
    Draw the animated cat onto the frame.
    """

    # Resize cat
    cat = resize_png(
        cat_image,
        CAT_WIDTH,
        CAT_HEIGHT,
    )

    frame_height, frame_width = frame.shape[:2]
    cat_height, cat_width = cat.shape[:2]

    # Center the cat
    x = (frame_width - cat_width) // 2

    # Lower the cat so it appears to lead the user
    y = int(frame_height * 0.55)

    # Bobbing animation
    y += get_bobbing_offset(frame_number)

    # Soft ground shadow
    shadow = frame.copy()

    cv2.ellipse(
        shadow,
        (
            x + cat_width // 2,
            y + cat_height - 10,
        ),
        (
            cat_width // 4,
            14,
        ),
        0,
        0,
        360,
        (0, 0, 0),
        -1,
    )

    cv2.addWeighted(
        shadow,
        0.25,
        frame,
        0.75,
        0,
        frame,
    )

    # Draw cat
    frame = overlay_png(
        frame,
        cat,
        x,
        y,
    )

    return frame