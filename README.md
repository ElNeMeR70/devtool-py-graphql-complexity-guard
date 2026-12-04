# devtool-py-graphql-complexity-guard — GraphQL Query Depth, Alias Amplification & Complexity Limiter

> Parses GraphQL query strings without external libraries to measure nesting depth, field/alias counts, introspection probes, and enforce DoS cost limits.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Parses GraphQL query strings without external libraries to measure nesting depth, field/alias counts, introspection probes, and enforce DoS cost limits.

**AR (حارس استعلامات GraphQL ضد هجمات العمق المتداخل وتضخيم الأسماء المستعارة):** يفحص استعلامات GraphQL لحساب عمق التداخل وكشف هجمات استنزاف الخادم عبر الأسماء المستعارة Aliases.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-graphql-complexity-guard.git
cd devtool-py-graphql-complexity-guard
python core.py "query { viewer { repositories { nodes { name } } } }" --max-depth 4
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-graphql-complexity-guard)
