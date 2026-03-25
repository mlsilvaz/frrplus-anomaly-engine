from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from ml.inference import predict_outlier, predict_outliers
from service.prediction_service import (
    build_batch_prediction_result,
    build_prediction_result,
)
from service.schemas import BatchInput, TransactionInput
from service.settings import ALLOWED_ORIGINS, APP_TITLE, APP_VERSION


def create_app() -> FastAPI:
    application = FastAPI(title=APP_TITLE, version=APP_VERSION)
    application.add_middleware(
        CORSMiddleware,
        allow_origins=ALLOWED_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    return application


app = create_app()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(transaction: TransactionInput):
    raw_label = predict_outlier(transaction.features)
    return build_prediction_result(raw_label)


@app.post("/predict-batch")
def predict_batch(batch: BatchInput):
    raw_labels = predict_outliers(batch.items)
    return build_batch_prediction_result(batch.items, raw_labels)
