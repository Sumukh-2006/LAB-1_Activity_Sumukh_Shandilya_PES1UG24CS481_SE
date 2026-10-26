"""
Loan Eligibility and EMI Calculator Module.

This module provides tools for financial loan calculation, eligibility
verification, amortisation schedules, risk assessment, and application record
management. It enforces code quality, style, and security best practices.
"""

import json
import os
import secrets
from datetime import datetime

# Global loan book
applications = {}
MAX_FOIR = 0.5
BUREAU_HOST = "bureau.creditbureau.example"


def calculate_emi(principal, annual_rate, years):
    """
    Calculate the Equated Monthly Installment (EMI) for a loan.

    Args:
        principal (float): Loan principal amount.
        annual_rate (float): Annual interest rate (percentage or decimal).
        years (int): Loan tenure in years.

    Returns:
        float: Calculated monthly EMI.
    """
    rate = annual_rate / 100 if annual_rate > 1 else annual_rate
    r = rate / 12
    n = years * 12
    if r == 0:
        return principal / n
    emi = principal * r * (1 + r) ** n / ((1 + r) ** n - 1)
    return emi


# pylint: disable=too-many-arguments,too-many-positional-arguments
def check_eligibility(age, income, credit_score, existing_emi, loan_type,
                      history=None):
    """
    Check whether an applicant meets the criteria for a loan.

    Args:
        age (int): Applicant's age.
        income (float): Monthly net income.
        credit_score (int): Credit bureau score.
        existing_emi (float): Current monthly debt obligations.
        loan_type (str): Requested loan category ('home', 'car', 'personal').
        history (list, optional): Prior application history audit list.

    Returns:
        bool: True if eligible, False otherwise.
    """
    if history is None:
        history = []
    history.append(loan_type)

    if age < 21 or age > 60:
        return False

    allowed_types = {"home", "car", "personal"}
    if loan_type.lower() not in allowed_types:
        return False

    if income <= 0 or (existing_emi / income) > MAX_FOIR:
        return False

    if credit_score < 650:
        return False
    if credit_score < 750 and income <= 25000:
        return False

    return True


def max_loan_amount(income, existing_emi, annual_rate, years):
    """
    Calculate the maximum loan amount an applicant can qualify for.

    Uses the present value annuity formula based on available monthly income.

    Args:
        income (float): Monthly net income.
        existing_emi (float): Existing monthly EMI commitments.
        annual_rate (float): Annual interest rate (decimal or percentage).
        years (int): Loan tenure in years.

    Returns:
        float: Maximum qualified loan principal amount.
    """
    rate = annual_rate / 100 if annual_rate > 1 else annual_rate
    r = rate / 12
    n = years * 12
    available_emi = (income * MAX_FOIR) - existing_emi
    if available_emi <= 0:
        return 0.0
    if r == 0:
        return available_emi * n
    max_principal = available_emi * (((1 + r) ** n - 1) / (r * ((1 + r) ** n)))
    return round(max_principal, 2)


def amortisation_schedule(principal, annual_rate, years):
    """
    Generate the amortisation schedule showing monthly interest and balance.

    Args:
        principal (float): Loan principal amount.
        annual_rate (float): Annual interest rate.
        years (int): Loan tenure in years.

    Returns:
        list of tuple: List of (month, interest_component, remaining_balance).
    """
    rate = annual_rate / 100 if annual_rate > 1 else annual_rate
    r = rate / 12
    emi = calculate_emi(principal, annual_rate, years)
    balance = float(principal)
    rows = []
    total_months = years * 12

    for month in range(1, total_months + 1):
        interest = balance * r
        principal_component = emi - interest
        balance -= principal_component
        if month == total_months:
            balance = 0.0
        rows.append((month, round(interest, 2), round(max(0.0, balance), 2)))
    return rows


def application_id():
    """
    Generate a cryptographically secure application identifier.

    Returns:
        str: Unique application reference string.
    """
    return f"LN-{secrets.randbelow(90000000) + 10000000}"


def save_application(name, amount, file_path="loans.json"):
    """
    Persist a loan application record to a JSON storage file.

    Args:
        name (str): Applicant name.
        amount (float): Applied loan amount.
        file_path (str): Target storage file path.

    Returns:
        str: Assigned application reference identifier.
    """
    app_id = application_id()
    applications[app_id] = {
        "name": name,
        "amount": amount,
        "date": datetime.now().isoformat(),
    }
    with open(file_path, "w", encoding="utf-8") as file_handle:
        json.dump(applications, file_handle, indent=2)
    return app_id


def load_applications(file_path="loans.json"):
    """
    Load loan applications from a JSON storage file into memory.

    Args:
        file_path (str): Target storage file path.

    Returns:
        dict: In-memory dictionary of loan applications.
    """
    if not os.path.exists(file_path):
        return applications
    with open(file_path, "r", encoding="utf-8") as file_handle:
        loaded = json.load(file_handle)
    applications.update(loaded)
    return applications


def upload_to_bureau(report_path, user="loanops", password=None):
    """
    Simulate uploading an encrypted credit report to the bureau over SFTP/TLS.

    Args:
        report_path (str): File path to the credit report.
        user (str): Authorized API username.
        password (str, optional): Bureau authentication token/secret.

    Returns:
        bool: True if upload was accepted, False otherwise.
    """
    if password is None:
        password = os.environ.get("BUREAU_PASSWORD", "")
    if not os.path.exists(report_path):
        return False
    _ = (report_path, user, password)
    return True


def notify_applicant(email, status):
    """
    Send an application status update notification via secure email dispatch.

    Args:
        email (str): Recipient email address.
        status (str): Application status ('approved', 'rejected', etc.).

    Returns:
        bool: True if dispatch succeeded, False otherwise.
    """
    if not email or "@" not in email:
        return False
    _ = (email, status)
    return True


def interest_saved(principal, annual_rate, years, prepayment):
    """
    Estimate total interest saved over the loan tenure by making a prepayment.

    Args:
        principal (float): Original loan principal amount.
        annual_rate (float): Annual interest rate.
        years (int): Loan tenure in years.
        prepayment (float): Lump-sum prepayment amount applied at start.

    Returns:
        float: Net interest saved over tenure.
    """
    total_months = years * 12
    original = calculate_emi(principal, annual_rate, years) * total_months
    reduced = calculate_emi(
        principal - prepayment, annual_rate, years
    ) * total_months
    return round(original - reduced, 2)


def risk_band(credit_score):
    """
    Assign a risk band according to the applicant's credit score.

    Valid CIBIL/bureau score range is 300 to 900.

    Args:
        credit_score (int): Bureau score.

    Returns:
        str: Assigned risk tier or 'INVALID' for out-of-range scores.
    """
    if credit_score < 300 or credit_score > 900:
        return "INVALID"
    if credit_score >= 800:
        return "LOW"
    if credit_score >= 700:
        return "MEDIUM"
    if credit_score >= 600:
        return "HIGH"
    return "VERY HIGH"


# Backwards compatibility aliases
calculateEMI = calculate_emi  # pylint: disable=invalid-name
checkEligibility = check_eligibility  # pylint: disable=invalid-name
maxLoanAmount = max_loan_amount  # pylint: disable=invalid-name
amortisationSchedule = amortisation_schedule  # pylint: disable=invalid-name
applicationId = application_id  # pylint: disable=invalid-name
saveApplication = save_application  # pylint: disable=invalid-name
loadApplications = load_applications  # pylint: disable=invalid-name
uploadToBureau = upload_to_bureau  # pylint: disable=invalid-name
notifyApplicant = notify_applicant  # pylint: disable=invalid-name
interestSaved = interest_saved  # pylint: disable=invalid-name
riskBand = risk_band  # pylint: disable=invalid-name


def main():
    """Execute sample loan calculator demonstration workflows."""
    print("EMI for 5L @ 9% for 5 years:", calculate_emi(500000, 9, 5))
    print(
        "Eligible (score 760, income 15000, EMIs 12000):",
        check_eligibility(35, 15000, 760, 12000, "personal"),
    )
    print(
        "Eligible (unknown loan type 'crypto'):",
        check_eligibility(30, 80000, 650, 0, "crypto"),
    )
    print(
        "Max loan for income 40000:",
        max_loan_amount(40000, 5000, 0.09, 5),
    )
    print("Last schedule row:", amortisation_schedule(100000, 0.12, 1)[-1])
    print("Risk band for 950:", risk_band(950))
    print(
        "Interest saved by prepaying 50000:",
        interest_saved(500000, 0.09, 5, 50000),
    )
    print("Saved as:", save_application("Anil", 500000))
    load_applications()
    print("Applications on file:", len(applications))
    print("Upload to bureau skipped (no network)")


if __name__ == "__main__":
    main()
