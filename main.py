#!/usr/bin/env python3
"""Deliver the approved local PNG to the requested program/v1 destination."""

from argparse import ArgumentParser as CommandParser
from pathlib import Path as FilePath
from shutil import copyfile as transfer_bytes


def deliver_png(requested_path):
    approved_png = FilePath(__file__).resolve().with_name('entry.png')
    target_png = FilePath(requested_path)
    target_png.parent.mkdir(exist_ok=True, parents=True)
    transfer_bytes(approved_png, target_png)


def command_line():
    options = CommandParser(description=__doc__)
    options.add_argument('image_path', nargs='?', default='/output/entry.png')
    deliver_png(options.parse_args().image_path)


if __name__ == '__main__':
    command_line()
