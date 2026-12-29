# Protección de sesión y tokens en `notebooklm-mcp`

- Prohibido versionar o escribir archivos dentro de `.auth/` o exponer el contenido de `NLM_MCP_TOKENS_FILE`.
- Nunca imprimas cookies, encabezados Bearer ni tokens maestros en logs, excepciones o pruebas.
- Valida cambios sobre `stdio` y HTTP Bearer manteniendo compatibilidad con `uv run`.
