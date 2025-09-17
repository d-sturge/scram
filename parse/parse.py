""" Extends scram.py, handling argument parsing for both CLI and
    Interactive operation """

import argparse

def init_argparse() -> argparse.ArgumentParser:
    """ Parses command line arguments """
    parser = argparse.ArgumentParser(
        formatter_class=argparse.RawDescriptionHelpFormatter,
        usage='%(prog)s [COMMAND arguments]',
        description='Simple Crawler for Research, Assessment, and Mapping',
        epilog=f'HELP_MSG\nNOTE: leave COMMAND blank for interactive shell')
    parser.add_argument('COMMAND', help='Optional Command', nargs='*',
                        default=argparse.SUPPRESS)

    return parser


if __name__ == "__main__":
    print('\n  ERROR: Module not meant to run directly\n')
