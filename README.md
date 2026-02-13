# African Countries Chatbot 🤖🌍

A simple Python chatbot that can tell users **the capital of any African country** or **which country a capital belongs to**.  
This project is built using **Python** and **pandas** for data handling, and uses a **rule-based approach** for user queries.

---

## 📷 Screenshot

Here’s what the chatbot looks like:

![Chatbot Example](chat.png)

---

## Features

- Lookup **capital by country**  
- Lookup **country by capital**  
- Handles natural language queries like:
  - "capital of Kenya"  
  - "which country has Nairobi"  
- Provides polite fallback for unknown input  

---

## Dataset

The bot uses a CSV file named `africa_countries.csv` containing:

| Country | Capital |
|---------|---------|
| Kenya   | Nairobi |
| Ghana   | Accra   |
| ...     | ...     |

Two lookup dictionaries are created:

- `country_to_capital`
- `capital_to_country`

---

## How It Works

1. **Load data** from CSV  
2. **Normalize inputs** to lowercase for consistent lookups  
3. **Check user input** against:
   - Exact country names
   - Exact capital names
   - Phrases like "capital of ..." or "which country ..."  
4. **Return a response** or fallback message if input is not recognized  

Example:

```python
user_input = "kenya"
bot_response = f"Bot: The capital city of {user_input.title()} is {country_to_capital[user_input].title()}"
