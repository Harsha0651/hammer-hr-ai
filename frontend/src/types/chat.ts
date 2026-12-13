export type CountryCode = "GB" | "CA" | "DK" | "SE" | "PL";

export type ResponseLanguage =
  | "auto"
  | "en"
  | "da"
  | "sv"
  | "pl"
  | "fr";

export interface ChatRequest {
  question: string;
  country: CountryCode | null;
  response_language: ResponseLanguage;
}

export interface ChatResponse {
  answer: string;
  country: CountryCode | null;
  status: string;
}

export interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  timestamp: string;
}