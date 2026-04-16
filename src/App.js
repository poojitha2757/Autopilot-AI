import React, { useState } from "react";
import CommandInput from "./components/CommandInput";
import ResultPanel from "./components/ResultPanel";
import LogsPanel from "./components/LogsPanel";
import WorkflowGraph from "./components/WorkflowGraph";
import Auth from "./components/Auth";
import "./styles.css";

function App() {
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [result, setResult] = useState(null);
  const [logs, setLogs] = useState([]);
  const [plan, setPlan] = useState([]);

  const runAgent = async (command, file) => {
    const formData = new FormData();
    formData.append("command", command);

    if (file) {
      formData.append("file", file);
    }

    const res = await fetch("http://backend:8000/run-agent", {
      method: "POST",
      body: formData,
    });

    const data = await res.json();

    setResult(data.result);
    setLogs(data.logs);
    setPlan(data.plan);
  };

  // 🔥 SHOW LOGIN FIRST
  if (!isLoggedIn) {
    return <Auth setIsLoggedIn={setIsLoggedIn} />;
  }

  return (
    <div className="container">
      <h1>🚀 AutoPilot AI Agent</h1>

      <CommandInput onSubmit={runAgent} />
      <WorkflowGraph plan={plan} />

      <div className="grid">
        <ResultPanel result={result} />
        <LogsPanel logs={logs} />
      </div>
    </div>
  );
}

export default App;