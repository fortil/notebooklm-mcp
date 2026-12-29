---
name: nlm-rpc-guard
description: Prueba herramientas de notebooklm-mcp en modo stdio y HTTP Bearer protegiendo .auth/, NLM_MCP_TOKENS_FILE y evitando filtrar cookies o tokens en logs.
---

# Guardia RPC y de autenticación en `notebooklm-mcp`

## Pasos
1. Confirma que `.auth/` y `NLM_MCP_TOKENS_FILE` permanezcan ignorados y sin escrituras dentro del repo.
2. Revisa los logs de errores en `src/` para garantizar que nunca incluyan cookies ni tokens Bearer.
3. Ejecuta las pruebas y chequeos disponibles mediante `uv run` sobre la interfaz `stdio` y HTTP Bearer.

## Checklist de verificación
- [ ] Sin escrituras ni cambios rastreados en `.auth/`.
- [ ] Sin fuga de cookies/tokens en logs.
- [ ] Verificación vía `uv run` en verde.
