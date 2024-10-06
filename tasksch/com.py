import typing as t


class ComObject:
    com_object: t.Any

    def __init__(self, obj):
        self.com_object = obj


Instance = t.TypeVar("Instance")


class ComField(t.Generic[Instance]):

    _com_field: str
    _com_type: t.Any

    def __init__(self, com_field: str, com_type: t.Type[t.Any] = None):
        self._com_field = com_field
        self._com_type = com_type

    def __get__(self, instance: ComObject, owner: t.Type[Instance]):
        value = getattr(instance.com_object, self._com_field)
        if self._com_type:
            return self._com_type(value)
        return value

    def __set__(self, obj, value):
        pass
