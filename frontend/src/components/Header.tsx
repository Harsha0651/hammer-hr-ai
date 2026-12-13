import { Moon, Sun, Trash2 } from "lucide-react";
import hammerLogo from "../assets/hammer-logo.svg";

interface HeaderProps {
  onClear: () => void;
  loading: boolean;
  theme: "dark" | "light";
  onToggleTheme: () => void;
}

export default function Header({
  onClear,
  loading,
  theme,
  onToggleTheme,
}: HeaderProps) {
  return (
    <header className="header">
      <div className="brand">
        <img
          src={hammerLogo}
          className="brand-logo"
          alt="Hammer AI logo"
        />

        <div>
          <h1>Hammer AI</h1>
          <p>Global HR Policy Assistant</p>
        </div>
      </div>

      <div className="header-actions">
        <button
          className="theme-button"
          onClick={onToggleTheme}
          aria-label="Toggle colour theme"
        >
          {theme === "dark"
            ? <Sun size={20} />
            : <Moon size={20} />}
        </button>

        <button
          className="clear-button"
          onClick={onClear}
          disabled={loading}
        >
          <Trash2 size={17} />
          Clear chat
        </button>
      </div>
    </header>
  );
}