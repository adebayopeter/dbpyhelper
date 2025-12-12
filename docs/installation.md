# Installation Guide

## Requirements

- Python 3.9 or higher
- pip package manager

## Basic Installation
```bash
pip install dbpyhelper
```

## Installation Options

### With Specific Database Support
```bash
# PostgreSQL
pip install dbpyhelper[postgresql]

# MySQL
pip install dbpyhelper[mysql]

# All databases
pip install dbpyhelper[all-databases]
```

### With Specific LLM Provider
```bash
# OpenAI
pip install dbpyhelper[openai]

# Anthropic (Claude)
pip install dbpyhelper[anthropic]

# Google (Gemini)
pip install dbpyhelper[google]

# All LLM providers
pip install dbpyhelper[all-llm]
```

### Full Installation
```bash
# Everything
pip install dbpyhelper[full]
```

### Development Installation
```bash
# Clone repository
git clone https://github.com/yourusername/dbpyhelper.git
cd dbpyhelper

# Install in editable mode with dev dependencies
pip install -e ".[dev]"
```

## Verifying Installation
```bash
# Check version
dbpy --version

# Or in Python
python -c "import dbpyhelper; print(dbpyhelper.__version__)"
```

## Configuration

Create a `.env` file in your project root:
```bash
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/dbname

# LLM Provider (choose one)
OPENAI_API_KEY=sk-your-key-here
# or
ANTHROPIC_API_KEY=sk-ant-your-key-here
# or
GOOGLE_API_KEY=your-key-here

# Default provider
LLM_PROVIDER=openai
```

## Troubleshooting

### PostgreSQL Installation Issues

On Linux:
```bash
sudo apt-get install libpq-dev
pip install psycopg2-binary
```

On macOS:
```bash
brew install postgresql
pip install psycopg2-binary
```

### MySQL Installation Issues

On Linux:
```bash
sudo apt-get install libmysqlclient-dev
pip install pymysql
```

### Permission Errors

Use a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install dbpyhelper
```

## Next Steps

- [Quick Start Guide](quickstart.md)
- [API Reference](api_reference.md)
- [Examples](../examples/)
