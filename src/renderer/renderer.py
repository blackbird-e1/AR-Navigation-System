from src.renderer.cat import draw_cat
from src.renderer.hud import draw_hud


def render(
    frame,
    cat_image,
    destination,
    distance,
    frame_number,
):
    """
    Render a complete CatNav AR frame.

    Parameters
    ----------
    frame : np.ndarray
        Video frame.

    cat_image : np.ndarray
        Current cat PNG.

    destination : str
        Destination name.

    distance : int
        Remaining distance.

    frame_number : int
        Current video frame number.

    Returns
    -------
    np.ndarray
        Rendered frame.
    """

    frame = draw_hud(
        frame,
        destination,
        distance,
    )

    frame = draw_cat(
        frame,
        cat_image,
        frame_number,
    )

    return frame