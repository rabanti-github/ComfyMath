import math
import random
import sys

from typing import Any, Callable, Mapping

DEFAULT_FLOAT = ("FLOAT", {"default": 0.0, "step": 0.001, "round": False})
FLOAT_MIN = -sys.float_info.max
FLOAT_MAX = sys.float_info.max

RANDOM_FLOAT_VALUE = (
    "FLOAT",
    {
        "default": 0.0,
        "min": FLOAT_MIN,
        "max": FLOAT_MAX,
        "step": 0.001,
        "round": False,
    },
)
RANDOM_FLOAT_MIN = (
    "FLOAT",
    {
        "default": -1.0,
        "min": FLOAT_MIN,
        "max": FLOAT_MAX,
        "step": 0.001,
        "round": False,
    },
)
RANDOM_FLOAT_MAX = (
    "FLOAT",
    {
        "default": 1.0,
        "min": FLOAT_MIN,
        "max": FLOAT_MAX,
        "step": 0.001,
        "round": False,
    },
)

RANDOM_FLOAT_CONSTRAINTS = [
    "Full range",
    "1 to max Float",
    "0 to max Float",
    "Min float to -1",
    "Min float to 0",
    "Custom min/max",
]
RANDOM_FLOAT_RANGES = ["Full", "Integer part only", "Decimals only"]
RANDOM_FLOAT_CONTROLS = ["Fixed", "Increment", "Decrement", "Randomize"]

FLOAT_UNARY_OPERATIONS: Mapping[str, Callable[[float], float]] = {
    "Neg": lambda a: -a,
    "Inc": lambda a: a + 1,
    "Dec": lambda a: a - 1,
    "Abs": lambda a: abs(a),
    "Sqr": lambda a: a * a,
    "Cube": lambda a: a * a * a,
    "Sqrt": lambda a: math.sqrt(a),
    "Exp": lambda a: math.exp(a),
    "Ln": lambda a: math.log(a),
    "Log10": lambda a: math.log10(a),
    "Log2": lambda a: math.log2(a),
    "Sin": lambda a: math.sin(a),
    "Cos": lambda a: math.cos(a),
    "Tan": lambda a: math.tan(a),
    "Asin": lambda a: math.asin(a),
    "Acos": lambda a: math.acos(a),
    "Atan": lambda a: math.atan(a),
    "Sinh": lambda a: math.sinh(a),
    "Cosh": lambda a: math.cosh(a),
    "Tanh": lambda a: math.tanh(a),
    "Asinh": lambda a: math.asinh(a),
    "Acosh": lambda a: math.acosh(a),
    "Atanh": lambda a: math.atanh(a),
    "Round": lambda a: round(a),
    "Floor": lambda a: math.floor(a),
    "Ceil": lambda a: math.ceil(a),
    "Trunc": lambda a: math.trunc(a),
    "Erf": lambda a: math.erf(a),
    "Erfc": lambda a: math.erfc(a),
    "Gamma": lambda a: math.gamma(a),
    "Radians": lambda a: math.radians(a),
    "Degrees": lambda a: math.degrees(a),
}

FLOAT_UNARY_CONDITIONS: Mapping[str, Callable[[float], bool]] = {
    "IsZero": lambda a: a == 0.0,
    "IsPositive": lambda a: a > 0.0,
    "IsNegative": lambda a: a < 0.0,
    "IsNonZero": lambda a: a != 0.0,
    "IsPositiveInfinity": lambda a: math.isinf(a) and a > 0.0,
    "IsNegativeInfinity": lambda a: math.isinf(a) and a < 0.0,
    "IsNaN": lambda a: math.isnan(a),
    "IsFinite": lambda a: math.isfinite(a),
    "IsInfinite": lambda a: math.isinf(a),
    "IsEven": lambda a: a % 2 == 0.0,
    "IsOdd": lambda a: a % 2 != 0.0,
}

FLOAT_BINARY_OPERATIONS: Mapping[str, Callable[[float, float], float]] = {
    "Add": lambda a, b: a + b,
    "Sub": lambda a, b: a - b,
    "Mul": lambda a, b: a * b,
    "Div": lambda a, b: a / b,
    "Mod": lambda a, b: a % b,
    "Pow": lambda a, b: a**b,
    "FloorDiv": lambda a, b: a // b,
    "Max": lambda a, b: max(a, b),
    "Min": lambda a, b: min(a, b),
    "Log": lambda a, b: math.log(a, b),
    "Atan2": lambda a, b: math.atan2(a, b),
}

FLOAT_BINARY_CONDITIONS: Mapping[str, Callable[[float, float], bool]] = {
    "Eq": lambda a, b: a == b,
    "Neq": lambda a, b: a != b,
    "Gt": lambda a, b: a > b,
    "Gte": lambda a, b: a >= b,
    "Lt": lambda a, b: a < b,
    "Lte": lambda a, b: a <= b,
}


def _random_float_bounds(
    constraint: str, minimum: float, maximum: float
) -> tuple[float, float]:
    if constraint == "Custom min/max":
        return (minimum, maximum) if minimum <= maximum else (maximum, minimum)
    if constraint == "1 to max Float":
        return 1.0, FLOAT_MAX
    if constraint == "0 to max Float":
        return 0.0, FLOAT_MAX
    if constraint == "Min float to -1":
        return FLOAT_MIN, -1.0
    if constraint == "Min float to 0":
        return FLOAT_MIN, 0.0
    return FLOAT_MIN, FLOAT_MAX


def _clamp_float(value: float, minimum: float, maximum: float) -> float:
    return max(minimum, min(value, maximum))


def _random_float_between(
    rng: random.Random, minimum: float, maximum: float
) -> float:
    if minimum == maximum:
        return minimum

    ratio = rng.random()
    if minimum < 0.0 < maximum:
        return minimum * (1.0 - ratio) + maximum * ratio
    return minimum + (maximum - minimum) * ratio


def _randomize_integer_part(
    rng: random.Random, value: float, minimum: float, maximum: float
) -> float:
    decimals = abs(value - math.trunc(value))

    positive_min = max(0, math.ceil(minimum - decimals))
    positive_max = math.floor(maximum - decimals)
    positive_count = max(0, positive_max - positive_min + 1)

    negative_min = max(0, math.ceil(-maximum - decimals))
    negative_max = math.floor(-minimum - decimals)
    negative_count = max(0, negative_max - negative_min + 1)

    if decimals == 0.0 and positive_count and negative_count:
        negative_min = max(1, negative_min)
        negative_count = max(0, negative_max - negative_min + 1)

    candidate_count = positive_count + negative_count
    if candidate_count == 0:
        return _clamp_float(value, minimum, maximum)

    candidate = rng.randrange(candidate_count)
    if candidate < positive_count:
        return float(positive_min + candidate) + decimals

    integer_part = negative_min + candidate - positive_count
    return -(float(integer_part) + decimals)


def _randomize_decimals(
    rng: random.Random, value: float, minimum: float, maximum: float
) -> float:
    integer_part = math.trunc(value)
    if value < 0.0:
        decimal_min = max(
            minimum, math.nextafter(float(integer_part - 1), float(integer_part))
        )
        decimal_max = min(maximum, float(integer_part))
    else:
        decimal_min = max(minimum, float(integer_part))
        decimal_max = min(
            maximum, math.nextafter(float(integer_part + 1), float(integer_part))
        )

    if decimal_min > decimal_max:
        return _clamp_float(value, minimum, maximum)
    return _random_float_between(rng, decimal_min, decimal_max)


class FloatUnaryOperation:
    @classmethod
    def INPUT_TYPES(cls) -> Mapping[str, Any]:
        return {
            "required": {
                "op": (list(FLOAT_UNARY_OPERATIONS.keys()),),
                "a": DEFAULT_FLOAT,
            }
        }

    RETURN_TYPES = ("FLOAT",)
    FUNCTION = "op"
    CATEGORY = "math/float"
    DESCRIPTION = (
        "Applies a unary (one input) float operation. Operations include various operators. See help or readme for a full list."
    )


    def op(self, op: str, a: float) -> tuple[float]:
        return (FLOAT_UNARY_OPERATIONS[op](a),)


class FloatUnaryCondition:
    @classmethod
    def INPUT_TYPES(cls) -> Mapping[str, Any]:
        return {
            "required": {
                "op": (list(FLOAT_UNARY_CONDITIONS.keys()),),
                "a": DEFAULT_FLOAT,
            }
        }

    RETURN_TYPES = ("BOOLEAN",)
    FUNCTION = "op"
    CATEGORY = "math/float"
    DESCRIPTION = (
        "Tests one float value. Conditions include various operators. See help or readme for a full list."
    )

    def op(self, op: str, a: float) -> tuple[bool]:
        return (FLOAT_UNARY_CONDITIONS[op](a),)


class FloatBinaryOperation:
    @classmethod
    def INPUT_TYPES(cls) -> Mapping[str, Any]:
        return {
            "required": {
                "op": (list(FLOAT_BINARY_OPERATIONS.keys()),),
                "a": DEFAULT_FLOAT,
                "b": DEFAULT_FLOAT,
            }
        }

    RETURN_TYPES = ("FLOAT",)
    FUNCTION = "op"
    CATEGORY = "math/float"
    DESCRIPTION = (
        "Applies a binary (two inputs) float operation. Operations include various operators. See help or readme for a full list."
    )

    def op(self, op: str, a: float, b: float) -> tuple[float]:
        return (FLOAT_BINARY_OPERATIONS[op](a, b),)


class FloatBinaryCondition:
    @classmethod
    def INPUT_TYPES(cls) -> Mapping[str, Any]:
        return {
            "required": {
                "op": (list(FLOAT_BINARY_CONDITIONS.keys()),),
                "a": DEFAULT_FLOAT,
                "b": DEFAULT_FLOAT,
            }
        }

    RETURN_TYPES = ("BOOLEAN",)
    FUNCTION = "op"
    CATEGORY = "math/float"
    DESCRIPTION = (
        "Compares two float values. Conditions include various operators. See help or readme for a full list."
    )

    def op(self, op: str, a: float, b: float) -> tuple[bool]:
        return (FLOAT_BINARY_CONDITIONS[op](a, b),)


class RandomFloat:
    _rng = random.SystemRandom()

    def __init__(self) -> None:
        self._last_value: float | None = None
        self._last_input_value: float | None = None

    @classmethod
    def INPUT_TYPES(cls) -> Mapping[str, Any]:
        return {
            "required": {
                "value": RANDOM_FLOAT_VALUE,
                "constraint": (RANDOM_FLOAT_CONSTRAINTS,),
                "min": RANDOM_FLOAT_MIN,
                "max": RANDOM_FLOAT_MAX,
                "random_range": (
                    RANDOM_FLOAT_RANGES,
                    {"default": "Full"},
                ),
                "control_after_generation": (
                    RANDOM_FLOAT_CONTROLS,
                    {"default": "Randomize"},
                ),
            }
        }

    RETURN_TYPES = ("FLOAT",)
    FUNCTION = "op"
    CATEGORY = "math/float"
    DESCRIPTION = (
        "Returns a fixed, incremented, decremented, or randomized float within the selected range constraint."
    )

    @classmethod
    def IS_CHANGED(
        cls,
        value: float,
        constraint: str,
        min: float,
        max: float,
        random_range: str,
        control_after_generation: str,
    ) -> float | bool:
        if control_after_generation == "Fixed":
            return False
        return float("NaN")

    def op(
        self,
        value: float,
        constraint: str,
        min: float,
        max: float,
        random_range: str,
        control_after_generation: str,
    ) -> dict[str, Any]:
        minimum, maximum = _random_float_bounds(constraint, min, max)
        provided_value = float(value)
        last_value = self._last_value

        if last_value is None or provided_value != self._last_input_value:
            last_value = provided_value
            self._last_input_value = provided_value

        if control_after_generation == "Fixed":
            next_value = provided_value
        elif control_after_generation == "Increment":
            next_value = _clamp_float(last_value + 1.0, minimum, maximum)
        elif control_after_generation == "Decrement":
            next_value = _clamp_float(last_value - 1.0, minimum, maximum)
        elif random_range == "Integer part only":
            next_value = _randomize_integer_part(
                self._rng, last_value, minimum, maximum
            )
        elif random_range == "Decimals only":
            next_value = _randomize_decimals(self._rng, last_value, minimum, maximum)
        else:
            next_value = _random_float_between(self._rng, minimum, maximum)

        self._last_value = next_value
        return {"ui": {"value": [next_value]}, "result": (next_value,)}


def _float_fallback_binary(
    *, fallback_mode: str, a: float, b: float, fallback_value: float
) -> float:
    if fallback_mode == "A":
        return a
    if fallback_mode == "B":
        return b
    return fallback_value


def _float_fallback_unary(
    *, fallback_mode: str, a: float, fallback_value: float
) -> float:
    if fallback_mode == "A":
        return a
    return fallback_value


class FloatUnaryOperationConditional:
    @classmethod
    def INPUT_TYPES(cls) -> Mapping[str, Any]:
        return {
            "required": {
                "condition": ("BOOLEAN", {"default": False}),
                "fallback_mode": (["A", "constant"],),
                "fallback_value": DEFAULT_FLOAT,
                "op": (list(FLOAT_UNARY_OPERATIONS.keys()),),
                "a": DEFAULT_FLOAT,
            }
        }

    RETURN_TYPES = ("FLOAT",)
    FUNCTION = "op"
    CATEGORY = "math/float"
    DESCRIPTION = (
        "Applies a unary (one float input, one fallback input) float operation only when condition is true; otherwise returns a or fallback_value. Conditions include various operators. See help or readme for a full list."
    )

    def op(
        self,
        condition: bool,
        fallback_mode: str,
        fallback_value: float,
        op: str,
        a: float,
    ) -> tuple[float]:
        if condition:
            return (FLOAT_UNARY_OPERATIONS[op](a),)
        return (
            _float_fallback_unary(
                fallback_mode=fallback_mode, a=a, fallback_value=fallback_value
            ),
        )


class FloatBinaryOperationConditional:
    @classmethod
    def INPUT_TYPES(cls) -> Mapping[str, Any]:
        return {
            "required": {
                "condition": ("BOOLEAN", {"default": False}),
                "fallback_mode": (["A", "B", "constant"],),
                "fallback_value": DEFAULT_FLOAT,
                "op": (list(FLOAT_BINARY_OPERATIONS.keys()),),
                "a": DEFAULT_FLOAT,
                "b": DEFAULT_FLOAT,
            }
        }

    RETURN_TYPES = ("FLOAT",)
    FUNCTION = "op"
    CATEGORY = "math/float"
    DESCRIPTION = (
        "Applies a binary (two float inputs, one fallback input) float operation only when condition is true; otherwise returns a, b, or fallback_value. Conditions include various operators. See help or readme for a full list."
    )

    def op(
        self,
        condition: bool,
        fallback_mode: str,
        fallback_value: float,
        op: str,
        a: float,
        b: float,
    ) -> tuple[float]:
        if condition:
            return (FLOAT_BINARY_OPERATIONS[op](a, b),)
        return (
            _float_fallback_binary(
                fallback_mode=fallback_mode, a=a, b=b, fallback_value=fallback_value
            ),
        )


NODE_CLASS_MAPPINGS = {
    "CM_FloatUnaryOperation": FloatUnaryOperation,
    "CM_FloatUnaryCondition": FloatUnaryCondition,
    "CM_FloatBinaryOperation": FloatBinaryOperation,
    "CM_FloatBinaryCondition": FloatBinaryCondition,
    "CM_FloatRandomNumber": RandomFloat,
    "CM_FloatUnaryOperationConditional": FloatUnaryOperationConditional,
    "CM_FloatBinaryOperationConditional": FloatBinaryOperationConditional,
}
