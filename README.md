# Historical Court – Multi-Agent System with Google ADK

This project demonstrates a multi-agent system built using Google Agent Development Kit (ADK).
The system simulates a historical court that evaluates a historical figure or event from multiple perspectives.

## System Architecture

The system consists of four agents organized in a hierarchical structure:

1. Inquiry Agent (Root Agent)
   - Acts as the court clerk.
   - Receives a historical topic from the user.
   - Initializes shared session state.
   - Dispatches the case to other agents.

2. Admirer Agent
   - Focuses only on positive achievements and contributions.
   - Writes its arguments into `state["positive_arguments"]`.

3. Critic Agent
   - Focuses only on criticisms, failures, and negative consequences.
   - Writes its arguments into `state["negative_arguments"]`.

4. Judge Agent
   - Reads both positive and negative arguments from the session state.
   - Delivers a balanced judgment without introducing new facts.

## Session State Usage

The shared session state enables communication between agents:

- `state["positive_arguments"]`: Stores arguments from the Admirer Agent
- `state["negative_arguments"]`: Stores arguments from the Critic Agent

This allows the Judge Agent to evaluate both perspectives before making a decision.

## Why Multi-Agent Design?

Using multiple agents allows:
- Separation of concerns
- Independent reasoning from different perspectives
- More structured and explainable outputs compared to a single-agent system

## How to Run

From the parent directory:

```bash
adk run historical_court
