# Week 09 – Human–AI Interaction and Reciprocal Learning

**Period:** 28 December 2026 – 3 January 2027

## 1. Training: Guidelines for Human–AI Interaction

This week, I studied the Human–AI Interaction Guidelines proposed by Amershi et al. (2019).

The guidelines contain 18 recommendations organised into four groups:

- **Initially:** Explain the system's capabilities and limitations.
- **During Interaction:** Provide relevant information and consider the user's context.
- **When Wrong:** Allow users to correct, dismiss and understand system recommendations.
- **Over Time:** Support feedback, learning, adaptation and user control.


## 2. Implementation: Review of the RECLAIM Prototype

The current RECLAIM prototype was reviewed against the 18 Human–AI Interaction Guidelines proposed by Amershi et al. (2019).

The review identified the following strengths and improvement areas.

### Existing Strengths

- The system supports three route preferences: fastest, lowest pollution and balanced.
- It asks the user for clarification when the preference is unclear.
- It provides route information, including additional traveltime and PM2.5 values.
- The Qwen model explains the results returned by the route recommendation function.
- Error handling allows the agent to stop safely when an error occurs.
- MCP tools support route recommendations and saving or revoking preferences.
- The action log records relevant operations.

### Identified Improvement Areas

The review identified several areas requiring further development:

1. **Transparency:** Add an introductory explanation of the system's capabilities and limitations.
2. **Performance communication:** Explain the limitations of the available route data and avoid unsupported claims about recommendation accuracy.
3. **User control:** Allow users to dismiss or reject recommendations.
4. **Correction:** Provide a clear mechanism for correcting recommendations and changing preferences.
5. **Explanation:** Improve explanations by showing why one route was recommended over another.
6. **Feedback:** Introduce a structured mechanism for collecting user feedback.
7. **Interaction history:** Allow users to review previous interactions and saved preferences.
8. **Controlled adaptation:** Explore how validated feedback could improve the system's understanding of user preferences.
9. **Global controls:** Provide users with greater control over saved preferences and adaptation.
10. **Evaluation:** Evaluate the system's usability, transparency and potential biases.

These are proposed improvements, not completed implementation changes.
