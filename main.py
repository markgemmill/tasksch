from tsksch.scheduler import TaskService


def run_create_folder():
    with TaskService() as ts:
        root = ts.root_folder()
        # new_folder = root.create_folder(r"MGEMMILL\testing")
        # print("folder 1 created:")
        # print(f"   {new_folder.path}")
        # print(id(root))

        # root.create_folder("MGEMMILL\\testing\\temp3")
        # root.delete_folder("MGEMMILL\\testing\\temp2")
        # root.delete_folder("MGEMMILL\\testing\\temp3")
        new_folder = root.create_folder("MGEMMILL\\testing\\temp4")
        print(f">>> {new_folder.name}")
        print(f">>> {new_folder.path}")

        testing_folder = root.get_folder(r"MGEMMILL\testing")
        # print(id(new_folder))
        print(f">>> {testing_folder.name}")
        print(f">>> {testing_folder.path}")

        sub_folder = new_folder.create_folder("again")
        print(f">>> {sub_folder.name}")
        print(f">>> {sub_folder.path}")

        moo_folder = new_folder.get_folder("moo")
        print(f">>> {moo_folder.name}")
        print(f">>> {moo_folder.path}")

        # secinfo = new_folder.get_security_descriptor()
        # print(f">>> {secinfo}")

        # okay = new_folder.delete_folder("temp")
        # print(f"OK: {okay}")

        # temp_folder = new_folder.create_folder("temp")
        # print("temp folder 1 created:")
        # print(f"   {temp_folder.path}")
        #
        # input("Press Enter to continue...")
        #
        # delete_result = new_folder.delete_folder("temp")
        # print(f"temp folder deleted: {delete_result}")


def main():
    with TaskService() as tasks:
        print(tasks.server)
        # print(tasks.options())
        # print("running tasks:")

        # for task in tasks.running_tasks():
        #     print(task.id)
        #     print(task.name)
        #     print(task.path)

        # root = tasks.root_folder()

        # for folder in root.walk():
        #     print(f"DIR: {folder.path}")
        #     for task in folder.tasks():
        #         print(f"   - {task.path}")

        for task in tasks.registered_tasks(
            folder_path_filter=r"\Mozilla"
            # , task_filter=".*Agent.*"
        ):
            print(f"TASK: {task.path}")
            print(f"  enabled: {task.enabled}")
            print(f" last run: {task.last_runtime}")
            reginfo = task.definition.registration_info
            print(f"   author: {reginfo.author}")
            print(f"     date: {reginfo.date}")
            print(f"  descrip: {reginfo.description}")

            print(task.definition.principal.display())
            # print(task.definition.settings.xml_text)

            triggers = task.definition.triggers
            for trigger in triggers:
                display = trigger.display()
                width = max([len(d[0]) for d in display])
                fmt_str = f"{{: >{width}}}: {{}}"
                for name, value in display:
                    print(fmt_str.format(name, value))

            for action in task.definition.actions:
                display = action.display()
                width = max([len(d[0]) for d in display])
                fmt_str = f"{{: >{width}}}: {{}}"
                for name, value in display:
                    print(fmt_str.format(name, value))


if __name__ == "__main__":
    # main()
    run_create_folder()
