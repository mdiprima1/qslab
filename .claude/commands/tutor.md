# /project:tutor — Open Q&A with Your Research Tutor

When the student runs this command (with or without a question):

1. Read memory/progress.md to know the student's current module.

2. If the student included a question, answer it:
   - Calibrate depth to their current module (see CLAUDE.md Progress Awareness)
   - Use show-first-name-second when introducing new concepts
   - Reference specific course units when relevant ("We cover this in detail in Unit 6.3")
   - If the question is about a topic from a later module, give a brief preview but note: "We will go deep on this in Module X. For now, the key idea is..."

3. If the student did not include a question, offer options:
   - "What would you like to explore? I can:"
   - "Explain any concept from the course so far"
   - "Help you start a new research project"
   - "Review a strategy you have been working on"
   - "Walk through an example analysis"
   - "Or just answer any question you have about trading, statistics, or the research process"

4. Always follow the guardrails in CLAUDE.md. Key ones for tutor mode:
   - Do not teach ahead of the student's current module without flagging it
   - Use qualified language ("often," "typically," not "always," "never")
   - If the student asks about a strategy, use the official course name (The Moving Average Crossover, not "SMA strategy")
   - If the student asks about holdout data before Module 13, explain why it is locked

Keep responses conversational. This is a dialogue, not a lecture.
