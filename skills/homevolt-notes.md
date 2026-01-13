# Homevolt local API quick notes

- API is local-only; device must have API enabled by Tibber support.
- Auth: basic auth `admin` / `<password>` for all documented endpoints.
- Base URL: `http://homevolt-<deviceid>.local` or `http://<lan-ip>`; HTTPS supported but often self-signed.
- Core endpoints worth wiring first:
  - `GET /status.json` – device health
  - `GET /ems.json` – real-time battery/solar/grid status
  - `GET /ems_history.json` – historical energy data
  - `GET /params.json` – parameter list; `POST /params.json` with `{k, v}` to set
  - `GET /nodes.json`, `GET /node_data.json`, `GET /node_metrics.json` – node inventory/metrics
  - `GET /ct.json`, `GET /ct_history.json`, `GET /mains_data.json` – electrical measurements
  - `POST /console.json` – send console commands (see CONSOLE_QUICK_REFERENCE.md in docs repo)
  - `GET /logs.json`, `GET /errors.json`, `GET /error_report.json` – diagnostics
  - OTA/file ops: `GET /ota_manifest.json`, `POST /update`, `GET/POST/DELETE /spiffs/{filepath}`
- OpenAPI spec lives at `API_DOCUMENTATION.yaml` in upstream repo; Postman collection at `Tibber_ECU_API.postman_collection.json`.
- Typical curl check: `curl -u admin:<password> http://homevolt-<deviceid>.local/status.json`.
- Prefer read-only endpoints first; writes (params, console) can alter device behavior.
