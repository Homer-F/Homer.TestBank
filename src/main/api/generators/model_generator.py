import uuid
from typing import Any, get_type_hints, get_origin, Annotated, get_args
import rstr
from src.main.api.generators.creation_rule import CreationRule
import random


class RandomModelGenerator:
    @staticmethod
    def generate(cls : type,constraints = None)-> Any:
        type_hints = get_type_hints(cls, include_extras=True)
        init_data = {}

        for field_name, annotated_type in type_hints.items():
            rule = None
            actual_type = annotated_type

            if constraints is not None:
                dynamic_max = constraints.get(field_name)
            else:
                dynamic_max = None

            if get_origin(annotated_type) is Annotated:
                actual_type , *annotations = get_args(annotated_type)
                for ann in annotations:
                    if isinstance(ann, CreationRule):
                        rule = ann
            if field_name == "role" and constraints and "role" in constraints:
                value = constraints["role"]
            elif rule and rule.regex:
                value = RandomModelGenerator._generate_from_regex(rule.regex, actual_type)
            elif rule and (rule.min is not None and rule.max is not None):
                effective_max = min(rule.max, dynamic_max) if dynamic_max is not None else rule.max
                if effective_max < rule.min:
                    raise ValueError(f"Invalid range for field '{field_name}': min={rule.min}, max={effective_max}")
                if actual_type is int:
                    value = random.randint(int(rule.min), int(effective_max))
                elif actual_type is float:
                    value = round(random.uniform(float(rule.min), float(effective_max)), 2)
                else:
                    value = RandomModelGenerator._generate_value(actual_type)

            else:
                value = RandomModelGenerator._generate_value(actual_type)

            init_data[field_name] = value

        return cls(**init_data)

    @staticmethod
    def _generate_from_regex(regex: str, field_type: type) -> Any:
        generated =rstr.xeger(regex)

        if field_type is int:
            return int(generated)
        if field_type is float:
            return float(generated)

        return generated

    @staticmethod
    def _generate_value(field_type: type) -> Any:
        if field_type is str:
            return str(uuid.uuid4())[:8]

        elif field_type is int:
            return random.randint(1, 9999)
        elif field_type is float:
            return round(random.uniform(1, 100.), 2)
        elif field_type is bool:
            return random.choice([True, False])
        elif field_type is list:
            return [str(uuid.uuid4())[:5]]
        elif isinstance(field_type, type):
            return RandomModelGenerator.generate(field_type)
        return None
