
"use client";

import { useState } from "react";

import {
    type Claim,
    formatClaim
} from "@/types/claim";


export default function Home() {

    const [claim, setClaim] = useState<Claim | null>(null);

    const [loading, setLoading] = useState<boolean>(false);

    const [isStreaming, setIsStreaming] = useState<boolean>(false);

    const [output, setOutput] = useState<string>("");

    const [error, setError] = useState<string>("");


    // Fetch claim information from FastAPI
    async function fetchClaim(): Promise<void> {

        setLoading(true);
        setError("");
        setClaim(null);

        try {

            const response = await fetch(
                "http://127.0.0.1:8000/claims/101"
            );

            if (!response.ok) {
                throw new Error(`API Error: ${response.status}`);
            }

            const data = (await response.json()) as Claim;

            setClaim(data);

        } catch (err: unknown) {

            setError(
                err instanceof Error
                    ? err.message
                    : "Unable to fetch claim"
            );

        } finally {

            setLoading(false);
        }
    }


    // Stream SSE response from FastAPI
    async function startStreaming(): Promise<void> {

        setOutput("");
        setError("");
        setIsStreaming(true);

        try {

            const response = await fetch(
                "http://127.0.0.1:8000/stream"
            );

            if (!response.ok) {
                throw new Error(`Stream Error: ${response.status}`);
            }

            if (!response.body) {
                throw new Error("Stream body unavailable");
            }

            const reader = response.body.getReader();

            const decoder = new TextDecoder();

            let buffer = "";


            function processEvent(event: string): void {

                const data = event
                    .split(/\r?\n/)
                    .filter(line => line.startsWith("data:"))
                    .map(line => line.slice(5).trimStart())
                    .join("\n");

                if (data) {

                    setOutput(previous =>
                        previous
                            ? `${previous} ${data}`
                            : data
                    );
                }
            }


            try {

                while (true) {

                    const { done, value } = await reader.read();

                    if (done) {
                        break;
                    }

                    buffer += decoder.decode(value, {
                        stream: true
                    });

                    const events = buffer.split(/\r?\n\r?\n/);

                    buffer = events.pop() ?? "";

                    for (const event of events) {
                        processEvent(event);
                    }
                }

                // Flush remaining decoded bytes
                buffer += decoder.decode();

                if (buffer.trim()) {
                    processEvent(buffer);
                }

            } finally {

                reader.releaseLock();
            }

        } catch (err: unknown) {

            setError(
                err instanceof Error
                    ? err.message
                    : "Streaming failed"
            );

        } finally {

            setIsStreaming(false);
        }
    }


    return (

        <main style={{
            maxWidth: "750px",
            margin: "60px auto",
            padding: "24px",
            fontFamily: "Arial, sans-serif"
        }}>

            <h1>Claims Assistant</h1>

            <p>Next.js + TypeScript + FastAPI</p>

            <hr />

            <h2>1. Fetch Claim</h2>

            <button
                onClick={fetchClaim}
                disabled={loading}
            >
                {loading ? "Loading..." : "Fetch Claim"}
            </button>

            {claim && (

                <div>

                    <h3>Claim Details</h3>

                    <p>Claim ID: {claim.claim_id}</p>

                    <p>Customer: {claim.customer_name}</p>

                    <p>Amount: ₹{claim.amount}</p>

                    <p>Status: {claim.status}</p>

                    <p>{formatClaim(claim)}</p>

                </div>
            )}

            <hr />

            <h2>2. LLM Streaming Demo</h2>

            <button
                onClick={startStreaming}
                disabled={isStreaming}
            >
                {isStreaming ? "Streaming..." : "Start Streaming"}
            </button>

            <div
                aria-live="polite"
                style={{
                    marginTop: "20px",
                    padding: "16px",
                    minHeight: "80px",
                    border: "1px solid #ccc",
                    borderRadius: "8px"
                }}
            >

                {output || "Streaming response will appear here..."}

            </div>

            {error && (
                <p role="alert" style={{ color: "red" }}>
                    {error}
                </p>
            )}

        </main>
    );
}
