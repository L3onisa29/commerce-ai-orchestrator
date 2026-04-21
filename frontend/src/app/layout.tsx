import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Commerce AI Orchestrator",
  description: "Bootstrap frontend for the Commerce AI Orchestrator platform.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="it">
      <body>{children}</body>
    </html>
  );
}
