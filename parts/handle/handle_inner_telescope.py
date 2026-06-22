from parts.handle.telescoping_handle_upper import make_telescoping_handle_upper


def make_handle_inner_telescope(length=None):
    return make_telescoping_handle_upper() if length is None else make_telescoping_handle_upper(length)

