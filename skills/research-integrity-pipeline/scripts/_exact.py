"""Bound numeric text before integer conversion or expansion of powers of ten."""
from fractions import Fraction
import re


MAX_DIGITS = 512
MAX_EXPONENT = 512
MAX_BITS = 12000
DECIMAL = re.compile(r"([+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+))(?:[eE]([+-]?[0-9]+))?")
RATIO = re.compile(r"([+-]?[0-9]+)/([0-9]+)")


def integer(text):
    digits = text.lstrip("+-")
    if len(digits) > MAX_DIGITS or not re.fullmatch(r"[+-]?[0-9]+", text):
        raise ValueError("expected an integer with at most 512 digits")
    return int(text)


def bounded(value, field):
    if max(value.numerator.bit_length(), value.denominator.bit_length()) > MAX_BITS:
        raise ValueError(f"{field}: exact value exceeds 12000 bits, rescale the inputs")
    return value


def number(value, field="number"):
    if type(value) is int or isinstance(value, Fraction):
        return bounded(Fraction(value), field)
    if not isinstance(value, str):
        raise ValueError(f"{field}: expected an exact numeric value")
    text = value.strip()
    try:
        ratio = RATIO.fullmatch(text)
        if ratio:
            return Fraction(integer(ratio[1]), integer(ratio[2]))
        match = DECIMAL.fullmatch(text)
        if not match:
            raise ValueError("expected an integer, decimal or numerator/denominator")
        mantissa, exponent = match.groups()
        if len(mantissa.lstrip("+-").replace(".", "")) > MAX_DIGITS:
            raise ValueError("at most 512 mantissa digits allowed")
        if exponent and abs(integer(exponent)) > MAX_EXPONENT:
            raise ValueError("exponent must be between -512 and 512")
        return Fraction(text)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"{field}: {exc}") from exc
