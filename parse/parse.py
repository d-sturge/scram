""" Extends scram.py, handling argument parsing for both CLI and
    Interactive operation """

import argparse
import sys

from typing import Final

HELP_MSG: Final[str] = (
    'available COMMANDS:\n'
    '  -i\t\t\tInteractive mode\n'
    '  ...\t\t\t...\n'
    '  -h [opt: command]\tShow this message, optionally describe '
    'command\n\n')

class CustomParser(argparse.ArgumentParser):
    def error(self, message):
        sys.stderr.write(f'error: {message}\n')
        self.print_help()
        input('\nPress any key to exit')
        raise SystemExit


class HelpFormatter(argparse.HelpFormatter):
    def _format_action_invocation(self, action: argparse.Action) -> str:
        formatted = super()._format_action_invocation(action)
        if action.option_strings and action.nargs != 0:
            formatted = formatted.replace(
                f" {self._format_args(action,
                    self._get_default_metavar_for_optional(action))}",
                "",
                len(action.option_strings) - 1)

        return formatted


def init_argparse() -> argparse.ArgumentParser:
    """ Parses command line arguments """
    parser = CustomParser(
        formatter_class=HelpFormatter,
        usage='%(prog)s [-x] [-d DOMAIN] [-i INPUT_FILE] [-o OUTPUT_FILE]',
        description='Simple Crawler for Research, Assessment, and Mapping',
        epilog=f'{HELP_MSG}\n')
    parser.add_argument('-x', '--interact', default='True', const='False',
                        nargs='?', metavar='')
    parser.add_argument('-d', '--domain', default=argparse.SUPPRESS)
    parser.add_argument('-i', '--infile', default=argparse.SUPPRESS)
    parser.add_argument('-o', '--outfile', default='./out.xls')

    return parser


if __name__ == "__main__":
    print('\n  ERROR: Module not meant to run directly\n')
