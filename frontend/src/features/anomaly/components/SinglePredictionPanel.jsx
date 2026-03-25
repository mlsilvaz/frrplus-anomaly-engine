import { FEATURE_FIELDS } from "../config";

function SinglePredictionResult({ result }) {
  if (!result) {
    return null;
  }

  return (
    <div
      className={`result-card ${
        result.is_outlier ? "result-card-alert" : "result-card-ok"
      }`}
    >
      <strong>
        Resultado: {result.is_outlier ? "OUTLIER (sospechoso)" : "Normal"}
      </strong>
      <div>raw_label: {result.raw_label}</div>
    </div>
  );
}

export function SinglePredictionPanel({
  featureValues,
  error,
  loading,
  result,
  onChange,
  onSubmit,
}) {
  return (
    <section className="panel">
      <h2>Prediccion individual (/predict)</h2>
      <p className="panel-description">
        Ingresa un registro con 4 features:{" "}
        <code>amount, transactions_last_30d, avg_daily_balance, is_foreign</code>.
      </p>

      <div className="form-grid">
        {FEATURE_FIELDS.map(({ key, label }) => (
          <div key={key} className="field-group">
            <label htmlFor={key}>{label}</label>
            <input
              id={key}
              type="number"
              value={featureValues[key]}
              onChange={(event) => onChange(key, event.target.value)}
            />
          </div>
        ))}
      </div>

      <button className="action-button" onClick={onSubmit} disabled={loading}>
        {loading ? "Calculando..." : "Evaluar registro"}
      </button>

      {error && <p className="error-message">Error: {error}</p>}
      <SinglePredictionResult result={result} />
    </section>
  );
}
