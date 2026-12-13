import { useState, useRef } from "react";
import { Globe2, Languages, ShieldCheck } from "lucide-react";

import Header from "./components/Header";
import ChatWindow from "./components/ChatWindow";
import ChatInput from "./components/ChatInput";

import { sendMessage } from "./services/chatApi";

import type {
  Message,
  CountryCode,
  ResponseLanguage,
} from "./types/chat";

import "./styles/chat.css";

export default function App() {

  const [messages, setMessages] =
    useState<Message[]>([]);

  const [country, setCountry] =
    useState<CountryCode | null>(null);

  const [language, setLanguage] =
    useState<ResponseLanguage>("auto");

  const [loading, setLoading] = useState(false);

  const [error, setError] = useState("");

  const [theme, setTheme] =
    useState<"dark" | "light">("dark");

  const requestInProgress = useRef(false);

  async function handleSend(question: string) {

    if (requestInProgress.current) return;

    requestInProgress.current = true;

    const userMessage: Message = {
      id: crypto.randomUUID(),
      role: "user",
      content: question,
      timestamp: new Date().toLocaleTimeString(),
    };

    setMessages((previous) => [
      ...previous,
      userMessage,
    ]);

    setLoading(true);
    setError("");

    try {
      const response = await sendMessage({
        question,
        country,
        response_language: language,
      });

      const assistantMessage: Message = {
        id: crypto.randomUUID(),
        role: "assistant",
        content: response.answer,
        timestamp: new Date().toLocaleTimeString(),
      };

      setMessages((previous) => [
        ...previous,
        assistantMessage,
      ]);

    } catch (error) {
      console.error(error);

      setError(
        "Unable to connect to Hammer AI. " +
        "Please check the backend and try again."
      );

    } finally {
      setLoading(false);
      requestInProgress.current = false;
    }
  }

  function clearChat() {
    setMessages([]);
    setError("");
  }

  return (
    <div
      className="app-container"
      data-theme={theme}
    >

      <Header
        onClear={clearChat}
        loading={loading}
        theme={theme}
        onToggleTheme={() =>
          setTheme((previous) =>
            previous === "dark" ? "light" : "dark"
          )
        }
      />

      <section className="configuration">

        <div className="select-group">
          <label htmlFor="country">
            <Globe2 size={16} />
            Employment country
          </label>

          <select
            id="country"
            value={country ?? ""}
            disabled={loading}
            onChange={(event) => {
              const value = event.target.value;
              setCountry(
                value ? (value as CountryCode) : null
              );
            }}
          >
            <option value="">Select country</option>
            <option value="GB">🇬🇧 United Kingdom</option>
            <option value="CA">🇨🇦 Canada</option>
            <option value="DK">🇩🇰 Denmark</option>
            <option value="SE">🇸🇪 Sweden</option>
            <option value="PL">🇵🇱 Poland</option>
          </select>
        </div>

        <div className="select-group">
          <label htmlFor="language">
            <Languages size={16} />
            Response language
          </label>

          <select
            id="language"
            value={language}
            disabled={loading}
            onChange={(event) =>
              setLanguage(
                event.target.value as ResponseLanguage
              )
            }
          >
            <option value="auto">Auto detect</option>
            <option value="en">English</option>
            <option value="da">Danish</option>
            <option value="sv">Swedish</option>
            <option value="pl">Polish</option>
            <option value="fr">French</option>
          </select>
        </div>

      </section>

      <ChatWindow
        messages={messages}
        loading={loading}
        onSend={handleSend}
      />

      {error && (
        <div className="error-message" role="alert">
          {error}
        </div>
      )}

      <footer className="footer">

        <ChatInput
          onSend={handleSend}
          loading={loading}
        />

        <div className="technology-branding">
          <span className="microsoft-logo">
            <i /><i /><i /><i />
          </span>

          <span>
            Powered by Microsoft Foundry
          </span>

          <span className="footer-divider">·</span>

          <span>Azure AI Search</span>

          <span className="footer-divider">·</span>

          <span>Microsoft Agent Framework</span>
        </div>

        <p className="disclaimer">
          <ShieldCheck size={13} />
          Demo environment · No application chat storage
        </p>

      </footer>

    </div>
  );
}