"""
test_income_tax.py
Complete test suite for income_tax.py
Achieves 100% Code Coverage and 100% Branch Coverage.

Student Name: Sumukh Shandilya
SRN: PES1UG24CS481
Course: Software Engineering (UE23CS351AA) — Lab 6
"""

import pytest
from income_tax import taxable_income, tax_due, refund_status


# ============================================================================
# 1. Tests for taxable_income
# ============================================================================

def test_new_regime():
    """Initial test case: Standard deduction under new regime."""
    assert taxable_income(1000000, "new", 0) == 925000


def test_taxable_income_negative_gross():
    """Branch: gross < 0 evaluates to True (raises ValueError)."""
    with pytest.raises(ValueError, match="invalid income"):
        taxable_income(-1, "new", 0)


def test_taxable_income_new_regime_clamped_zero():
    """Branch: regime == 'new' -> taxable < 0 True (returns 0)."""
    assert taxable_income(50000, "new", 0) == 0


def test_taxable_income_new_regime_exact_boundary():
    """Boundary: gross exactly equals standard deduction (taxable == 0)."""
    assert taxable_income(75000, "new", 0) == 0


def test_taxable_income_old_regime_investments_capped():
    """Branch: regime == 'old' -> investments > 150000 True (capped to 150000)."""
    # deduction = 50,000 + 150,000 = 200,000; taxable = 800,000 - 200,000 = 600,000
    assert taxable_income(800000, "old", 200000) == 600000


def test_taxable_income_old_regime_investments_under_cap():
    """Branch: regime == 'old' -> investments > 150000 False (branch 7->9)."""
    # deduction = 50,000 + 100,000 = 150,000; taxable = 800,000 - 150,000 = 650,000
    assert taxable_income(800000, "old", 100000) == 650000


def test_taxable_income_old_regime_investments_exact_cap():
    """Boundary: investments exactly equal to 150,000."""
    assert taxable_income(800000, "old", 150000) == 600000


def test_taxable_income_old_regime_zero_investments():
    """Boundary: investments = 0 under old regime."""
    assert taxable_income(600000, "old", 0) == 550000


def test_taxable_income_old_regime_clamped_zero():
    """Branch: regime == 'old' -> taxable < 0 True (returns 0)."""
    assert taxable_income(40000, "old", 50000) == 0


def test_taxable_income_unknown_regime():
    """Branch: regime unknown -> else raises ValueError('unknown regime')."""
    with pytest.raises(ValueError, match="unknown regime"):
        taxable_income(500000, "invalid_regime", 0)


# ============================================================================
# 2. Tests for tax_due
# ============================================================================

def test_below_exemption():
    """Initial test case: taxable income below exemption threshold."""
    assert tax_due(200000, 30) == 0


def test_tax_due_negative_taxable():
    """Branch: taxable < 0 True (raises ValueError)."""
    with pytest.raises(ValueError, match="invalid amount"):
        tax_due(-500, 35)


# --- Category A: Super Senior Citizen (age >= 80, exemption 500,000) ---

def test_tax_due_super_senior_exempt():
    """Branch: age >= 80 True -> taxable <= exempt True."""
    assert tax_due(400000, 85) == 0


def test_tax_due_super_senior_exact_boundary():
    """Boundary: age = 80, taxable exactly equal to exemption (500,000)."""
    assert tax_due(500000, 80) == 0


def test_tax_due_super_senior_slab_low():
    """Branch: age >= 80 True -> taxable > exempt -> slab <= 250000 True."""
    assert tax_due(600000, 82) == 5000


def test_tax_due_super_senior_slab_high():
    """Branch: age >= 80 True -> taxable > exempt -> slab <= 250000 False."""
    assert tax_due(850000, 80) == 32500


# --- Category B: Senior Citizen (60 <= age < 80, exemption 300,000) ---

def test_tax_due_senior_exempt():
    """Branch: age >= 80 False -> age >= 60 True -> taxable <= exempt True."""
    assert tax_due(250000, 65) == 0


def test_tax_due_senior_exact_boundary():
    """Boundary: age = 60, taxable exactly equal to exemption (300,000)."""
    assert tax_due(300000, 60) == 0


def test_tax_due_senior_slab_low():
    """Branch: age >= 60 True -> taxable > exempt -> slab <= 250000 True."""
    assert tax_due(400000, 60) == 5000


def test_tax_due_senior_slab_high():
    """Branch: age >= 60 True -> taxable > exempt -> slab <= 250000 False."""
    assert tax_due(700000, 75) == 42500


# --- Category C: General Citizen (age < 60, exemption 250,000) ---

def test_tax_due_general_exact_boundary():
    """Boundary: age = 59, taxable exactly equal to exemption (250,000)."""
    assert tax_due(250000, 59) == 0


def test_tax_due_general_slab_low():
    """Branch: age < 60 -> taxable > exempt -> slab <= 250000 True."""
    assert tax_due(450000, 35) == 10000


def test_tax_due_general_slab_low_boundary():
    """Boundary: slab exactly equal to 250,000."""
    assert tax_due(500000, 25) == 12500


def test_tax_due_general_slab_high():
    """Branch: age < 60 -> taxable > exempt -> slab <= 250000 False."""
    assert tax_due(600000, 45) == 32500


# ============================================================================
# 3. Tests for refund_status
# ============================================================================

def test_refund_status_refund_on_time():
    """Branch: difference > 0 True -> filed_on_time True ('refund')."""
    assert refund_status(50000, 40000, True) == "refund"


def test_refund_status_refund_delayed():
    """Branch: difference > 0 True -> filed_on_time False ('refund delayed')."""
    assert refund_status(50000, 40000, False) == "refund delayed"


def test_refund_status_pay_balance_on_time():
    """Branch: difference > 0 False -> difference < 0 True -> filed_on_time True ('pay balance')."""
    assert refund_status(30000, 40000, True) == "pay balance"


def test_refund_status_pay_balance_penalty():
    """Branch: difference > 0 False -> difference < 0 True -> filed_on_time False ('pay balance with penalty')."""
    assert refund_status(30000, 40000, False) == "pay balance with penalty"


def test_refund_status_settled_on_time():
    """Branch: difference > 0 False -> difference < 0 False (difference == 0) -> 'settled'."""
    assert refund_status(40000, 40000, True) == "settled"


def test_refund_status_settled_late():
    """Branch: difference == 0 when filed late still returns 'settled'."""
    assert refund_status(40000, 40000, False) == "settled"
