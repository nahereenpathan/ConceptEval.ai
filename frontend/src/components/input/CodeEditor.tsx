import { cpp } from "@codemirror/lang-cpp";
import { java } from "@codemirror/lang-java";
import { python } from "@codemirror/lang-python";
import CodeMirror from "@uiw/react-codemirror";

import type { Language } from "../../types/review";

interface CodeEditorProps {
  value: string;
  language: Language;
  onChange: (value: string) => void;
}

const LANGUAGE_EXTENSIONS = {
  python: python(),
  cpp: cpp(),
  java: java(),
};

export default function CodeEditor({ value, language, onChange }: CodeEditorProps) {
  return (
    <div className="flex flex-col gap-2">
      <label className="text-sm font-medium text-ink">Source code</label>
      <div className="overflow-hidden rounded-card border border-border">
        <CodeMirror
          value={value}
          height="360px"
          theme="dark"
          extensions={[LANGUAGE_EXTENSIONS[language]]}
          onChange={onChange}
          className="font-mono text-sm"
        />
      </div>
    </div>
  );
}
