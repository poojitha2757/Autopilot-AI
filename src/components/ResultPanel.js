import React from "react";

function ResultPanel({ result }) {

  const formatResult = () => {
    if (!result) return "No result yet";

    // If result is object → convert to readable text
    if (typeof result === "object") {
      return Object.entries(result)
        .map(([key, value]) => `${key}: ${value}`)
        .join("\n");
    }

    // If string → return directly
    return result;
  };

  return (
    <div className="card">
      <h3>Result</h3>
      <pre style={{ whiteSpace: "pre-wrap" }}>
        {formatResult()}
      </pre>
    </div>
  );
}

export default ResultPanel;