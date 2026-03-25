export function toSingleFeatureArray(featureValues) {
  return [
    Number(featureValues.amount),
    Number(featureValues.txLast30d),
    Number(featureValues.avgDailyBalance),
    Number(featureValues.isForeign),
  ];
}

export function parseBatchInput(batchText) {
  const lines = batchText
    .split("\n")
    .map((line) => line.trim())
    .filter(Boolean);

  return lines.map((line) => {
    const values = line.split(",").map((part) => Number(part.trim()));

    if (values.length !== 4 || values.some((value) => Number.isNaN(value))) {
      throw new Error(
        `Linea invalida: "${line}". Debe tener 4 numeros separados por coma.`
      );
    }

    return values;
  });
}
