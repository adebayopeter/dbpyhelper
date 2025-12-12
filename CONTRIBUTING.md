# Contributing to DBPyHelper

First off, thank you for considering contributing to DBPyHelper! It's people like you that make DBPyHelper such a great tool.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

* **Use a clear and descriptive title**
* **Describe the exact steps which reproduce the problem**
* **Provide specific examples to demonstrate the steps**
* **Describe the behavior you observed after following the steps**
* **Explain which behavior you expected to see instead and why**
* **Include screenshots and animated GIFs if possible**

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

* **Use a clear and descriptive title**
* **Provide a step-by-step description of the suggested enhancement**
* **Provide specific examples to demonstrate the steps**
* **Describe the current behavior and explain which behavior you expected to see instead**
* **Explain why this enhancement would be useful**

### Pull Requests

* Fill in the required template
* Do not include issue numbers in the PR title
* Follow the Python style guide (PEP 8)
* Include thoughtfully-worded, well-structured tests
* Document new code
* End all files with a newline

## Development Setup
```bash
# Clone your fork
git clone https://github.com/adebayopeter/dbpyhelper.git
cd dbpyhelper

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

## Running Tests
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_llm_factory.py

# Run with coverage
pytest --cov=dbpyhelper --cov-report=html

# Run only unit tests
pytest -m unit

# Run only integration tests
pytest -m integration
```

## Code Style

We use:
* **Black** for code formatting
* **isort** for import sorting
* **flake8** for linting
* **mypy** for type checking
```bash
# Format code
black .
isort .

# Check linting
flake8 .

# Type check
mypy dbpyhelper
```

## Commit Messages

* Use the present tense ("Add feature" not "Added feature")
* Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
* Limit the first line to 72 characters or less
* Reference issues and pull requests liberally after the first line

## Project Structure
```
dbpyhelper/
├── dbpyhelper/          # Main package
│   ├── ai/              # LLM integrations
│   ├── analysis/        # Database analysis
│   ├── migration/       # Migration system
│   ├── query/           # Query features
│   └── ...
├── tests/               # Test suite
├── docs/                # Documentation
└── examples/            # Usage examples
```

## Adding a New LLM Provider

1. Create a new file in `dbpyhelper/ai/`
2. Inherit from `BaseLLMClient`
3. Implement required methods
4. Register in `LLMFactory`
5. Add tests
6. Update documentation

Example:
```python
from dbpyhelper.ai.base import BaseLLMClient

class MyLLMClient(BaseLLMClient):
    def complete(self, messages, **kwargs):
        # Implementation
        pass
    
    @staticmethod
    def supports_json_mode(self):
        return True
    
    @staticmethod
    def get_model_info(self):
        return {...}
```

## Questions?

Feel free to open an issue or reach out to the maintainers.

Thank you for contributing! 🎉
