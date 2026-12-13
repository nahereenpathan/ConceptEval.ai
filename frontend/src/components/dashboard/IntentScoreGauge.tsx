interface IntentScoreGaugeProps {
  score: number;
}

function scoreColor(score: number): string {
  if (score >= 80) return "#3ECF8E";
  if (score >= 50) return "#F2A93B";
  return "#E5484D";
}

export default function IntentScoreGauge({ score }: IntentScoreGaugeProps) {
  const color = scoreColor(score);
  const background = `conic-gradient(${color} ${score * 3.6}deg, #262B36 0deg)`;

  return (
    <div className="flex items-center gap-4">
      <div
        className="relative flex h-20 w-20 shrink-0 items-center justify-center rounded-full"
        style={{ background }}
      >
        <div className="flex h-16 w-16 items-center justify-center rounded-full bg-panel">
          <span className="font-mono text-lg font-medium" style={{ color }}>
            {score}
          </span>
        </div>
      </div>
      <div>
        <p className="text-sm font-medium text-ink">Intent alignment</p>
        <p className="text-xs text-muted">How well the code matches the stated goal and constraints</p>
      </div>
    </div>
  );
}
