# Employee API

A simple Python REST API for employee management.

## Structure

```
employee-api/
├── auth/
│   └── token_validator.py   # JWT token validation
├── api/
│   └── user_service.py      # User CRUD operations  
├── utils/
│   └── config.py            # Application configuration
├── tests/
│   └── test_suite.py        # Test suite (6/10 passing)
└── main.py                  # Application entry point
```

## Setup

```bash
pip install pytest
python main.py
```

## Running Tests

```bash
pytest tests/ -v
```

## Known Issues

This codebase has several known issues that need fixing:
- Token validation does not handle None input
- Token expiry logic not implemented
- Secret keys hardcoded in source code
- SQL injection vulnerability in user lookup
- Weak password hashing (MD5)
- Debug mode hardcoded to True
