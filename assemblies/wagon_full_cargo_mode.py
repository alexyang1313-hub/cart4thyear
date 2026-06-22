from assemblies.wagon_deployed_full import make_wagon_deployed_full


def make_wagon_full_cargo_mode():
    return make_wagon_deployed_full()


def build():
    return make_wagon_full_cargo_mode()

