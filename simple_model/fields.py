from typing import List

from .exceptions import EmptyField


from typing import List

from .exceptions import EmptyField


class ModelField:

    def __init__(self, model, name, value, allow_empty=True):
        """TODO: Implement this function"""
        self.model = model
        self._name = name
        self._value = value
        self.allow_empty = allow_empty

    def __repr__(self):
        """TODO: Implement this function"""
        return f"ModelField(name='{self._name}', value={repr(self._value)})"

    def __str__(self):
        """TODO: Implement this function"""
        return f"{self._name}: {self._value}"

    def _set_model_value(self, value):
        """TODO: Implement this function"""
        setattr(self.model, self._name, value)

    @property
    def name(self):
        """TODO: Implement this function"""
        return self._name

    @property
    def value(self):
        """TODO: Implement this function"""
        return self._value

    @value.setter
    def value(self, value):
        """TODO: Implement this function"""
        self._value = value
        self._set_model_value(value)

    def clean(self):
        """TODO: Implement this function"""
        if self._value is None:
            return None
        if isinstance(self._value, str):
            return self._value.strip()
        return self._value

    def validate(self):
        """TODO: Implement this function"""
        cleaned_value = self.clean()
        if not self.allow_empty and (cleaned_value is None or cleaned_value == ""):
            raise EmptyField(f"Field '{self._name}' cannot be empty")

    def to_python(self):
        """TODO: Implement this function"""
        self.validate()
        return self.clean()

    def clean(self):
        if self._clean:
            self.value = self._clean(self.value)

        try:
            self.value.clean()
        except AttributeError:
            pass

        self.validate()
        return self.value

    def validate(self):
        if not self.allow_empty and self._model.is_empty(self.value):
            raise EmptyField(self.name)

        if self._validate:
            return self._validate(self.value)

        try:
            self.value.validate()
        except AttributeError:
            return

    def to_python(self):
        if isinstance(self.value, (List, tuple)):
            python_value = []
            for value in self.value:
                try:
                    value = dict(value)
                except (TypeError, ValueError):
                    pass
                python_value.append(value)
            return python_value

        if not self.value:
            return self.value

        try:
            return dict(self.value)
        except (TypeError, ValueError):
            return self.value
