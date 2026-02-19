# Super44 Engineering Challenge: Cafe Receipt Pipeline

## Overview

Build a pipeline that processes cafe receipt images and calculates the **cost per menu item** for Cafe Super44.

You have 40 receipt images from various suppliers, and a menu with recipes. Your job: extract the data from the receipts, map ingredients to recipes, and calculate what each menu item actually costs to make.

Then generate a prompt that can be used to generate a brief output message for the cafe owner letting them know their cost report. 

## The Problem

Cafe Super44 buys ingredients and supplies from 6 different suppliers. The receipts are a mess - different formats, some in other languages, some faded or damaged. The cafe owner needs to know: **"What does each item on my menu cost to produce?"**

You'll combine receipt data with recipe information to answer that question.

## What You're Given

### Receipt Images (`data/receipts/`)
Download [this ZIP](https://drive.google.com/file/d/13VjcSjiUjS4xOj83jD70o5vz5CUtmDSF/view?usp=sharing) and put it in the `data/receipts/` directory.

40 JPEG images from various suppliers. Some are clean, some are not.

### Cafe Menu (`menu.json`)
The cafe's menu with 12 items across hot drinks, cold drinks, food, and combos. Each item has a recipe listing the ingredients and quantities needed. **Note**: the ingredient names in the menu do not exactly match the descriptions on receipts. Figuring out the mapping is part of the challenge.

## What to Build

A pipeline that:

1. **Extracts data from receipt images** - Parse line items, quantities, prices
2. **Normalizes the data** - Handle various data complications. 
3. **Maps receipt items to menu ingredients** - Connect "Arabica Blend Coffee Beans 1kg" to the `coffee_beans` ingredient in recipes
4. **Calculates costs** - Per ingredient, per recipe, per menu item
5. **Produces useful output** - A database, a prompt and a human-readable report

### Include vs Exclude

**Include** items that contribute to products sold (COGS):
- Coffee beans, tea, milk, syrups§
- Cups, lids, straws, napkins
- Food ingredients

**Exclude** operational items:
- Cleaning supplies
- Decorative items (flowers)
- Equipment repairs

When in doubt, use your judgment and document it.

## Your Deliverables

Submit your work as a **pull request** (see [How to Submit](#how-to-submit) below) with:

1. **Your code** - Complete, working pipeline
2. **`output/cogs.db`** - SQLite database with extracted and normalized data
3. **`output/cost_report.md`** - A report that a cafe owner could actually read. Should include:
   - Cost breakdown per menu item
   - Margin analysis (sell price vs cost)
   - Data quality summary (what worked, what didn't, what's uncertain)
   - Flagged issues requiring human review
4. **`output/cost_report_prompt.txt`** - A prompt that can be used to generate a brief output message for the cafe owner letting them know their cost report.
5. **`APPROACH.md`** - Document your:
   - Key decisions and assumptions
   - How you handled ambiguous cases
   - Trade-offs you considered
   - What you'd improve with more time

## Evaluation Criteria

We evaluate in this order:

1. **Product Thinking (most important)** - How do you handle edge cases? Is your cost report actually useful? How do you communicate uncertainty? 
2. **Technical Execution** - Does your pipeline work? Are the extractions accurate? Do the cost calculations check out?
3. **Code Quality** - Is your code well-structured, tested, and reproducible?
4. **Documentation** - Is your APPROACH.md thoughtful? Can we understand your reasoning?

## Getting Started

We've provided basic scaffolding in `src/`. It's intentionally minimal - extend and restructure as you see fit.

### Installation

```bash
pip install -r requirements.txt
```

### Tools

You can use **any tools** you like - free OCR libraries, vision APIs, or a combination. With only 40 images, even paid API calls should be within most free tiers.

We've set you up with some standards like pytest and pydantic, but feel free to adjust or replace. 

If you have a specific need for a paid API, email henry@super44.ai and we can arrange access, but try to use free tools or free tiers, given the dataset is small.

## Challenges You'll Face

Some of these are intentional. Part of the challenge is figuring out what to do when the data isn't perfect:

## How to Submit

1. Create a branch with your work
2. Submit a pull request back to the main repository

Make sure your PR includes your code, `output/cogs.db`, `output/cost_report_prompt.txt` (or .py or whatever you prefer), `output/cost_report.md`, and `APPROACH.md`.

## Time

We expect this to take a few hours. Some candidates may want to refine or polish, but please don't spend more than 1 working day.

## Questions?

Email henry@super44.ai anytime.
