import type { Language } from "../../types/review";

interface LanguageSelectorProps {
  value: Language;
  onChange: (value: Language) => void;
}

const LANGUAGES: { value: Language; label: string }[] = [
  { value: "python", label: "Python" },
  { value: "cpp", label: "C++" },
  { value: "java", label: "Java" },
];

export default function LanguageSelector({ value, onChange }: LanguageSelectorProps) {
  return (
    <div className="flex items-center gap-2">
      {LANGUAGES.map((lang) => (
        <button
          key={lang.value}
          type="button"
          onClick={() => onChange(lang.value)}
          className={`rounded-card border px-3 py-1.5 text-xs font-mono transition-colors ${
            value === lang.value
              ? "border-accent bg-accent/10 text-accent"
              : "border-border text-muted hover:border-border-strong hover:text-ink"
          }`}
        >
          {lang.label}
        </button>
      ))}
    </div>
  );
}
