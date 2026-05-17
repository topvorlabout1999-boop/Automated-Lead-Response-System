# Automated Lead Response System

A Python business automation project that imports customer leads from CSV, classifies them into Hot/Warm/Cold leads, stores them in SQLite, exports clean lead data, and sends sales notifications to Telegram.

## Project Purpose

Many businesses lose potential customers because they respond too slowly.  
This project demonstrates how automation can help a business respond faster by collecting lead data, classifying customer priority, saving the data, and notifying the sales team automatically.

## Features

- Import customer leads from CSV
- Clean lead data
- Remove duplicate leads by email
- Classify leads into Hot, Warm, and Cold
- Save lead data into SQLite database
- Export clean lead data to CSV
- Generate sales summary message
- Send Telegram notification to sales team
- Modular Python project structure

## Lead Classification Logic

The system classifies leads based on budget, urgency, and message content.

### Hot Lead

A lead becomes Hot if:

```text
budget >= 300
or urgency is high
or message contains "urgent"