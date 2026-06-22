from parts.handle.telescoping_handle_lower import make_telescoping_handle_lower


def make_handle_main_tube(length=None):
    return make_telescoping_handle_lower() if length is None else make_telescoping_handle_lower(length)

