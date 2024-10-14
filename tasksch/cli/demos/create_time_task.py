from datetime import datetime, timedelta
from tasksch import (
    TaskService,
    TaskFolder,
    TaskDefinition,
    TriggerType,
    Duration,
    TaskInstancesPolicy,
    TaskCompatibility,
    TaskRunlevelType,
    TaskLogonType,
)
from tasksch.triggers import TimeTrigger
from tasksch.com import EMPTY_DATETIME
from ..utils import console
from .shared import CurrentUser, DemoExecutable


def set_task_registration(task: TaskDefinition, user: CurrentUser, demo_name: str):
    task.registration_info.author = f"tasksch on behalf of {user.name}"
    task.registration_info.description = f"tasksch {demo_name}"


def set_task_exec_action(task: TaskDefinition, user: CurrentUser, demo_name: str):
    exec = DemoExecutable(user)
    exec.assert_output_dir()
    exec.assert_exec_program()

    new_action = task.actions.create_exec_action()
    new_action.path = str(exec.exec_program)
    new_action.working_directory = str(exec.output_dir)
    new_action.arguments = demo_name


def set_task_settings(task: TaskDefinition):
    task.settings.allow_demand_start = True
    task.settings.execution_time_limit = Duration(minutes=1)
    task.settings.hidden = False
    task.settings.multiple_instances = TaskInstancesPolicy.TASK_INSTANCES_IGNORE_NEW
    task.settings.compatibility = TaskCompatibility.TASK_COMPATIBILITY_V2_4
    # task.settings.delete_expired_task_after = Duration(days=5)


def set_task_principal(task: TaskDefinition, user: CurrentUser):
    task.principal.id = user.name
    task.principal.run_level = TaskRunlevelType.TASK_RUNLEVEL_HIGHEST
    task.principal.logon_type = TaskLogonType.TASK_LOGON_PASSWORD 


def set_schedule_trigger(task: TaskDefinition):
    trigger: TimeTrigger = task.triggers.create_trigger(TriggerType.TASK_TRIGGER_TIME)
    trigger.execution_time_limit = Duration(minutes=1)
    execution_time = datetime.now() + timedelta(minutes=5)
    trigger.start_boundary = execution_time
    trigger.end_boundary = execution_time
    # TODO: must supply end_boundary , if we have selected task for deletion...
    # trigger.end_boundary =  None  # EMPTY_DATETIME
    trigger.enabled = True


def main(ts: TaskService, demo_folder: TaskFolder, refresh: bool, suffix: str):
    """
    Time Task Demo
    --------------

    Create a scheduled time task that triggers 5 minutes after its
    been created, and writes to the demo log file.

    """
    task_name = "TIME-DEMO"
    if suffix:
        task_name = task_name + "-" + suffix
    current_user = CurrentUser()
    current_user.ask_password()

    # check the task exists
    registered_task = demo_folder.find_task(task_name)
    if registered_task and not refresh:
        console.print(f"     {task_name} task already exists! Exiting without creating task.")
        return
    
    if registered_task and refresh:
        demo_folder.delete_task(task_name)

    console.print("[yellow]DEMO[/yellow] Creat Timed Task")
    task = ts.new_task()
    set_task_registration(task, current_user, task_name)
    set_task_exec_action(task, current_user, task_name)
    set_task_settings(task)
    set_task_principal(task, current_user)
    set_schedule_trigger(task)

    demo_folder.register_new_task_definition(
        task, task_name, current_user.uid, current_user.password
    )

    console.print(f"     {task_name} task has been created!")
