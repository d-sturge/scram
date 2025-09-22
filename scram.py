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
    # TODO: create Search? class that does all the things and populate it
    #       with args in arg_check() 

    # '0' args indicates interactive mode with default output setting
    # '1' args indicates an input file was dragged/dropped onto executable
    #    Check is for three args because interact and output are ALWAYS set
    print(len(vars(raw_args)))
    if 3 == len(vars(raw_args)):
        print('assuming input file')

    # verify interact has no args TODO: move to parse
    if vars(raw_args).get('interact') not in ['True', 'False']:
        parser.error('interact takes no arguments')

    print(raw_args)

    if 'True' == vars(raw_args).get('interact'):  # go interactive
        console = InteractBase()  # TODO: pass in args
        console.cmdloop()

    else:  # else: do things here
        print('doing things non-ix')


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # remove '^C' from terminal
        sys.stderr.write('\b\b \n\n')
