Universal Credit Act Analyzer is an AI-powered legal document analysis system designed to read, summarize, extract legal sections, and evaluate compliance rules from legislative PDF documents — specifically built for the Universal Credit Act 2025.

This project automates the complete legal NLP pipeline:

🔹 PDF → Text Extraction

Extracts raw text from large legislative PDFs using PDFMiner.

🔹 Text Cleaning

Removes headers, footers, page numbers, special characters, and noise.

🔹 AI Summarization (HuggingFace LLMs)

Uses free open-source transformers to generate concise summaries of the Act.

🔹 Legal Section Extraction

Automatically identifies important sections such as:

Definitions

Obligations

Responsibilities

Eligibility Criteria

Payments

Penalties

Record-keeping requirements

🔹 Rule-based Evaluation

Applies predefined compliance rules to verify whether the Act meets required legal standards (e.g., clearly defined terms, responsibilities, eligibility, penalties, etc.).

🔹 Unified Output (final.json)

Generates a single structured JSON containing:

Summary

Extracted legal sections

Rule-check results

Evidence snippets

Key metadata

🔹 FastAPI Backend

A lightweight REST API that:

Accepts PDF uploads

Runs the entire pipeline automatically

Returns a full analysis JSON response

Fully supports CORS for frontend integration

🔹 Web Frontend

A simple HTML/JS frontend that allows users to:

Upload a PDF

Trigger analysis

View results live in the browser
