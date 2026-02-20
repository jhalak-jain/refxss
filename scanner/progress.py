from rich.progress import Progress


class ScanProgress:

    def __init__(self, total):

        self.total = total

        self.progress = Progress()

        self.task = None

    def __enter__(self):

        self.progress.start()

        self.task = self.progress.add_task(

            "[cyan]Scanning...", total=self.total

        )

        return self

    def advance(self):

        self.progress.update(

            self.task,

            advance=1

        )

    def __exit__(

        self,
        exc_type,
        exc,
        tb

    ):

        self.progress.stop()

