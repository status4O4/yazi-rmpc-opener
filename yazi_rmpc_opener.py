#!/usr/bin/env python
"""Adds given tracks to rmpc and if music isn't playing, start playing at the first added track"""

from enum import Enum
from typing import Any
import subprocess

import json
import argparse


class RmpcCommand(Enum):
    STATUS = "status"
    ADD = "add"
    PLAY = "play"


parser = argparse.ArgumentParser(
    description="Add tracks to the rmpc queue and play them."
)
parser.add_argument("tracks", nargs="+", help="List of tracks to add to the queue.")


def main() -> None:
    args = parser.parse_args()
    add_tracks_to_queue_and_play(args.tracks)


def add_tracks_to_queue_and_play(tracks: list[str]):
    rmpc_status = get_status()

    for track in tracks:
        subprocess.run(
            f'rmpc {RmpcCommand.ADD.value} "{track}"', check=True, shell=True
        )

    playlist_len = int(rmpc_status["playlistlength"])
    if rmpc_status["state"] != "Play":
        subprocess.run(
            f"rmpc {RmpcCommand.PLAY.value} {playlist_len}", check=True, shell=True
        )


def get_status() -> dict[str, Any]:
    output = subprocess.run(
        f"rmpc {RmpcCommand.STATUS.value}",
        check=True,
        capture_output=True,
        text=True,
        shell=True,
    )
    return json.loads(output.stdout)


if __name__ == "__main__":
    main()
