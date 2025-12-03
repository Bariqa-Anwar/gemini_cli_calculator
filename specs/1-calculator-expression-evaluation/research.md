# Research: Calculator Expression Evaluation

## Invalid Input Handling

**Decision**: Return a specific error message.

**Rationale**: Returning an error message is more explicit and user-friendly than returning NaN. It allows the calling code to handle the error in a specific way.

**Alternatives considered**:
*   **Return NaN**: This is a standard way to represent invalid numerical operations, but it can be less clear to the user what went wrong.
*   **Attempt to calculate a partial result**: This could lead to unexpected and incorrect results.

## Division by Zero

**Decision**: Return "Infinity".

**Rationale**: Returning "Infinity" is the standard mathematical result for division by zero and is consistent with how many programming languages handle this case.

**Alternatives considered**:
*   **Return an error message**: This is a valid option, but returning "Infinity" is more in line with mathematical conventions.
*   **Return 0**: This is not mathematically correct and could lead to incorrect calculations.
