# Production Scaling Plan

Current Prototype

- React frontend
- FastAPI backend
- Hugging Face model running locally
- JSON history storage

Limitations

- Only one user can efficiently use the local model.
- Data is stored in a local JSON file.
- No authentication.
- No cloud deployment.
- No scalability.

Production Solution

- React frontend hosted on Vercel
- FastAPI backend hosted on Render or AWS
- API Gateway to route requests
- Hugging Face Inference Endpoint or cloud LLM
- PostgreSQL database
- Redis queue for long AI requests
- Background workers for AI inference