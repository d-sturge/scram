""" Extends scram.py, adding interactive console """

from cmd import Cmd


class Interact(Cmd):
    """ Superclass of interactive mode """

    def __init__(self) -> None:
        Cmd.__init__(self)

    def do_exit(self, args: str) -> None:
        """ Close SCRAM -- Like quit, just better. """
        raise SystemExit

    def do_e(self, args: str) -> None:
        """ Shortcut for '<e>xit' """
        self.do_exit(args)

    def do_quit(self, args: str) -> None:
        """ Close SCRAM. -- like exit, but different. """
        self.do_exit(args)

    def do_q(self, args: str) -> None:
        """ Shortcut for '<q>uit' """
        self.do_exit(args)


class InteractBase(Interact):
    """ Subclass of Interact for main console """

    def __init__(self) -> None:
        Interact.__init__(self)
        self.search = Search()
        self.stub = Stub()
        self.prompt = 'scram:$ '
        # check args for just interact or already have a job

    def do_search(self, args: str) -> None:
        """ Switch to 'Search' mode """
        del args
        self.search.cmdloop()

    def do_stub(self, args: str) -> None:
        """ Switch to 'Stub' (placeholder) mode """
        del args
        self.stub.cmdloop()


class Search(Interact):
    """ Subclass of Interact for search mode """

    def __init__(self) -> None:
        Interact.__init__(self)
        self.prompt = 'search:$ '

    def do_main(self, args: str) -> bool:
        """ Return to Main scram menu """
        del args
        return True


class Stub(Interact):
    """ Subclass of Interact for testing """

    def __init__(self) -> None:
        Interact.__init__(self)
        self.prompt = 'stub:$ '

    def do_main(self, args: str) -> bool:
        """ Return to Main scram menu """
        del args
        return True


if __name__ == "__main__":
    print('\n  ERROR: Module not meant to run directly\n')
