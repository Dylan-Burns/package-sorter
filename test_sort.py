import pytest
from sort import sort


# --- STANDARD: not bulky, not heavy ---

def test_standard_small_light():
    assert sort(10, 10, 10, 5) == "STANDARD"


def test_standard_just_under_thresholds():
    # Volume = 999,999 cm³, mass = 19.9 kg
    assert sort(100, 100, 99.99, 19.9) == "STANDARD"


def test_standard_dimension_just_under():
    assert sort(149, 10, 10, 19) == "STANDARD"


# --- SPECIAL: bulky only ---

def test_special_bulky_by_volume():
    # Volume = 1,000,000 cm³ exactly
    assert sort(100, 100, 100, 10) == "SPECIAL"


def test_special_bulky_by_volume_over():
    assert sort(200, 200, 200, 1) == "SPECIAL"


def test_special_bulky_by_single_dimension():
    assert sort(150, 1, 1, 1) == "SPECIAL"


def test_special_bulky_by_height():
    assert sort(1, 150, 1, 1) == "SPECIAL"


def test_special_bulky_by_length():
    assert sort(1, 1, 150, 1) == "SPECIAL"


# --- SPECIAL: heavy only ---

def test_special_heavy_exact():
    assert sort(10, 10, 10, 20) == "SPECIAL"


def test_special_heavy_over():
    assert sort(1, 1, 1, 50) == "SPECIAL"


# --- REJECTED: both bulky and heavy ---

def test_rejected_bulky_volume_and_heavy():
    assert sort(100, 100, 100, 20) == "REJECTED"


def test_rejected_bulky_dimension_and_heavy():
    assert sort(150, 1, 1, 25) == "REJECTED"


def test_rejected_both_extreme():
    assert sort(200, 200, 200, 100) == "REJECTED"


# --- Edge cases ---

def test_zero_dimensions():
    assert sort(0, 0, 0, 0) == "STANDARD"


def test_zero_mass_bulky():
    assert sort(150, 150, 150, 0) == "SPECIAL"


def test_float_inputs():
    assert sort(99.5, 100.5, 100.0, 19.99) == "SPECIAL"  # volume ~= 1,000,000


def test_very_large_package():
    assert sort(1000, 1000, 1000, 1000) == "REJECTED"
