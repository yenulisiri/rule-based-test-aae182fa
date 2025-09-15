# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform basic arithmetic operations (addition, subtraction, multiplication, division).",
      "The system shall store and display the current calculation result.",
      "The system shall provide functionality to clear the calculator state.",
      "The system shall handle user input validation.",
      "The system shall provide error handling for invalid operations.",
      "The system shall perform addition of two floating-point numbers, return and store the sum (FR-001).",
      "The system shall perform subtraction of two floating-point numbers, return and store the difference (FR-002).",
      "The system shall perform multiplication of two floating-point numbers, return and store the product (FR-003).",
      "The system shall perform division of two floating-point numbers, return and store the quotient, raising ValueError if division by zero (FR-004).",
      "The system shall maintain the current calculation result by storing the result of the last performed operation and providing a method to retrieve it (FR-005).",
      "The system shall provide functionality to reset the calculator state (set stored result to 0.0) upon user selection of clear option (FR-006).",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and the current result (FR-007).",
      "The system shall handle user menu selection (choices 1-6) and accept/validate floating-point number input, handling invalid entries (FR-008).",
      "The system shall execute selected operations, get two numbers from the user, perform the operation, and display the result in \"num1 operator num2 = result\" format (FR-009).",
      "The system shall manage application startup (display welcome message and enter main loop) and termination (handle exit gracefully with goodbye message, continuously display menu until exit selected) (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second (Performance - Response Time).",
      "Application shall not exceed 50MB of RAM (Performance - Memory Usage).",
      "Application shall start within 3 seconds (Performance - Startup Time).",
      "System shall handle all input errors gracefully without crashing (Reliability - Error Handling).",
      "Arithmetic operations shall maintain floating-point precision (Reliability - Accuracy).",
      "System shall continue operation after handling errors (Reliability - Recovery).",
      "Menu options shall be clearly labeled and numbered (Usability - Interface).",
      "System shall provide immediate feedback for all user actions (Usability - Feedback).",
      "Error messages shall be clear and informative (Usability - Error Messages).",
      "Users shall be able to return to main menu after each operation (Usability - Navigation).",
      "Application shall follow object-oriented design principles (Maintainability - Code Structure).",
      "Business logic shall be separated from user interface (Maintainability - Modularity).",
      "Code shall include appropriate comments and documentation (Maintainability - Documentation)."
    ],
    "constraints": [
      "The application is limited to basic arithmetic operations.",
      "There is no support for complex mathematical functions.",
      "The system is a single-user application (no concurrent usage).",
      "There is no data persistence between application sessions.",
      "The application is limited to floating-point number precision.",
      "The Calculator Application is a standalone console application that operates independently without external dependencies or network connectivity requirements.",
      "The application must be cross-platform (Windows, macOS, Linux).",
      "The application must run in a Python 3.x environment.",
      "The interface must be a command-line terminal/console."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "association",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "control"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        },
        {
          "order": 3,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select '1' (Addition)"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter first number:\")"
        },
        {
          "order": 5,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter num1"
        },
        {
          "order": 6,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput(\"Enter second number:\")"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter num2"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(num1, num2)"
        },
        {
          "order": 9,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return sum_result"
        },
        {
          "order": 10,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 11,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return current_result_state"
        },
        {
          "order": 12,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "display \"num1 + num2 = sum_result\""
        },
        {
          "order": 13,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "EU"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC_ADD"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC_SUB"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC_MUL"
          },
          {
            "name": "Perform Division",
            "alias": "UC_DIV"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC_CLR"
          },
          {
            "name": "Exit Application",
            "alias": "UC_EXIT"
          }
        ]
      },
      "associations": [
        {
          "from": "EU",
          "to": "UC_ADD"
        },
        {
          "from": "EU",
          "to": "UC_SUB"
        },
        {
          "from": "EU",
          "to": "UC_MUL"
        },
        {
          "from": "EU",
          "to": "UC_DIV"
        },
        {
          "from": "EU",
          "to": "UC_CLR"
        },
        {
          "from": "EU",
          "to": "UC_EXIT"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-aae182fa/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-aae182fa/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
