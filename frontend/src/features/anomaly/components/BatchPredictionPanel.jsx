function BatchResultsTable({ result }) {
  if (!result) {
    return null;
  }

  return (
    <div className="batch-results">
      <div className="batch-count">
        Registros evaluados: <strong>{result.count}</strong>
      </div>

      <table className="results-table">
        <thead>
          <tr>
            <th>#</th>
            <th>Features</th>
            <th>is_outlier</th>
            <th>raw_label</th>
          </tr>
        </thead>
        <tbody>
          {result.results.map((item) => (
            <tr
              key={item.index}
              className={item.is_outlier ? "results-row-alert" : ""}
            >
              <td>{item.index}</td>
              <td className="results-features">[{item.features.join(", ")}]</td>
              <td>{item.is_outlier ? "True" : "False"}</td>
              <td>{item.raw_label}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export function BatchPredictionPanel({
  batchText,
  error,
  loading,
  result,
  onChange,
  onSubmit,
}) {
  return (
    <section className="panel">
      <h2>Prediccion por lote (/predict-batch)</h2>
      <p className="panel-description">
        Cada linea representa un registro, con 4 valores separados por coma:
        <br />
        <code>amount, transactions_last_30d, avg_daily_balance, is_foreign</code>
      </p>

      <textarea
        className="batch-textarea"
        value={batchText}
        onChange={(event) => onChange(event.target.value)}
        rows={6}
      />

      <button className="action-button" onClick={onSubmit} disabled={loading}>
        {loading ? "Calculando..." : "Evaluar lote"}
      </button>

      {error && <p className="error-message">Error: {error}</p>}
      <BatchResultsTable result={result} />
    </section>
  );
}
