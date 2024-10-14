import sys
import getpass
from pathlib import Path
from tasksch import TaskService
from ..utils import console


DEMO_FOLDER_NAME = "TASKSCH-DEMOS"


def create_demo_folder(ts: TaskService) -> bool | None:
    """
    If the folder does not exist, create it and return True.

    Of the folder already exists, return None.


    """
    root = ts.root_folder()
    if not root.has_folder(DEMO_FOLDER_NAME):
        root.create_folder(DEMO_FOLDER_NAME)
        return True


class CurrentUser:
    uid: str
    pwd: str

    def __init__(self):
        self.uid = getpass.getuser()
        self.pwd = ""

    def ask_password(self):
        attempts = 0
        while not self.pwd and attempts < 3:
            attempts += 1
            pwd = getpass.getpass()
            if pwd:
                self.pwd = pwd
                return
        console.debug("Failed to provide a password, exiting program.")
        sys.exit(0)

    @property
    def name(self) -> str:
        return self.uid

    @property
    def password(self) -> str:
        return self.pwd

    @property
    def home(self) -> Path:
        return Path.home()


class DemoExecutable:
    user: CurrentUser

    def __init__(self, user: CurrentUser):
        self.user = user

    @property
    def output_dir(self) -> Path:
        return Path(self.user.home, ".tasksch-demo")

    @property
    def exec_program(self) -> Path:
        return Path(self.output_dir, "tasksch_demo.bat")

    def assert_output_dir(self):
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def assert_exec_program(self) -> str:
        """
        This is a simple batch file program that output to a log:

        echo %DATE% %TIME%: %* >> tasksch_demo_execution_log.txt

        """

        program = "echo %DATE% %TIME%: %* >> tasksch_demo_execution_log.txt"
        if not self.exec_program.exists():
            self.exec_program.write_text(program)
