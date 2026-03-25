export const API_BASE =
  import.meta.env.VITE_API_BASE ?? "http://127.0.0.1:8000";

export const DEFAULT_SINGLE_FEATURES = {
  amount: 1000,
  txLast30d: 5,
  avgDailyBalance: 1500,
  isForeign: 0,
};

export const DEFAULT_BATCH_TEXT = `1000,5,1500,0
1200,4,1300,0
30000,1,5000,1
800,6,1200,0`;

export const FEATURE_FIELDS = [
  { key: "amount", label: "Monto (amount)" },
  { key: "txLast30d", label: "Transacciones ultimos 30 dias" },
  { key: "avgDailyBalance", label: "Saldo promedio diario" },
  { key: "isForeign", label: "Es extranjero (0 = NO, 1 = SI)" },
];
