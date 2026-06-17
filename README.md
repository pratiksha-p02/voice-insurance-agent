# Conversational AI Voice Insurance Assistant

## Overview

Built an agentic Voice AI insurance assistant using Vapi, OpenAI, Flask, and Google Sheets to automate insurance claims support workflows.

The assistant authenticates callers, retrieves claim information, answers insurance FAQs, routes escalations, handles emergency situations, and automatically logs post-call summaries.

## Features

* Customer authentication using phone number lookup
* Claim status retrieval
* Documentation requirement lookup
* FAQ answering through tool calling
* Human representative escalation
* Emergency handling workflow
* Automated post-call logging
* Hallucination guardrails through deterministic tool usage

## Architecture

Vapi Voice Agent → GPT-based Agent → Flask APIs → Google Sheets

### APIs

POST /lookup

Returns customer information and claim status.

POST /faq

Retrieves FAQ responses using fuzzy matching.

POST /log

Stores structured post-call summaries.

## Tech Stack

* Python
* Flask
* Vapi
* OpenAI
* Google Sheets
* gspread
* RapidFuzz
* Ngrok

## Example Customer Flow

1. Caller provides phone number
2. Agent authenticates caller
3. Agent retrieves claim information
4. Agent answers insurance questions
5. Agent generates structured call summary
6. Interaction is stored in Google Sheets

## Future Improvements

* PostgreSQL instead of Google Sheets
* Multi-factor authentication
* Policy-specific claim retrieval
* Analytics dashboard
* Human handoff integration
