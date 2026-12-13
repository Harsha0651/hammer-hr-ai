import { useEffect, useRef } from "react";

import {
  CalendarDays,
  Baby,
  HeartPulse,
  Gift,
  ArrowUpRight,
  LoaderCircle,
} from "lucide-react";

import ChatMessage from "./ChatMessage";
import hammerLogo from "../assets/hammer-logo.svg";
import type { Message } from "../types/chat";

interface Props {
  messages: Message[];
  loading: boolean;
  onSend: (question: string) => Promise<void>;
}

const suggestions = [
  {
    title: "Annual leave",
    description: "Explore your holiday entitlement",
    question: "What is my annual leave entitlement?",
    icon: CalendarDays,
    colour: "purple",
  },
  {
    title: "Maternity leave",
    description: "Understand parental leave policies",
    question: "What is the maternity leave policy?",
    icon: Baby,
    colour: "pink",
  },
  {
    title: "Sickness & absence",
    description: "Understand sick leave and reporting",
    question: "What is the sickness and absence policy?",
    icon: HeartPulse,
    colour: "cyan",
  },
  {
    title: "Employee benefits",
    description: "Discover your employee benefits",
    question: "What employee benefits am I entitled to?",
    icon: Gift,
    colour: "green",
  },
];

export default function ChatWindow({
  messages,
  loading,
  onSend,
}: Props) {
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (messages.length > 0 || loading) {
      bottomRef.current?.scrollIntoView({
        behavior: "smooth",
      });
    }
  }, [messages, loading]);

  return (
    <main className="chat-window">

      {messages.length === 0 && (
        <div className="welcome">

          <div className="welcome-logo-wrapper">
            <img
              src={hammerLogo}
              className="welcome-logo"
              alt="Hammer AI"
            />
          </div>

          <div className="welcome-eyebrow">
            YOUR INTELLIGENT HR ASSISTANT
          </div>

          <h2>
            Welcome to <span>Hammer AI</span>
          </h2>

          <p className="welcome-description">
            Your global HR knowledge, simplified.
            Get answers from your employment policies,
            wherever you work.
          </p>

          <div className="suggestions">
            {suggestions.map((item) => {
              const Icon = item.icon;

              return (
                <button
                  key={item.title}
                  className="suggestion-card"
                  disabled={loading}
                  onClick={() => void onSend(item.question)}
                >
                  <div className={`suggestion-icon ${item.colour}`}>
                    <Icon size={23} />
                  </div>

                  <div className="suggestion-text">
                    <strong>{item.title}</strong>
                    <p>{item.description}</p>
                  </div>

                  <ArrowUpRight
                    size={16}
                    className="suggestion-arrow"
                  />
                </button>
              );
            })}
          </div>
        </div>
      )}

      {messages.map((message) => (
        <ChatMessage
          key={message.id}
          message={message}
        />
      ))}

      {loading && (
        <div className="loading" role="status">
          <LoaderCircle
            size={20}
            className="spinner"
          />
          Hammer AI is retrieving your HR policies...
        </div>
      )}

      <div ref={bottomRef} />
    </main>
  );
}