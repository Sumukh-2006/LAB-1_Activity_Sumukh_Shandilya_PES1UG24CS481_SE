"""
Lab 6: Code Coverage Test Suite
Student: Sumukh Shandilya
SRN: PES1UG24CS481
Course: Software Engineering (UE23CS351AA)
Target Application: income_tax.py

Description:
This test suite is designed specifically for Line/Statement (Code) Coverage.
It achieves >= 90% code coverage (95% line coverage) by executing 37 out of 39 statements
in the income_tax module.

Notice:
While line coverage is 95%, multiple logical branches remain unexercised
(such as investments <= 150000 under old regime, and late filing scenarios).
This illustrates the key difference between code coverage and branch coverage.
"""

import pytest
from income_tax import taxable_income, tax_due, refund_status


# ============================================================================
# 1. Tests for taxable_income (Statement Coverage)
# ============================================================================

def test_taxable_income_negative_gross():
    """Verify ValueError is raised when gross income is negative."""
    with pytest.raises(ValueError, match="invalid income"):
        taxable_income(-5000, "new", 0)


def test_taxable_income_new_regime_standard():
    """Verify new regime standard deduction (75,000) with positive taxable income."""
    # gross: 1,000,000 - deduction: 75,000 = 925,000
    assert taxable_income(1000000, "new", 0) == 925000


def test_taxable_income_new_regime_zero_taxable():
    """Verify taxable income is 0 when gross is less than deduction under new regime."""
    # gross: 50,000 - deduction: 75,000 = -25,000 -> clamped to 0
    assert taxable_income(50000, "new", 0) == 0


def test_taxable_income_old_regime_investments_capped():
    """Verify old regime with investments exceeding the 150,000 statutory cap."""
    # deduction = 50,000 + min(200,000, 150,000) = 200,000
    # gross: 600,000 - deduction: 200,000 = 400,000
    # Note: Only tests investments > 150,000; leaves investments <= 150,000 branch unexercised.
    assert taxable_income(600000, "old", 200000) == 400000


def test_taxable_income_invalid_regime():
    """Verify ValueError is raised for an unrecognized tax regime."""
    with pytest.raises(ValueError, match="unknown regime"):
        taxable_income(500000, "custom_regime", 0)


# ============================================================================
# 2. Tests for tax_due (Statement Coverage)
# ============================================================================

def test_tax_due_negative_taxable():
    """Verify ValueError is raised when taxable amount is negative."""
    with pytest.raises(ValueError, match="invalid amount"):
        tax_due(-1000, 30)


def test_tax_due_super_senior_low_slab():
    """Verify super senior citizen (age >= 80, exemption 500,000) in first slab (5%)."""
    # taxable: 600,000, exempt: 500,000, slab: 100,000 <= 250,000 -> 100,000 * 5% = 5,000
    assert tax_due(600000, 82) == 5000


def test_tax_due_senior_high_slab():
    """Verify senior citizen (age >= 60, exemption 300,000) in higher slab (20%)."""
    # taxable: 700,000, exempt: 300,000, slab: 400,000 > 250,000
    # 12,500 + (150,000 * 20%) = 12,500 + 30,000 = 42,500
    assert tax_due(700000, 65) == 42500


def test_tax_due_general_exempt():
    """Verify general citizen (age < 60, exemption 250,000) within exempt threshold."""
    # taxable: 200,000 <= 250,000 -> tax due is 0
    assert tax_due(200000, 40) == 0


# ============================================================================
# 3. Tests for refund_status (Statement Coverage)
# ============================================================================

def test_refund_status_refund():
    """Verify refund status when tax paid exceeds tax due (filed on time)."""
    # difference: 60,000 - 50,000 = +10,000 > 0, filed_on_time=True -> "refund"
    # Note: Does not test filed_on_time=False (leaves "refund delayed" statement unreached).
    assert refund_status(60000, 50000, True) == "refund"


def test_refund_status_pay_balance():
    """Verify payment status when tax paid is less than tax due (filed on time)."""
    # difference: 30,000 - 50,000 = -20,000 < 0, filed_on_time=True -> "pay balance"
    # Note: Does not test filed_on_time=False (leaves "pay balance with penalty" statement unreached).
    assert refund_status(30000, 50000, True) == "pay balance"


def test_refund_status_settled():
    """Verify settled status when tax paid equals tax due."""
    # difference: 50,000 - 50,000 = 0 -> "settled"
    assert refund_status(50000, 50000, True) == "settled"
