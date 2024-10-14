import argparse
from .display_cmd import display_command
from .list_cmd import list_command
from .demos import demo_command


def create_cli_parser() -> argparse.ArgumentParser:
    program = argparse.ArgumentParser(prog="tasksch")
    program.set_defaults(func=lambda x: program.print_help())
    commands = program.add_subparsers()

    list_cmd = commands.add_parser("list")
    list_cmd.set_defaults(func=list_command)

    folder_group = list_cmd.add_mutually_exclusive_group()
    folder_group.add_argument("--folders", action="store_true")
    folder_group.add_argument("--folder-filter")

    task_group = list_cmd.add_mutually_exclusive_group()
    task_group.add_argument("--tasks", action="store_true")
    task_group.add_argument("--task-filter")

    display_cmd = commands.add_parser("display")
    display_cmd.set_defaults(func=display_command)
    display_cmd.add_argument("--folder-filter")
    display_cmd.add_argument("--task-filter")
    display_cmd.add_argument("--show-general", action="store_true")
    display_cmd.add_argument("--show-settings", action="store_true")
    display_cmd.add_argument("--show-triggers", action="store_true")
    display_cmd.add_argument("--show-actions", action="store_true")

    demo_cmd = commands.add_parser("demo")
    demo_cmd.set_defaults(func=demo_command)
    demo_cmd.add_argument("--time-trigger", action="store_true")
    demo_cmd.add_argument("--daily-trigger", action="store_true")
    demo_cmd.add_argument("--weekly-trigger", action="store_true")
    demo_cmd.add_argument("--monthly-trigger", action="store_true")
    demo_cmd.add_argument("--monthlydow-trigger", action="store_true")
    demo_cmd.add_argument("--delete-all", action="store_true")
    demo_cmd.add_argument("--refresh", action="store_true")
    demo_cmd.add_argument("--suffix")
    demo_cmd.add_argument("--set-logged-in-only", action="store_true")
    demo_cmd.add_argument("--set-store-password", action="store_true")

    return program
