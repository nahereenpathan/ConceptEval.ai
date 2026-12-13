import type { ASTFindings, CorrectnessReport } from "../../types/review";

interface CorrectnessSummaryProps {
  correctness: CorrectnessReport;
  astFindings: ASTFindings | null;
}

function StatusPill({ ok, label }: { ok: boolean; label: string }) {
  return (
    <span
      className={`inline-flex items-center gap-1.5 rounded-card border px-2.5 py-1 text-xs font-mono ${
        ok ? "border-accent/40 bg-accent/10 text-accent" : "border-danger/40 bg-danger/10 text-danger"
      }`}
    >
      <span className="h-1.5 w-1.5 rounded-full bg-current" />
      {label}
    </span>
  );
}

export default function CorrectnessSummary({ correctness, astFindings }: CorrectnessSummaryProps) {
  return (
    <div className="rounded-card border border-border bg-panel p-4">
      <h3 className="text-sm font-medium text-ink">Correctness</h3>
      <div className="mt-3 flex flex-wrap gap-2">
        <StatusPill ok={correctness.is_functionally_correct} label="functionally correct" />
        <StatusPill ok={correctness.passes_stated_goal} label="meets stated goal" />
      </div>
      <p className="mt-3 text-sm text-muted">{correctness.reasoning}</p>

      {correctness.edge_cases_missed.length > 0 && (
        <div className="mt-3">
          <p className="text-xs font-medium text-warning">Edge cases missed</p>
          <ul className="mt-1 list-inside list-disc text-xs text-muted">
            {correctness.edge_cases_missed.map((edgeCase) => (
              <li key={edgeCase}>{edgeCase}</li>
            ))}
          </ul>
        </div>
      )}

      {astFindings && (
        <div className="mt-4 flex items-center gap-1.5 border-t border-border pt-3 text-xs text-muted">
          <span className="rounded border border-border-strong px-1.5 py-0.5 font-mono text-[10px] text-accent">
            verified by static analysis
          </span>
          <span>
            {astFindings.uses_loops ? "loops" : "no loops"} · {astFindings.uses_recursion ? "recursion" : "no recursion"} ·
            max nesting {astFindings.max_loop_nesting_depth}
          </span>
        </div>
      )}
    </div>
  );
}
