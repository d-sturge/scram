#! /usr/bin/env python3

""" Web Searcher/Crawler """

import sys

from interact.interact import InteractBase


def main():
    """ Main """
    console = InteractBase()
    console.cmdloop()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # remove '^C' from terminal
        sys.stderr.write('\b\b \n\n')
