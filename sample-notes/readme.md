# Project Setup Notes

## Environment Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Docker Development

Use docker-compose for local development with dependencies:

```bash
docker-compose up -d
```

## Testing

Run the test suite:

```bash
pytest tests/ -v --cov=src
```

## Code Style

- Follow PEP 8
- Use `black` for formatting
- Use `ruff` for linting
- Type hints required for all public functions

## Deployment

Deploy to production via CI/CD pipeline. Merge to `main` triggers automatic deployment.

## Useful Links

- Internal wiki: https://wiki.example.com
- Monitoring dashboard: https://grafana.example.com
- Error tracking: https://sentry.example.com
