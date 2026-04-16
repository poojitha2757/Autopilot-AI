import React from "react";

function WorkflowGraph({ plan }) {
  return (
    <div className="card">
      <h3>Workflow</h3>
      <div className="workflow">
        {plan.map((step, index) => (
          <span key={index}>
            {step}
            {index < plan.length - 1 && " → "}
          </span>
        ))}
      </div>
    </div>
  );
}

export default WorkflowGraph;