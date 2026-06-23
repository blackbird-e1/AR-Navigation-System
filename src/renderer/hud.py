import cv2

from src.renderer.styles import (
    FONT,
    PANEL_PADDING,
    TEXT_COLOR,
    TITLE_SCALE,
    THICKNESS,
)


def draw_title(frame):
    """
    Draw application title.
    """

    cv2.putText(
        frame,
        "CatNav AR",
        (PANEL_PADDING, 45),
        FONT,
        TITLE_SCALE,
        TEXT_COLOR,
        THICKNESS,
        cv2.LINE_AA,
    )

    return frame


def draw_bottom_card(frame, destination, distance):
    """
    Draw a compact navigation card at the bottom.
    """

    h, w = frame.shape[:2]

    card_width = 420
    card_height = 90

    x = (w - card_width) // 2
    y = h - 120

    overlay = frame.copy()

    cv2.rectangle(
        overlay,
        (x, y),
        (x + card_width, y + card_height),
        (40, 40, 40),
        -1,
    )

    cv2.addWeighted(
        overlay,
        0.70,
        frame,
        0.30,
        0,
        frame,
    )

    # Destination (left)
    cv2.putText(
        frame,
        destination,
        (x + 18, y + 32),
        FONT,
        0.75,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    # Distance (right)
    distance_text = f"{distance} m"

    text_size, _ = cv2.getTextSize(
        distance_text,
        FONT,
        0.75,
        2,
    )

    cv2.putText(
        frame,
        distance_text,
        (
            x + card_width - text_size[0] - 18,
            y + 32,
        ),
        FONT,
        0.75,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    # Divider
    cv2.line(
        frame,
        (x + 15, y + 45),
        (x + card_width - 15, y + 45),
        (80, 80, 80),
        1,
    )

    # Follow Me
    follow_text = "Follow Me"

    text_size, _ = cv2.getTextSize(
        follow_text,
        FONT,
        0.9,
        2,
    )

    cv2.putText(
        frame,
        follow_text,
        (
            (w - text_size[0]) // 2,
            y + 75,
        ),
        FONT,
        0.9,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )

    return frame


def draw_hud(frame, destination, distance):
    """
    Draw the complete HUD.
    """

    frame = draw_title(frame)

    frame = draw_bottom_card(
        frame,
        destination,
        distance,
    )

    return frame