import { useState } from "react";

import "./App.css";
import { requestBatchPrediction, requestSinglePrediction } from "./features/anomaly/api";
import {
  BatchPredictionPanel,
} from "./features/anomaly/components/BatchPredictionPanel";
import {
  SinglePredictionPanel,
} from "./features/anomaly/components/SinglePredictionPanel";
import {
  DEFAULT_BATCH_TEXT,
  DEFAULT_SINGLE_FEATURES,
} from "./features/anomaly/config";
import { usePredictionRequest } from "./features/anomaly/hooks/usePredictionRequest";
import {
  parseBatchInput,
  toSingleFeatureArray,
} from "./features/anomaly/serializers";

function App() {
  const [singleFeatures, setSingleFeatures] = useState(DEFAULT_SINGLE_FEATURES);
  const [batchText, setBatchText] = useState(DEFAULT_BATCH_TEXT);

  const singlePrediction = usePredictionRequest();
  const batchPrediction = usePredictionRequest();

  const handleSingleFieldChange = (field, value) => {
    setSingleFeatures((prev) => ({
      ...prev,
      [field]: value,
    }));
  };

  const submitSinglePrediction = async () => {
    const features = toSingleFeatureArray(singleFeatures);
    await singlePrediction.runRequest(() => requestSinglePrediction(features));
  };

  const submitBatchPrediction = async () => {
    await batchPrediction.runRequest(() =>
      requestBatchPrediction(parseBatchInput(batchText))
    );
  };

  return (
    <div className="app-shell">
      <header className="page-header">
        <h1>FRR Plus - Demo Motor de Outliers</h1>
        <p>
          Frontend de prueba para consumir los endpoints <code>/predict</code> y{" "}
          <code>/predict-batch</code> del servicio FastAPI.
        </p>
      </header>

      <main className="panel-stack">
        <SinglePredictionPanel
          featureValues={singleFeatures}
          error={singlePrediction.error}
          loading={singlePrediction.loading}
          result={singlePrediction.result}
          onChange={handleSingleFieldChange}
          onSubmit={submitSinglePrediction}
        />

        <BatchPredictionPanel
          batchText={batchText}
          error={batchPrediction.error}
          loading={batchPrediction.loading}
          result={batchPrediction.result}
          onChange={setBatchText}
          onSubmit={submitBatchPrediction}
        />
      </main>
    </div>
  );
}

export default App;
