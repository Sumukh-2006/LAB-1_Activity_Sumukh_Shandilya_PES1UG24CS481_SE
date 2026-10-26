# Static Code Analysis Issues — Loan Eligibility and EMI Calculator

**Student Name:** Sumukh Shandilya  
**SRN:** PES1UG24CS481  
**Course:** Software Engineering (Lab 5)  
**File Analyzed:** `loan_calculator.py`  

---

## Documented Issues Table

The table below documents the security vulnerabilities, logical bugs, design code smells, and style violations identified by **Bandit**, **Pylint**, and **Flake8**, prioritized by severity (High and Medium severity issues first, followed by Low and Code Quality/Style issues).

| Issue | Type | Line(s) | Description | Fix Approach |
|---|---|---|---|---|
| **Insecure FTP Protocol Import (`B402`)** | Security (High) | Line 3 | Importing `ftplib`. Unencrypted FTP transmits credentials and sensitive banking/credit records over cleartext network packets (CWE-319), exposing data to packet sniffing and man-in-the-middle attacks. | Remove `ftplib`. Replace with secure communication channel simulation (e.g., SFTP over SSH, HTTPS with TLS, or authenticated cloud storage client). |
| **Insecure FTP Function Calls (`B321`)** | Security (High) | Lines 68–71 | Invoking `ftplib.FTP()` and plaintext methods `ftp.login()` and `ftp.storbinary()`. Sensitive credit bureau data is transferred in cleartext. | Eliminate FTP invocation. Replace `upload_to_bureau()` with secure encrypted transmission handling over SFTP/TLS, validating file paths and credentials. |
| **Insecure Deserialization via `marshal` (`B302`)** | Security (Medium) | Lines 4, 57, 64 | Using `marshal.loads()` and `marshal.dumps()` for application persistence. The `marshal` format is undocumented, not guaranteed portable across Python versions, and vulnerable to code execution/memory corruption on untrusted input (CWE-502). | Replace `marshal` with Python's standard `json` library (`json.dump` and `json.load`), writing and reading structured JSON data with UTF-8 encoding. |
| **Hardcoded Bureau Password Default (`B107`)** | Security (Low) | Line 67 | Default function parameter `password="Bureau#2024"` exposes sensitive credentials directly in source code repository (CWE-259). | Remove hardcoded password string. Default parameter to `None` and retrieve credentials dynamically from environment variables (`os.environ.get("BUREAU_PASSWORD")`). |
| **Cryptographically Insecure Pseudo-Random Generator (`B311`)** | Security (Low) | Line 5, 51 | Using `random.randint()` for loan application ID generation (`applicationId`). Standard PRNGs are deterministic and predictable (CWE-330), allowing adversaries to guess or forge application identifiers. | Replace `random.randint` with Python's standard cryptographically secure `secrets` module (`secrets.randbelow(90000000) + 10000000`). |
| **Unsafe Process Execution with Partial Path (`B404`, `B607`, `B603`)** | Security (Low) | Lines 6, 74 | Spawning `/usr/bin/mail` via `subprocess.run(["mail", ...])` using a relative executable name and unvalidated status/email parameters (CWE-78). | Replace shell-dependent subprocess spawning with secure programmatic dispatch or standard `smtplib` workflow, validating email format before dispatch. |
| **Dangerous Mutable Default Argument (`W0102`)** | Bug / Quality | Line 20 | Function signature `checkEligibility(..., history=[])` uses a mutable list default. In Python, default arguments are evaluated once at module load time; subsequent calls share the same list instance across independent invocations. | Change default parameter to `history=None` and initialize `history = []` inside the function body upon execution. |
| **Flawed Loan Eligibility Business Logic** | Logic Bug | Lines 24–25 | Condition `if credit_score > 750 or income > 25000: return True` immediately granted eligibility, bypassing the critical `existing_emi / income > MAX_FOIR` debt check and unsupported loan type checks. | Reorder validation checks: verify age, supported loan types (`home`, `car`, `personal`), and strict FOIR threshold ($\le 0.5$) before evaluating credit score and income criteria. |
| **Erroneous Annual Rate in EMI Calculation** | Logic Bug | Lines 15, 94 | Passing annual rate as percentage (9) instead of decimal (0.09) caused monthly rate to be calculated as $9 / 12 = 0.75$ (75% interest per month), leading to an absurd monthly EMI of ₹375,000 on a ₹500,000 loan. | Normalize `annual_rate` in `calculate_emi`: if `annual_rate > 1`, divide by 100 to convert percentage to decimal ($9\% \rightarrow 0.09$), producing correct monthly EMI (₹10,379.18). |
| **Unchecked Credit Score Upper Boundary** | Logic Bug | Lines 81–91 | `riskBand(950)` returned `"LOW"` because `950 >= 800`. Real-world credit scoring models (such as CIBIL/FICO) are capped between 300 and 900. Scores exceeding 900 or below 300 are invalid. | Add boundary check: `if credit_score < 300 or credit_score > 900: return "INVALID"`. |
| **Unclosed File Handles / Missing Context Managers (`R1732`)** | Quality / Resource Leak | Lines 56–58, 63–65 | Files opened using raw `open()` without exception handling or guaranteed closing, leading to potential file descriptor leaks. | Use Python `with open(..., encoding="utf-8") as f:` context managers to guarantee deterministic file closure even when exceptions occur. |
| **Built-in Name Shadowing (`W0622`)** | Quality | Line 34 | Variable named `sum` in `maxLoanAmount()` shadowed Python's built-in `sum()` function. | Rename accumulator variable to `available_emi` / `max_principal` and implement the proper discounted financial annuity formula. |
| **Unused Import & Variables (`F401`, `W0611`, `W0612`, `W0613`)** | Quality / Style | Lines 2, 33, 36 | `math` module was imported but never utilized. In `maxLoanAmount()`, argument `annual_rate` and loop variable `month` were unused. | Remove unused `import math`. Utilize `annual_rate` in present value calculation, and remove redundant loop variable. |
| **Non-Standard Function Naming (`C0103`)** | Style (PEP 8) | Lines 14, 20, 33, 40, etc. | Function names used camelCase (`calculateEMI`, `checkEligibility`, etc.) instead of PEP 8 standard snake_case naming style. | Refactor function definitions to snake_case (`calculate_emi`, `check_eligibility`, etc.) and provide backwards-compatible module-level aliases. |
| **Line Length & Formatting Violations (`E501`, `E302`, `E305`, `F541`)** | Style (PEP 8) | Multiple lines | Lines exceeded 79 characters; single blank lines between functions instead of required 2 blank lines; f-string without interpolation placeholders. | Format entire script to strict PEP 8 guidelines: wrap lines at $\le 79$ characters, add 2 blank lines around top-level definitions, and remove extraneous `f` prefixes. |

---

## Summary of Analysis Tools

- **Bandit:** Detected 8 initial security vulnerabilities (2 High, 1 Medium, 5 Low). Reduced to **0 issues** after remediation.
- **Flake8:** Detected 22 initial formatting and PEP 8 style violations. Reduced to **0 warnings/errors** after remediation.
- **Pylint:** Initial score was **5.17/10** with 28 code quality warnings. Increased to a perfect **10.00/10** with comprehensive docstrings, snake_case naming, type handling, and robust business logic.
