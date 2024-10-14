import typing as t
from tasksch import TaskService
from .shared import DEMO_FOLDER_NAME
from . import create_demo_folder
from . import create_time_task


class DemoArgs(t.Protocol):
    time_trigger: bool
    refresh: bool
    suffix: str


def demo_command(args: DemoArgs):
    with TaskService() as ts:
        create_demo_folder.main(ts)
        demo_folder = ts.root_folder().get_folder(DEMO_FOLDER_NAME)

        if args.time_trigger:
            create_time_task.main(ts, demo_folder, args.refresh, args.suffix)
