#! /usr/bin/env python3

""" Web Searcher/Crawler """

import os.path
import sys

from interact.interact import InteractBase
from parse import parse

def main():
    """ Main """
    parser = parse.init_argparse()
    raw_args = parser.parse_args()

    print(raw_args)

    # if none or interact: fire up console
    console = InteractBase()
    console.cmdloop()

    # else: do things here


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # remove '^C' from terminal
        sys.stderr.write('\b\b \n\n')
