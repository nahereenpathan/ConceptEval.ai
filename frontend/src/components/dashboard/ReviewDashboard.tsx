import type { ReviewReport } from "../../types/review";
import CorrectnessSummary from "./CorrectnessSummary";
import IntentScoreGauge from "./IntentScoreGauge";
import OptimizedCodePanel from "./OptimizedCodePanel";
import ViolationsList from "./ViolationsList";

interface ReviewDashboardProps {
  report: ReviewReport;
}

export default function ReviewDashboard({ report }: ReviewDashboardProps) {
  return (
    <div className="flex flex-col gap-4">
      <div className="rounded-card border border-border bg-panel-raised p-4">
        <IntentScoreGauge score={report.intent_alignment_score} />
        <p className="mt-3 text-sm text-ink">{report.summary}</p>
      </div>

      <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
        <CorrectnessSummary correctness={report.correctness} astFindings={report.ast_findings} />
        <ViolationsList violations={report.constraint_violations} />
      </div>

      {report.complexity_analysis && (
        <div className="rounded-card border border-border bg-panel p-4">
          <h3 className="text-sm font-medium text-ink">Complexity</h3>
          <div className="mt-2 flex gap-6 font-mono text-sm">
            <div>
              <p className="text-xs text-muted">detected</p>
              <p className="text-ink">{report.complexity_analysis.detected_time_complexity ?? "—"}</p>
            </div>
            <div>
              <p className="text-xs text-muted">expected</p>
              <p className="text-ink">{report.complexity_analysis.expected_time_complexity ?? "—"}</p>
            </div>
          </div>
          {report.complexity_analysis.exceeds_expected && (
            <p className="mt-2 text-xs text-warning">Exceeds the complexity implied by the problem statement.</p>
          )}
        </div>
      )}

      <OptimizedCodePanel suggestion={report.optimized_code} />
    </div>
  );
}
