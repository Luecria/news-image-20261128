#!/usr/bin/env python3
"""Copy the approved newspaper PNG to the program/v1 image location."""

import argparse as cli_arguments
import shutil as file_transfer
from pathlib import Path as Location


DEFAULT_IMAGE_PATH = '/output/entry.png'


def install_image(image_destination):
    bundled_image = Location(__file__).resolve().parent.joinpath('entry.png')
    requested_image = Location(image_destination)
    requested_image.parent.mkdir(parents=True, exist_ok=True)
    file_transfer.copyfile(bundled_image, requested_image)


def launch():
    argument_reader = cli_arguments.ArgumentParser(description=__doc__)
    argument_reader.add_argument('destination', default=DEFAULT_IMAGE_PATH, nargs='?')
    chosen_arguments = argument_reader.parse_args()
    install_image(chosen_arguments.destination)


if __name__ == '__main__':
    launch()
