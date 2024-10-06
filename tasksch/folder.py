import typing as t
from .com import ComObject, ComField
from .task import RegisteredTask


class TaskFolder(ComObject):
    """
    ITaskFolder: https://learn.microsoft.com/en-us/windows/win32/api/taskschd/nn-taskschd-itaskfolder

    """

    name: str = ComField("Name")
    path: str = ComField("Path")

    def get_security_descriptor(self):
        return self.com_object.GetSecurityDescriptor()

    def create_folder(self, folder_name: str) -> "TaskFolder":
        """
        Win32 API calls for a sddl, but it isn't clear how to get such a value:

        HRESULT CreateFolder(
          [in]  BSTR        subFolderName,
          [in]  VARIANT     sddl,
          [out] ITaskFolder **ppFolder

        N.B. Calling CreateFolder without the sddl still works.

        """
        result = self.find(folder_name)
        if result:
            print(f"created folder exists: {result.path}")
            return result
        return TaskFolder(
            self.com_object.CreateFolder(
                folder_name,
            )
        )

    def delete_folder(self, folder_name: str):
        # TODO: likely need to check the folder exists before deleting
        self.com_object.DeleteFolder(folder_name, 0)

    def get_folder(self, folder_path: str) -> "TaskFolder":
        return TaskFolder(self.com_object.GetFolder(folder_path))

    def get_folders(self):
        # return TaskFolderCollection(self.com_object.GetFolders(0))
        for folder in self.com_object.GetFolders(0):
            yield TaskFolder(folder)

    def tasks(self):
        for task in self.com_object.GetTasks(0):
            yield RegisteredTask(task)

    def walk(self) -> t.Generator["TaskFolder", None, None]:
        for child in self.get_folders():
            yield child
            yield from child.walk()

    def find(self, path: str):
        for child in self.walk():
            if child.path.endswith(path):
                return child
