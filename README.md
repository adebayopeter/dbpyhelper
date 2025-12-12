# DBPyHelper 🐍🗄️

> Your AI-powered database assistant for Python

[![PyPI version](https://badge.fury.io/py/dbpyhelper.svg)](https://badge.fury.io/py/dbpyhelper)
[![Python versions](https://img.shields.io/pypi/pyversions/dbpyhelper.svg)](https://pypi.org/project/dbpyhelper/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://github.com/adebayopeter/dbpyhelper/workflows/Tests/badge.svg)](https://github.com/adebayopeter/dbpyhelper/actions)
[![codecov](https://codecov.io/gh/adebayopeter/dbpyhelper/branch/main/graph/badge.svg)](https://codecov.io/gh/adebayopeter/dbpyhelper)

DBPyHelper is an intelligent database toolkit that uses AI to help you analyze, optimize, migrate, and monitor your databases. Think of it as having a senior DBA as your coding assistant.

## ✨ Features

- 🔍 **Intelligent Analysis** - AI-powered database optimization recommendations
- 🔄 **Smart Migrations** - Auto-generate safe migration scripts with rollbacks
- 💬 **Natural Language Queries** - Ask questions in plain English, get SQL
- ⚡ **Query Optimization** - Automatically improve slow queries
- 📚 **Auto Documentation** - Generate beautiful database documentation
- 🏥 **Health Monitoring** - Continuous database health checks
- 🎯 **Index Advisor** - Smart index recommendations
- 🔒 **Safe & Tested** - All migrations tested in sandbox first
- 🤖 **Multi-LLM Support** - Works with OpenAI, Anthropic, Google, or local models

## 🚀 Quick Start

### Installation
```bash
# Basic installation
pip install dbpyhelper

# With specific database support
pip install dbpyhelper[postgresql]
pip install dbpyhelper[mysql]

# With specific LLM provider
pip install dbpyhelper[openai]
pip install dbpyhelper[anthropic]

# Full installation (everything)
pip install dbpyhelper[full]
```

### Basic Usage
```python
from dbpyhelper import DBPyHelper

# Initialize with your preferred LLM
helper = DBPyHelper(
    database_url="postgresql://localhost/mydb",
    llm_provider="openai",  # or "anthropic", "google", "ollama"
    llm_api_key="your-api-key"
)

# Analyze your database
issues = helper.analyze()
print(f"Found {len(issues)} optimization opportunities")

# Natural language to SQL
sql = helper.ask("Show me users who signed up yesterday")
print(sql)

# Generate and apply migrations
migration = helper.create_migration(issues[0])
helper.test_migration(migration)
helper.apply_migration(migration)
```

### CLI Usage
```bash
# Initialize
dbpy init --database-url postgresql://localhost/mydb

# Analyze
dbpy analyze schema
dbpy analyze indexes

# Natural language queries
dbpy query ask "Get all active users from last month"

# Generate migrations
dbpy migrate create 
dbpy migrate apply 

# Check health
dbpy monitor health
```

## 🗄️ Supported Databases

- ✅ PostgreSQL
- ✅ MySQL / MariaDB
- ✅ SQLite
- ✅ Microsoft SQL Server
- ✅ Oracle

## 🤖 Supported LLM Providers

- ✅ **OpenAI** (GPT-4, GPT-4o, GPT-3.5)
- ✅ **Anthropic** (Claude Sonnet, Claude Opus)
- ✅ **Google** (Gemini Pro)
- ✅ **Ollama** (Local models: Llama 2, Mistral, etc.)

## 📚 Documentation

Full documentation: [https://dbpyhelper.readthedocs.io](https://dbpyhelper.readthedocs.io)

- [Installation Guide](docs/installation.md)
- [Quick Start](docs/quickstart.md)
- [API Reference](docs/api_reference.md)
- [Examples](examples/)

## 🛠️ Development
```bash
# Clone repository
git clone https://github.com/yourusername/dbpyhelper.git
cd dbpyhelper

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest

# Run linting
black .
flake8 .
mypy dbpyhelper

# Run pre-commit hooks
pre-commit install
pre-commit run --all-files
```
## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

Built with:
- OpenAI, Anthropic, Google AI
- SQLAlchemy
- Click
- Rich

## 📬 Support

- 🐛 [Report Issues](https://github.com/adebayopeter/dbpyhelper/issues)
- 💬 [Discussions](https://github.com/adebayopeter/dbpyhelper/discussions)
- 📧 [Email](mailto:pekunmi@live.com)

---

Made with ❤️ for Python developers who love databases
