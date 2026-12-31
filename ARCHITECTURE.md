# Click Service Architecture

This repository provides a FastAPI HTTP wrapper around the Click CLI library.

## Structure
- \pp.py\: Local FastAPI entrypoint exposing \/\ and \/run/\.
- \pi/index.py\: Serverless entrypoint compatible with Vercel Python runtime.
- \src/click/\: Core Click command-line framework.

## Endpoints
- \GET /\: Service health and status metadata.
- \GET /run/?name=<name>\: Executes a Click CLI greeting command via \CliRunner\.
