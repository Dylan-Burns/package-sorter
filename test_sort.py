"""Comprehensive test suite for the package sorting module.

Organized by dispatch stack (STANDARD, SPECIAL, REJECTED), with dedicated
sections for exact-boundary validation, input-validation error paths,
and edge cases. Each test targets a single logical condition to make
failures easy to diagnose.
"""

import pytest
from sort import sort


# ============================================================================
# STANDARD — neither bulky nor heavy
# ============================================================================

class TestStandard:
    """Packages that are not bulky and not heavy go to STANDARD."""

    def test_small_light_package(self):
        assert sort(10, 10, 10, 5) == "STANDARD"

    def test_all_dimensions_just_under_thresholds(self):
        # Volume: 100 × 100 × 99.99 = 999,900 cm³ (< 1,000,000)
        # Max dimension: 100 cm (< 150)
        # Mass: 19.9 kg (< 20)
        assert sort(100, 100, 99.99, 19.9) == "STANDARD"

    def test_single_dimension_just_under_threshold(self):
        assert sort(149, 10, 10, 19) == "STANDARD"

    def test_minimal_package(self):
        assert sort(1, 1, 1, 1) == "STANDARD"

    def test_zero_dimensions_and_mass(self):
        assert sort(0, 0, 0, 0) == "STANDARD"


# ============================================================================
# SPECIAL — bulky only (not heavy)
# ============================================================================

class TestSpecialBulky:
    """Packages that are bulky but NOT heavy go to SPECIAL."""

    def test_volume_exactly_at_threshold(self):
        # 100 × 100 × 100 = 1,000,000 cm³ (>= threshold)
        assert sort(100, 100, 100, 10) == "SPECIAL"

    def test_volume_over_threshold(self):
        assert sort(200, 200, 200, 1) == "SPECIAL"

    def test_width_at_dimension_threshold(self):
        assert sort(150, 1, 1, 1) == "SPECIAL"

    def test_height_at_dimension_threshold(self):
        assert sort(1, 150, 1, 1) == "SPECIAL"

    def test_length_at_dimension_threshold(self):
        assert sort(1, 1, 150, 1) == "SPECIAL"

    def test_dimension_over_threshold(self):
        assert sort(200, 1, 1, 1) == "SPECIAL"

    def test_bulky_with_zero_mass(self):
        assert sort(150, 150, 150, 0) == "SPECIAL"

    def test_volume_just_over_threshold(self):
        # 100 × 100 × 100.01 = 1,000,100 cm³
        assert sort(100, 100, 100.01, 0) == "SPECIAL"


# ============================================================================
# SPECIAL — heavy only (not bulky)
# ============================================================================

class TestSpecialHeavy:
    """Packages that are heavy but NOT bulky go to SPECIAL."""

    def test_mass_exactly_at_threshold(self):
        assert sort(10, 10, 10, 20) == "SPECIAL"

    def test_mass_over_threshold(self):
        assert sort(1, 1, 1, 50) == "SPECIAL"

    def test_mass_just_over_threshold(self):
        assert sort(1, 1, 1, 20.01) == "SPECIAL"


# ============================================================================
# REJECTED — both bulky AND heavy
# ============================================================================

class TestRejected:
    """Packages that are both bulky and heavy are REJECTED."""

    def test_bulky_by_volume_and_heavy(self):
        assert sort(100, 100, 100, 20) == "REJECTED"

    def test_bulky_by_dimension_and_heavy(self):
        assert sort(150, 1, 1, 25) == "REJECTED"

    def test_extreme_values(self):
        assert sort(1000, 1000, 1000, 1000) == "REJECTED"

    def test_exact_both_thresholds(self):
        # Dimension exactly 150 AND mass exactly 20
        assert sort(150, 1, 1, 20) == "REJECTED"

    def test_volume_at_threshold_and_mass_at_threshold(self):
        assert sort(100, 100, 100, 20) == "REJECTED"


# ============================================================================
# Boundary precision — verify >= (not >) for all thresholds
# ============================================================================

class TestBoundaryPrecision:
    """Ensure thresholds use >= (inclusive), not > (exclusive)."""

    def test_volume_at_exactly_one_million_is_bulky(self):
        # Confirms >= not >
        assert sort(100, 100, 100, 0) == "SPECIAL"

    def test_volume_at_999999_is_not_bulky(self):
        # 99.9999 × 100 × 100 = 999,999 cm³
        assert sort(99.9999, 100, 100, 0) == "STANDARD"

    def test_dimension_at_exactly_150_is_bulky(self):
        assert sort(150, 1, 1, 0) == "SPECIAL"

    def test_dimension_at_149_is_not_bulky(self):
        assert sort(149, 1, 1, 0) == "STANDARD"

    def test_mass_at_exactly_20_is_heavy(self):
        assert sort(1, 1, 1, 20) == "SPECIAL"

    def test_mass_at_19_99_is_not_heavy(self):
        assert sort(1, 1, 1, 19.99) == "STANDARD"


# ============================================================================
# Input validation — TypeError and ValueError paths
# ============================================================================

class TestInputValidation:
    """Invalid inputs must raise clear, descriptive errors."""

    @pytest.mark.parametrize("args", [
        ("10", 10, 10, 5),
        (10, None, 10, 5),
        (10, 10, [10], 5),
        (10, 10, 10, "heavy"),
    ])
    def test_non_numeric_raises_type_error(self, args):
        with pytest.raises(TypeError, match="must be a number"):
            sort(*args)

    def test_negative_width_raises_value_error(self):
        with pytest.raises(ValueError, match="width must not be negative"):
            sort(-1, 10, 10, 5)

    def test_negative_height_raises_value_error(self):
        with pytest.raises(ValueError, match="height must not be negative"):
            sort(10, -1, 10, 5)

    def test_negative_length_raises_value_error(self):
        with pytest.raises(ValueError, match="length must not be negative"):
            sort(10, 10, -1, 5)

    def test_negative_mass_raises_value_error(self):
        with pytest.raises(ValueError, match="mass must not be negative"):
            sort(10, 10, 10, -1)


# ============================================================================
# Edge cases — floats, large numbers, mixed types
# ============================================================================

class TestEdgeCases:
    """Miscellaneous edge cases and realistic scenarios."""

    def test_float_dimensions_under_threshold(self):
        # 99.5 × 100.5 × 100.0 = 999,750 cm³ (not bulky)
        assert sort(99.5, 100.5, 100.0, 19.99) == "STANDARD"

    def test_integer_and_float_mix(self):
        assert sort(100, 100.0, 100, 10) == "SPECIAL"

    def test_very_thin_but_long_package(self):
        # Single dimension triggers bulky
        assert sort(0.1, 0.1, 200, 1) == "SPECIAL"

    def test_heavy_flat_package(self):
        # Small volume, but heavy (e.g., a lead sheet)
        assert sort(50, 50, 0.1, 25) == "SPECIAL"

    def test_zero_volume_heavy(self):
        # Degenerate: zero-area package that is heavy
        assert sort(0, 0, 0, 20) == "SPECIAL"

    def test_zero_volume_not_heavy(self):
        assert sort(0, 10, 10, 5) == "STANDARD"
