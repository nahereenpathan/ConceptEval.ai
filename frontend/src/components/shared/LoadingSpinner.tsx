interface LoadingSpinnerProps {
  label?: string;
}

export default function LoadingSpinner({ label = "Analyzing" }: LoadingSpinnerProps) {
  return (
    <div className="flex items-center gap-3 text-sm text-muted">
      <span className="h-3.5 w-3.5 animate-spin rounded-full border-2 border-border-strong border-t-accent" />
      <span className="font-mono">{label}…</span>
    </div>
  );
}
