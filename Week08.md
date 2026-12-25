## 4. Evaluation Results

### Agent vs Rule-Based

- Tested 2 journeys: J01 and J02.
- Tested 3 preferences: fastest, balanced, and lowest pollution.
- The Agent and Rule-Based system selected the same route in all 6 tests.
- All tests passed: **6 passed**.

### Error Handling

- The system rejected an invalid journey ID (J99).
- The MCP server handled the error correctly.
- Saving and deleting user preferences worked successfully.
- Error handling was added to the Ollama calls.

### LLM Testing

- The system prompt was improved.
- The Agent gave correct explanations for J01 and J02 with the lowest pollution preference.
- It correctly explained the route, extra time, and PM2.5 value.

### Limitations

- The Rule-Based system selects the route.
- The LLM explains the results and interacts with the user.
- The Agent did not show better results than the Rule-Based system.

**Conclusion:** The Agent works correctly in the tested cases and can handle errors safely.
