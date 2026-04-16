import React from "react";

function LogsPanel({ logs }) {
  return (
    <div className="card">
      <h3>Execution Logs</h3>
      {logs.map((log, index) => (
        <div key={index} className="log">
          <b>{log.step}</b> → {log.message} ({log.status})
        </div>
      ))}
    </div>
  );
}

export default LogsPanel;