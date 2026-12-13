import ReactMarkdown from "react-markdown";
import { User } from "lucide-react";

import hammerLogo from "../assets/hammer-logo.svg";
import type { Message } from "../types/chat";

interface Props {
  message: Message;
}

export default function ChatMessage({
  message,
}: Props) {
  return (
    <div className={`message ${message.role}`}>

      <div className="avatar">
        {message.role === "assistant" ? (
          <img src={hammerLogo} alt="Hammer AI" />
        ) : (
          <User size={21} />
        )}
      </div>

      <div className="message-content">

        <div className="message-label">
          {message.role === "assistant"
            ? "Hammer AI"
            : "You"}
        </div>

        <div className="message-bubble">
          {message.role === "assistant" ? (
            <ReactMarkdown skipHtml>
              {message.content}
            </ReactMarkdown>
          ) : (
            <p>{message.content}</p>
          )}
        </div>

        <span className="timestamp">
          {message.timestamp}
        </span>

      </div>
    </div>
  );
}