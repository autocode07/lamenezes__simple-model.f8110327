from typing import Any, Dict, List

from .models import Model
from .utils import camel_case, coerce_to_alpha, snake_case


def model_class_builder(class_name: str, data: Any) -> type:
    keys = data.keys() or ('',)
    attrs = {
        'allow_empty': '__all__',
        'fields': tuple(keys),
    }
    new_class = type(class_name, (Model,), attrs)
    return new_class


def model_builder(data: Any, class_name: str='MyModel', recurse: bool=True,
    snake_case_keys: bool=True, alpha_keys: bool=True) ->Model:
    """TODO: Implement this function"""
    pass
