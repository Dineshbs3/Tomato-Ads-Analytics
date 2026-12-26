\# M6 – AI Business Analyst



\## Project Overview

Built an AI-powered business analyst that converts natural-language business questions into DuckDB SQL queries and returns analytical results.



\## Technologies Used

\- Python

\- DuckDB

\- Ollama

\- Qwen2.5:1.5b

\- SQL



\## Data Tables

\- fact\_orders

\- fact\_ad\_clicks



\## Key Features

\- Natural-language business question input

\- AI-generated SQL queries

\- Read-only SQL execution

\- Business data analysis

\- Error handling and SQL validation



\## Validation Results



| Test | Result |

|---|---|

| Highest campaign ad spend | CMP0161 – ₹40,783.67 |

| Highest delivered revenue city | Jaipur |

| Highest delivered orders platform | Android – 428,437 |

| Highest delivered orders city | Jaipur – 91,603 |

| Most used payment method for delivered orders | UPI – 521,559 |



\## SQL Validation

\- Delivered-order filters verified.

\- COUNT(DISTINCT order\_id) used for order counts.

\- Campaign spend calculated using fact\_ad\_clicks.

\- Campaign revenue not calculated because fact\_orders has no campaign\_id.



\## Conclusion

The AI Business Analyst successfully generated and executed SQL for the tested business questions and returned analytical results.

