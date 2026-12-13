/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        canvas: "#0F1115",
        panel: "#171A21",
        "panel-raised": "#1D212B",
        border: "#262B36",
        "border-strong": "#333A48",
        ink: "#E7E9EE",
        muted: "#8A8F9C",
        accent: {
          DEFAULT: "#3ECF8E",
          dim: "#245C41",
        },
        warning: {
          DEFAULT: "#F2A93B",
          dim: "#6B4B18",
        },
        danger: {
          DEFAULT: "#E5484D",
          dim: "#5C2023",
        },
      },
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
        mono: ["JetBrains Mono", "ui-monospace", "monospace"],
      },
      borderRadius: {
        card: "10px",
      },
    },
  },
  plugins: [],
};
