import React, { useState } from "react";

function CommandInput({ onSubmit }) {
  const [command, setCommand] = useState("");
  const [file, setFile] = useState(null);

  return (
    <div className="card">
      <input
        type="text"
        placeholder="Enter your command..."
        value={command}
        onChange={(e) => setCommand(e.target.value)}
      />

      <input
        type="file"
        accept=".csv"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button onClick={() => onSubmit(command, file)}>
        Run Agent
      </button>
    </div>
  );
}

export default CommandInput;