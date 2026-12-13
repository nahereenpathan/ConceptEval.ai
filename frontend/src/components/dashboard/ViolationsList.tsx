import type { ConstraintViolation } from "../../types/review";

interface ViolationsListProps {
  violations: ConstraintViolation[];
}

const SEVERITY_STYLES: Record<string, string> = {
  critical: "border-danger/40 bg-danger/10 text-danger",
  major: "border-warning/40 bg-warning/10 text-warning",
  minor: "border-border-strong bg-panel-raised text-muted",
};

export default function ViolationsList({ violations }: ViolationsListProps) {
  const flagged = violations.filter((v) => v.violated);

  return (
    <div className="rounded-card border border-border bg-panel p-4">
      <h3 className="text-sm font-medium text-ink">Constraint check</h3>

      {flagged.length === 0 ? (
        <p className="mt-3 text-sm text-accent">All stated constraints are satisfied.</p>
      ) : (
        <ul className="mt-3 flex flex-col gap-2">
          {flagged.map((violation) => (
            <li
              key={violation.constraint}
              className={`rounded-card border p-3 ${SEVERITY_STYLES[violation.severity ?? "minor"]}`}
            >
              <div className="flex items-center justify-between gap-2">
                <p className="text-sm font-medium">{violation.constraint}</p>
                {violation.severity && (
                  <span className="font-mono text-[10px] uppercase tracking-wide">{violation.severity}</span>
                )}
              </div>
              <p className="mt-1 text-xs text-muted">{violation.explanation}</p>
              {violation.line_reference !== null && (
                <p className="mt-1 font-mono text-[10px] text-muted">line {violation.line_reference}</p>
              )}
            </li>
          ))}
        </ul>
      )}

      {violations.length > flagged.length && (
        <p className="mt-3 text-xs text-muted">
          {violations.length - flagged.length} other constraint(s) checked and satisfied.
        </p>
      )}
    </div>
  );
}
