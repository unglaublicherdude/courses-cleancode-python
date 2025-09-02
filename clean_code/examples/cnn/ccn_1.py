import os


def get_port():
    port_as_string = os.environ.get('port')
    if port_as_string is None:
        return 8080
    try:
        return int(port_as_string)
    except ValueError:
        return 8080
