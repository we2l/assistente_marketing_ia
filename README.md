# Assistente de Marketing IA

Monorepo com assistente de marketing baseado em IA para geração de conteúdo adaptado a diferentes públicos, canais e objetivos.

## Estrutura

```
├── api/        # Python (FastAPI + LangChain) — gerenciado com UV
├── front/      # Vue.js 3 (Vite)
└── docker-compose.yml
```

## Requisitos

- Docker e Docker Compose

## Como rodar

```bash
docker compose up --build
```

- API: http://localhost:7600
- Front: http://localhost:7601
