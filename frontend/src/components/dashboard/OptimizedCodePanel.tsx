import { useState } from "react";

import type { OptimizedCodeSuggestion } from "../../types/review";
import Button from "../shared/Button";

interface OptimizedCodePanelProps {
  suggestion: OptimizedCodeSuggestion | null;
}

export default function OptimizedCodePanel({ suggestion }: OptimizedCodePanelProps) {
  const [copied, setCopied] = useState(false);

  if (!suggestion) {
    return (
      <div className="rounded-card border border-border bg-panel p-4">
        <h3 className="text-sm font-medium text-ink">Optimized version</h3>
        <p className="mt-2 text-sm text-muted">No changes suggested - the submitted code already looks solid.</p>
      </div>
    );
  }

  const handleCopy = async () => {
    await navigator.clipboard.writeText(suggestion.code);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  };

  return (
    <div className="rounded-card border border-border bg-panel p-4">
      <div className="flex items-center justify-between">
        <h3 className="text-sm font-medium text-ink">Optimized version</h3>
        <Button variant="secondary" onClick={handleCopy}>
          {copied ? "Copied" : "Copy code"}
        </Button>
      </div>
      <p className="mt-2 text-sm text-muted">{suggestion.explanation_of_changes}</p>
      <pre className="mt-3 max-h-80 overflow-auto rounded-card border border-border-strong bg-canvas p-3 font-mono text-xs text-ink">
        <code>{suggestion.code}</code>
      </pre>
      {!suggestion.still_respects_constraints && (
        <p className="mt-2 text-xs text-warning">
          Note: this optimization may not fully respect every original constraint - review before using.
        </p>
      )}
    </div>
  );
}
