import math


def get_bobbing_offset(
    frame_number,
    amplitude=7,
    speed=0.12,
):
    """
    Returns a smooth vertical bobbing animation.

    Parameters
    ----------
    frame_number : int
        Current video frame.

    amplitude : int
        Maximum movement in pixels.

    speed : float
        Animation speed.

    Returns
    -------
    int
        Vertical offset.
    """

    return round(amplitude * math.sin(frame_number * speed))


def get_scale(frame_number):
    """
    Reserved for future animations.
    """

    return 1.0


def get_rotation(frame_number):
    """
    Reserved for future animations.
    """

    return 0.0


def get_opacity(frame_number):
    """
    Reserved for future animations.
    """

    return 1.0