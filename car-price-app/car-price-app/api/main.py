import logging
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from .schemas import PredictRequest, PredictResponse
from .service import PriceService

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("car-api")
state: dict = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    state["svc"] = PriceService()  # load once at startup
    log.info("model loaded")
    yield


app = FastAPI(title="Used Car Price Estimator", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


@app.get("/health")
def health():
    return {"status": "ready" if "svc" in state else "starting"}


@app.get("/options")
def options():
    return state["svc"].options()


@app.post("/predict", response_model=PredictResponse)
def predict(req: PredictRequest):
    svc = state["svc"]
    if req.model not in svc.cars:
        raise HTTPException(422, f"Unknown car '{req.model}'. Pick one from /options.")
    try:
        out = svc.predict(req.model, req.year, req.km, req.fuel)
        log.info("predict %s %s -> %s PKR", req.model, req.year, out["estimate_pkr"])
        return out
    except Exception:
        log.exception("prediction failed")
        raise HTTPException(500, "Something went wrong on our side. Please try again.")


UI = Path(__file__).resolve().parent.parent / "ui"
app.mount("/", StaticFiles(directory=UI, html=True), name="ui")
