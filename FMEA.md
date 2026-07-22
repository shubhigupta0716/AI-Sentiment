# Failure Modes and Effects Analysis (FMEA)

| Failure Mode | Cause | Effect | Mitigation |
|--------------|-------|--------|------------|
| Backend offline | FastAPI server stopped | User cannot analyze sentiment | Display friendly error message and retry button |
| AI model timeout | Slow Hugging Face response | User waits indefinitely | Add loading spinner and request timeout |
| Invalid input | Empty text | No prediction | Validate input before sending request |
| Rate limit exceeded | Too many API requests | Request rejected | Show retry message and limit requests |
| Database unavailable | PostgreSQL down | History cannot be saved | Store temporarily in memory and notify user |
| Corrupted history | Invalid JSON | History page crashes | Validate JSON before reading |
| Prompt injection | Malicious input | Unexpected AI behaviour | Sanitize input and limit length |
| Network failure | Internet disconnected | Request fails | Retry button and clear error message |