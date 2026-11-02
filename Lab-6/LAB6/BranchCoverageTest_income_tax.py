"""
Lab 6: Branch Coverage Test Suite
Student: Sumukh Shandilya
SRN: PES1UG24CS481
Course: Software Engineering (UE23CS351AA)
Target Application: income_tax.py

Description:
This test suite is designed for 100% Branch Coverage and 100% Line Coverage.
Every conditional statement, control transfer, decision branch (evaluating both
True and False), equivalence class, and boundary condition is rigorously tested.
"""

import pytest
from income_tax import taxable_income, tax_due, refund_status


# ============================================================================
# 1. Branch Coverage Tests: taxable_income
# ============================================================================

def test_taxable_income_negative_gross():
    """Branch: gross < 0 evaluates to True (raises ValueError)."""
    with pytest.raises(ValueError, match="invalid income"):
        taxable_income(-1, "new", 0)


def test_taxable_income_new_regime_positive():
    """Branch: gross < 0 False -> regime == 'new' True -> taxable >= 0."""
    # gross: 500,000 - 75,000 deduction = 425,000
    assert taxable_income(500000, "new", 0) == 425000


def test_taxable_income_new_regime_zero_taxable():
    """Branch: regime == 'new' -> taxable < 0 True (returns 0)."""
    # gross: 50,000 - 75,000 deduction = -25,000 -> 0
    assert taxable_income(50000, "new", 0) == 0


def test_taxable_income_new_regime_exact_boundary():
    """Boundary: gross exactly equals standard deduction (taxable == 0)."""
    # gross: 75,000 - 75,000 = 0 -> returns 0
    assert taxable_income(75000, "new", 0) == 0


def test_taxable_income_old_regime_investments_capped():
    """Branch: regime == 'old' -> investments > 150000 True (capped to 150000)."""
    # deduction = 50,000 + 150,000 = 200,000
    # taxable = 800,000 - 200,000 = 600,000
    assert taxable_income(800000, "old", 200000) == 600000


def test_taxable_income_old_regime_investments_under_cap():
    """Branch: regime == 'old' -> investments > 150000 False (branch 7->9)."""
    # deduction = 50,000 + 100,000 = 150,000
    # taxable = 800,000 - 150,000 = 650,000
    assert taxable_income(800000, "old", 100000) == 650000


def test_taxable_income_old_regime_investments_exact_cap():
    """Boundary: investments exactly equal to 150,000 (investments > 150000 False)."""
    # deduction = 50,000 + 150,000 = 200,000
    # taxable = 800,000 - 200,000 = 600,000
    assert taxable_income(800000, "old", 150000) == 600000


def test_taxable_income_old_regime_zero_investments():
    """Boundary: investments = 0 under old regime."""
    # deduction = 50,000 + 0 = 50,000
    # taxable = 600,000 - 50,000 = 550,000
    assert taxable_income(600000, "old", 0) == 550000


def test_taxable_income_old_regime_clamped_zero():
    """Branch: regime == 'old' -> taxable < 0 True (returns 0)."""
    # deduction = 50,000 + 50,000 = 100,000; gross: 40,000 -> 40,000 - 100,000 < 0
    assert taxable_income(40000, "old", 50000) == 0


def test_taxable_income_unknown_regime():
    """Branch: regime unknown -> else raises ValueError('unknown regime')."""
    with pytest.raises(ValueError, match="unknown regime"):
        taxable_income(500000, "invalid_regime", 0)


# ============================================================================
# 2. Branch Coverage Tests: tax_due
# ============================================================================

def test_tax_due_negative_taxable():
    """Branch: taxable < 0 True (raises ValueError)."""
    with pytest.raises(ValueError, match="invalid amount"):
        tax_due(-500, 35)


# --- Category A: Super Senior Citizen (age >= 80, exemption 500,000) ---

def test_tax_due_super_senior_exempt():
    """Branch: age >= 80 True -> taxable <= exempt True."""
    # taxable: 400,000 <= 500,000 -> 0
    assert tax_due(400000, 85) == 0


def test_tax_due_super_senior_exact_boundary():
    """Boundary: age = 80, taxable exactly equal to exemption (500,000)."""
    assert tax_due(500000, 80) == 0


def test_tax_due_super_senior_slab_low():
    """Branch: age >= 80 True -> taxable > exempt -> slab <= 250000 True."""
    # taxable: 600,000, slab: 100,000 <= 250,000 -> 100,000 * 5% = 5,000
    assert tax_due(600000, 82) == 5000


def test_tax_due_super_senior_slab_high():
    """Branch: age >= 80 True -> taxable > exempt -> slab <= 250000 False."""
    # taxable: 850,000, slab: 350,000 > 250,000
    # tax: 12,500 + (100,000 * 20%) = 12,500 + 20,000 = 32,500
    assert tax_due(850000, 80) == 32500


# --- Category B: Senior Citizen (60 <= age < 80, exemption 300,000) ---

def test_tax_due_senior_exempt():
    """Branch: age >= 80 False -> age >= 60 True -> taxable <= exempt True."""
    # taxable: 250,000 <= 300,000 -> 0
    assert tax_due(250000, 65) == 0


def test_tax_due_senior_exact_boundary():
    """Boundary: age = 60, taxable exactly equal to exemption (300,000)."""
    assert tax_due(300000, 60) == 0


def test_tax_due_senior_slab_low():
    """Branch: age >= 60 True -> taxable > exempt -> slab <= 250000 True."""
    # taxable: 400,000, slab: 100,000 <= 250,000 -> 100,000 * 5% = 5,000
    assert tax_due(400000, 60) == 5000


def test_tax_due_senior_slab_high():
    """Branch: age >= 60 True -> taxable > exempt -> slab <= 250000 False."""
    # taxable: 700,000, slab: 400,000 > 250,000
    # tax: 12,500 + (150,000 * 20%) = 12,500 + 30,000 = 42,500
    assert tax_due(700000, 75) == 42500


# --- Category C: General Citizen (age < 60, exemption 250,000) ---

def test_tax_due_general_exempt():
    """Branch: age >= 80 False -> age >= 60 False -> taxable <= exempt True."""
    # taxable: 200,000 <= 250,000 -> 0
    assert tax_due(200000, 30) == 0


def test_tax_due_general_exact_boundary():
    """Boundary: age = 59, taxable exactly equal to exemption (250,000)."""
    assert tax_due(250000, 59) == 0


def test_tax_due_general_slab_low():
    """Branch: age < 60 -> taxable > exempt -> slab <= 250000 True."""
    # taxable: 450,000, slab: 200,000 <= 250,000 -> 200,000 * 5% = 10,000
    assert tax_due(450000, 35) == 10000


def test_tax_due_general_slab_low_boundary():
    """Boundary: slab exactly equal to 250,000."""
    # taxable: 500,000, slab: 250,000 <= 250,000 -> 250,000 * 5% = 12,500
    assert tax_due(500000, 25) == 12500


def test_tax_due_general_slab_high():
    """Branch: age < 60 -> taxable > exempt -> slab <= 250000 False."""
    # taxable: 600,000, slab: 350,000 > 250,000
    # tax: 12,500 + (100,000 * 20%) = 12,500 + 20,000 = 32,500
    assert tax_due(600000, 45) == 32500


# ============================================================================
# 3. Branch Coverage Tests: refund_status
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
