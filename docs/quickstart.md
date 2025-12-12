# Quick Start Guide

Get started with DBPyHelper in 5 minutes!

## 1. Installation
```bash
pip install dbpyhelper[openai,postgresql]
```

## 2. Set Up Environment

Create `.env` file:
```bash
DATABASE_URL=postgresql://localhost/mydb
OPENAI_API_KEY=sk-your-key-here
```

## 3. First Analysis
```python
from dbpyhelper import DBPyHelper

# Connect
helper = DBPyHelper(
    database_url="postgresql://localhost/mydb"
)

# Analyze
issues = helper.analyze()

# Print results
for issue in issues[:5]:
    print(f"- {issue['title']}")
    print(f"  Impact: {issue['impact_score']:.2f}")
    print(f"  Recommendation: {issue['recommendation']}\n")
```

## 4. Natural Language Queries
```python
# Ask in plain English
sql = helper.ask("Show me all users who signed up last week")
print(sql)

# Execute the query
results = helper.execute(sql)
print(results)
```

## 5. Generate Migration
```python
# Get top issue
top_issue = issues[0]

# Generate migration
migration = helper.create_migration(top_issue)

# Test it first
test_result = helper.test_migration(migration)

if test_result['success']:
    # Apply to production
    helper.apply_migration(migration)
```

## 6. Using the CLI
```bash
# Initialize
dbpy init --database-url postgresql://localhost/mydb

# Analyze
dbpy analyze schema

# Ask questions
dbpy query ask "Get all active users"

# Check health
dbpy monitor health
```

## Next Steps

- Explore [Examples](../examples/)
- Read [API Reference](api_reference.md)
- Learn about [Migration System](features/migrations.md)

