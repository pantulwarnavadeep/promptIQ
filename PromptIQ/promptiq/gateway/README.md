# Gateway (phase 3)

Route company AI traffic through LiteLLM Proxy. It reports real token counts, cost and
latency per call, which is what RQ4/E5 (cost per successful task) needs.

```bash
pip install 'litellm[proxy]'
litellm --config gateway/litellm_config.yaml --port 4000
```

A success callback posts each interaction to `POST /api/v1/evaluate` with `usage` filled in.
