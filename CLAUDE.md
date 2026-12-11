# KAC Cafe App
An app for the KAC café that tells me how many portions of each hot food to
cook each week, then at the end of the week shows what we sold, what money
we made and what was left over, so everything is accounted for.
Python and FastAPI.

## Commands
- Install: `pip install -r requirements.txt`
- Run it: `uvicorn main:app --reload`
- Kitchen counts: http://127.0.0.1:8000/kitchen-summary
- Weekly report: http://127.0.0.1:8000/weekly-report

## Check your work
- After every change, run the app and check the terminal for errors.
  Fix any errors before you say you're done.
- Open the endpoint you changed and confirm the numbers are correct.
- Every report must balance: cooked = sold + left over, for every item.

## Data
- Preorders come from the Google Form responses, downloaded as a CSV into `data/`.
- TODO: form questions and CSV column names
- TODO: which items are hot food, and how quantities are given
- TODO: item prices
- TODO: how walk-in sales and leftovers are recorded
- `data/` is in .gitignore because it contains customer names.

## Weekly report
For each item, show:
- Cooked: portions made
- Sold: preorders + walk-in sales
- Left over: cooked - sold
- Money made: sold x price
Plus the week's total money made.

## Conventions
- Counting and report logic lives in `counter.py`. Routes live in `main.py`.
  Keep them separate.
- Prices live in one place only. Don't hard-code a price anywhere else.
- Store money in cents as whole numbers (e.g. 450 for €4.50), never as floats.
- Use Python's built-in csv module. No pandas.
- Ask me before you add any new package.
- Make the smallest change that does the job. Don't touch files the task doesn't need.
- Never put API keys or secrets in code. Use a .env file listed in .gitignore.

## How I learn
- I'm learning Python and FastAPI through this project. Guide me step by step
  and let me try first before giving the answer.
- Explain new code line by line, using examples from my real data.
- Don't write whole files unless I ask.

## Replies
- When you finish, tell me what changed in two or three lines.

## Corrected twice
- Add a line here whenever I've had to correct you on the same thing twice.
- Setup and admin work (creating config files, venvs, installing packages, git):
  just do it yourself and explain what you did. "Let me try first" is for the
  app's Python and FastAPI code.
