# Multi-Agent Digest

A modular, Dockerized multi-agent project that turns raw input files into a ranked markdown digest.

## Architecture

```
multi-agent-digest/
├── agents/
│   ├── 01-ingestor/
│   │   ├── app.py
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   ├── 02-summarizer/
│   │   ├── app.py
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   ├── 03-prioritizer/
│   │   ├── app.py
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   └── 04-formatter/
│       ├── app.py
│       ├── Dockerfile
│       └── requirements.txt
├── data/
│   └── input/
├── output/
├── tests/
├── .env
├── .gitignore
├── docker-compose.yml
└── README.md
```

## Agent Responsibilities

- `ingestor`: Reads files from `data/input` and writes `data/ingested.json`.
- `summarizer`: Summarizes ingested docs and writes `data/summarized.json`.
- `prioritizer`: Scores summaries and writes `data/prioritized.json`.
- `formatter`: Builds final markdown digest at `output/digest.md`.

## Run With Docker Compose

1. Put raw text files in `data/input/`.
2. Build and start services:
   ```bash
   docker compose up --build -d
   ```
3. Trigger pipeline steps in order:
   ```bash
   curl -X POST http://localhost:8001/run
   curl -X POST http://localhost:8002/run
   curl -X POST http://localhost:8003/run
   curl -X POST http://localhost:8004/run
   ```
4. Open `output/digest.md`.

## Health Endpoints

- `http://localhost:8001/health`
- `http://localhost:8002/health`
- `http://localhost:8003/health`
- `http://localhost:8004/health`

## Run Tests

From repository root:

```bash
python -m pip install -r tests/requirements.txt
pytest
```
