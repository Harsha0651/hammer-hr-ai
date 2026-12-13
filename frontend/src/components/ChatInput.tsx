import { useState } from "react";
import type { FormEvent } from "react";
import { ArrowUp, LoaderCircle, Sparkles } from "lucide-react";

interface Props {
  onSend: (question: string) => Promise<void>;
  loading: boolean;
}

export default function ChatInput({
  onSend,
  loading,
}: Props) {
  const [question, setQuestion] = useState("");

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();

    const value = question.trim();

    if (!value || loading) return;

    setQuestion("");
    await onSend(value);
  }

  return (
    <form
      className="chat-input"
      onSubmit={handleSubmit}
    >
      <Sparkles
        size={22}
        className="input-icon"
      />

      <input
        value={question}
        onChange={(event) =>
          setQuestion(event.target.value)
        }
        placeholder="Ask Hammer AI anything about your HR policies..."
        disabled={loading}
        maxLength={4000}
        aria-label="HR policy question"
      />

      <button
        type="submit"
        disabled={loading || !question.trim()}
        aria-label="Send message"
      >
        {loading ? (
          <LoaderCircle
            size={21}
            className="spinner"
          />
        ) : (
          <ArrowUp size={23} />
        )}
      </button>
    </form>
  );
}