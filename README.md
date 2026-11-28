# Hotel Management System

**A desktop application for running a hotel front desk: guest records, room inventory, bookings, and billing, built with Python, Tkinter, and MySQL.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-desktop_UI-306998)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)

---

## Table of contents

- [Overview](#overview)
- [Features](#features)
- [Application flow](#application-flow)
- [Tech stack](#tech-stack)
- [Database schema](#database-schema)
- [Getting started](#getting-started)
- [Configuration](#configuration)
- [Project structure](#project-structure)
- [Limitations and roadmap](#limitations-and-roadmap)
- [Author](#author)

---

## Overview

Small hotels often track guests, rooms, and bills in separate registers or spreadsheets, so a single check-in means writing the same details several times and calculating the bill by hand.

This application puts the front-desk workflow in one window. Staff register a guest once, attach a room booking to that guest by mobile number, and generate the bill from the stay dates, room type, and meal plan. All records are stored in MySQL.

## Features

| Module | What it does |
|---|---|
| **Customer management** | Add, update, delete, and search guest records: name, gender, mobile, email, nationality, ID proof type and number, and address. A reference number is generated automatically for every guest. |
| **Guest search** | Find a guest by mobile number or reference number. |
| **Room booking** | Book a room against a guest's mobile number with check-in and check-out dates, room type, room number, and meal plan. |
| **Guest lookup during booking** | Entering a mobile number pulls the guest's name, gender, email, nationality, and address into the booking screen. |
| **Billing** | Calculates the number of days from the stay dates, then the sub-total, 10% tax, and total. |
| **Room inventory** | Add rooms by floor, room number, and room type (single, double, luxury), and list all rooms. |
| **Dashboard** | A main menu that opens each module in its own window. |

## Application flow

```
Dashboard (hotel.py)
   ├── CUSTOMER  ──▶ add · update · delete · search guests
   ├── ROOM      ──▶ fetch guest by mobile ──▶ book room ──▶ generate bill
   └── DETAILS   ──▶ add rooms · view room list
```

Each screen is a Tkinter window. Records are displayed in a `ttk.Treeview` table; selecting a row loads it back into the form for editing.

## Tech stack

| Layer | Technology |
|---|---|
| Language | Python 3 |
| UI | Tkinter and ttk |
| Images | Pillow |
| Database | MySQL |
| Data access | mysql-connector-python |

## Database schema

Create the database and tables before the first run:

```sql
CREATE DATABASE management;
USE management;

CREATE TABLE customer (
    Ref         VARCHAR(20) PRIMARY KEY,
    Name        VARCHAR(50),
    Mother      VARCHAR(50),
    Gender      VARCHAR(15),
    PostCode    VARCHAR(15),
    Mobile      VARCHAR(20),
    Email       VARCHAR(50),
    Nationality VARCHAR(30),
    Idproof     VARCHAR(30),
    idnumber    VARCHAR(30),
    Address     VARCHAR(100)
);

CREATE TABLE room (
    Contact       VARCHAR(20),
    check_in      VARCHAR(20),
    check_out     VARCHAR(20),
    roomtype      VARCHAR(20),
    roomavailable VARCHAR(20),
    meal          VARCHAR(20),
    noOfdays      VARCHAR(10)
);

CREATE TABLE details (
    Floor    VARCHAR(10),
    RoomNo   VARCHAR(10),
    RoomType VARCHAR(20)
);
```

The application inserts rows by position, so keep the column order shown above.

## Getting started

### Prerequisites

- Python 3.9 or later (Tkinter is included with the standard installer)
- MySQL Server

### Installation

```bash
git clone https://github.com/NikhilBansal28/Hotel-Management-System.git
cd Hotel-Management-System
pip install -r requirements.txt
```

1. Create the database using the [schema](#database-schema) above.
2. Set the database password as described under [Configuration](#configuration).
3. Add the UI images (see below).
4. Start the application:
   ```bash
   python hotel.py
   ```

### UI images

The screens load their banner and menu images from an `image` folder next to the code. The images are not included in this repository; add your own with these file names:

`hotelganga1.jpg` · `hotellogo.jpg` · `room.jpg` · `food.jpg` · `lobby.jpg` · `right image 1.jpg`

## Configuration

Database credentials are read from environment variables, so no password is stored in the source code.

| Variable | Required | Default | Description |
|---|---|---|---|
| `HMS_DB_PASSWORD` | Yes | — | MySQL password |
| `HMS_DB_USER` | No | `root` | MySQL username |
| `HMS_DB_HOST` | No | `localhost` | MySQL host |
| `HMS_DB_NAME` | No | `management` | Database name |

**Windows (PowerShell):**
```powershell
setx HMS_DB_PASSWORD "your_mysql_password"
```

**macOS / Linux:**
```bash
export HMS_DB_PASSWORD="your_mysql_password"
```

## Project structure

```
Hotel-Management-System/
├── hotel.py          # Dashboard and main menu (entry point)
├── customer.py       # Guest records: add, update, delete, search
├── room.py           # Room booking, guest lookup, and billing
├── details.py        # Room inventory
├── db.py             # MySQL connection (reads environment variables)
└── requirements.txt
```

## Limitations and roadmap

Current limitations:

- The bill covers only some room type and meal plan combinations.
- The search queries build SQL from the selected column and search text and should be parameterised.
- The Report and Logout menu buttons are placeholders.
- There is no user login.

Planned improvements:

- [ ] A rate table for every room type and meal plan
- [ ] Parameterised search queries
- [ ] Room availability check to prevent double booking
- [ ] Staff login and occupancy reports

## Author

**Nikhil Bansal** — Software Engineer

[GitHub](https://github.com/NikhilBansal28) · [LinkedIn](https://www.linkedin.com/in/nikhilbansal28/) · [Portfolio](https://nikhilbansal28.github.io/)
