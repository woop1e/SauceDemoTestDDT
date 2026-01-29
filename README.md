# Assignment 6: Data-Driven and Cross-Browser Automated Testing

## Overview

This project demonstrates automated testing using data-driven testing principles and cross-browser testing on BrowserStack cloud platform. The implementation uses Python with Selenium WebDriver to test login functionality on SauceDemo website.

## Project Structure

```
project/
├── tests/
│   └── test_login_clean.py       # Main test file
├── testdata/
│   └── testData.xlsx              # Test data in Excel format
├── logs/
│   └── test_execution.log         # Execution logs
├── screenshots/
│   └── (failure screenshots)      # Screenshots captured on test failures
├── .env                           # BrowserStack credentials
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## Features

- Data-driven testing using Excel files
- Cross-browser testing on Chrome and Firefox
- BrowserStack cloud platform integration
- Comprehensive logging with timestamps
- Automatic screenshot capture on failures
- Separate handling for assertion errors and unexpected errors
- Secure credential management using environment variables

## Prerequisites

- Python 3.8 or higher
- BrowserStack account with valid credentials
- pip package manager

## Installation

1. Clone the repository:
```bash
git clone [YOUR REPOSITORY URL]
cd [REPOSITORY NAME]
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file in the project root:
```
BROWSERSTACK_USERNAME=your_username
BROWSERSTACK_ACCESS_KEY=your_access_key
```

## Test Data Structure

The `testData.xlsx` file contains the following columns:

| Column   | Description                                    |
|----------|------------------------------------------------|
| username | Login username to test                         |
| password | Password for the username                      |
| expected | Expected result (success, locked, or error)    |

### Sample Test Data

| username                | password       | expected |
|-------------------------|----------------|----------|
| standard_user           | secret_sauce   | success  |
| locked_out_user         | secret_sauce   | locked   |
| problem_user            | secret_sauce   | success  |
| performance_glitch_user | secret_sauce   | success  |
| invalid_user            | wrong_password | error    |

## Running Tests

### Run all tests:
```bash
pytest tests/test_login_clean.py -v
```

### Run specific test:
```bash
pytest tests/test_login_clean.py -v -k "standard_user"
```

### Run with detailed output:
```bash
pytest tests/test_login_clean.py -v -s
```

## Test Scenarios

### Positive Test Cases

1. **Standard User Login**
   - Username: standard_user
   - Expected: Successful login and redirect to inventory page

2. **Problem User Login**
   - Username: problem_user
   - Expected: Successful login despite known UI issues

3. **Performance Glitch User Login**
   - Username: performance_glitch_user
   - Expected: Successful login with potential delay

### Negative Test Cases

1. **Locked Out User**
   - Username: locked_out_user
   - Expected: Error message indicating user is locked out

2. **Invalid Credentials**
   - Username: invalid_user
   - Expected: Error message for invalid credentials

## Browser Configuration

Tests are executed on the following browsers:

- Chrome (Latest) on Windows 10
- Firefox (Latest) on Windows 10

## Logging

All test executions are logged to `logs/test_execution.log` with:
- Timestamp of each action
- Browser being tested
- Username being tested
- Test execution steps
- Test result (PASSED/FAILED)
- Error details for failures
- Screenshot paths for failures

### Sample Log Output

```
2026-01-29 10:30:15 - INFO - Test execution started
2026-01-29 10:30:15 - INFO - Loaded 5 test cases from Excel file
2026-01-29 10:30:16 - INFO - Initializing Chrome on Windows 10
2026-01-29 10:30:17 - INFO - Successfully connected to BrowserStack
2026-01-29 10:30:18 - INFO - [Chrome] Testing user: standard_user | Expected: success
2026-01-29 10:30:18 - INFO - [Chrome] Navigated to application
2026-01-29 10:30:19 - INFO - [Chrome] Entered credentials
2026-01-29 10:30:19 - INFO - [Chrome] Clicked login button
2026-01-29 10:30:20 - INFO - [Chrome] Test passed for user: standard_user
```

## Screenshots

Screenshots are automatically captured when tests fail and saved to the `screenshots/` directory with descriptive filenames:

- Format: `ASSERTION_[Browser]_[Username]_[Timestamp].png`
- Example: `ASSERTION_Chrome_locked_out_user_20260129-103045.png`

## Dependencies

The project uses the following Python libraries:

- selenium: Browser automation framework
- pytest: Testing framework with parametrization support
- pandas: Excel file reading and data manipulation
- openpyxl: Excel file format support
- python-dotenv: Environment variable management

## BrowserStack Integration

The tests use BrowserStack cloud platform for cross-browser testing. Key features:

- Automated test execution
- Video recording of test sessions
- Detailed execution logs
- Support for multiple browsers and operating systems

### BrowserStack Configuration

The test framework connects to BrowserStack using:
```python
options.set_capability("bstack:options", {
    "os": "Windows",
    "osVersion": "10",
    "projectName": "SauceDemo DDT",
    "buildName": "Assignment 6",
    "sessionName": "Login Test - Chrome"
})
```

## Troubleshooting

### Log file not created
- Verify the logs directory exists and has write permissions
- Check that pytest is not capturing output with `--capture=no` flag

### Tests not running
- Verify Excel file exists in testdata directory
- Check BrowserStack credentials in .env file
- Ensure all dependencies are installed

### BrowserStack connection issues
- Verify credentials are correct
- Check internet connectivity
- Review BrowserStack dashboard for session status

## Assignment Requirements Compliance

### Task 1: Data-Driven Testing
- Website: https://www.saucedemo.com/
- Test data stored in Excel (.xlsx format)
- Excel file contains input data and expected results
- Tests read data dynamically from Excel
- Same test executes with multiple data sets
- Assertions compare actual vs expected results
- Execution results logged for each data set

### Task 2: Cross-Browser Testing
- Platform: BrowserStack
- Automated mode execution
- Tests run on Chrome and Firefox
- Screenshots from BrowserStack available
- Video recordings available on BrowserStack dashboard
- Execution logs provided

## Repository Contents

- Source code for automated tests
- Excel file with test data and expected results
- Screenshots from BrowserStack execution
- Sample execution logs
- Complete documentation

## Author

Software Testing and Quality Assurance
January 2026

## License

This project is created for educational purposes as part of Assignment 6.