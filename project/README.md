# Insurance Actuarial Analysis System

**Author:** Vivian

**GitHub Username:** vivianfang07

**edX Username:** vivianf3

**City and Country:** Waterloo, Canada

**Recording Date:** 2026-12-22

## Description

The Insurance Actuarial Analysis System is a command-line Python application that demonstrates basic actuarial calculations used in the insurance industry. It allows users to manage sample insurance policy data, calculate expected losses, estimate premiums, simulate claims, and review a risk report.

I chose an insurance topic because probability and expected value are important in insurance. This project turns these ideas into a practical programming example. Users can select a policy and compare theoretical expectations with the results of a random simulation.

## Features

**1. View Insurance Policies**

The application reads policy information from `insurance_data.csv`. Each policy includes a name, claim probability, average claim amount, and loading rate.

**2. Calculate Expected Loss**

The program calculates expected loss per policy by multiplying claim probability by average claim amount. This represents the average claim cost expected across a large group of similar policies.

**3. Estimate Insurance Premium**

The premium calculator applies a loading rate to expected loss. In this simplified model, loading is an additional amount above expected claims. Users enter the expected loss and loading rate, and the program displays the estimated premium.

**4. Simulate Insurance Claims**

The simulation uses Python's `random` module to determine whether each policy produces a claim. Users enter a claim probability, claim amount, and number of policies. The program reports the number of claims, total claims, and average claim per policy.

**5. Generate a Risk Report**

Users select a policy from the CSV data and choose how many policies to simulate. The report displays expected loss and premium per policy, expected total claims, actual simulated claims, claim count, claim frequency, and the difference between expected and actual claims. It also calculates percentage deviation.

## Project Files

- `project.py` contains the main menu, calculations, claim simulation, CSV handling, and report generation.
- `test_project.py` contains automated tests written with `pytest`.
- `insurance_data.csv` stores the sample insurance policies.
- `requirements.txt` lists the package required to run the tests.

## How to Run

Install the required package with `pip install -r requirements.txt`. Run the application with `python project.py` from the project directory. To run the automated tests, use `pytest -v`.

## Design Choices and Limitations

I used CSV because it is lightweight and works with Python's built-in `csv` module, so no database is needed. I separated calculations, simulation, data management, and report display into functions to make the program easier to test and maintain.

The simulation is simplified: each policy either has no claim or produces the same fixed claim amount. It does not model claim severity distributions, multiple claims, policy duration, or changing risk factors. The premium formula is educational, not suitable for real pricing. Actual insurance pricing may also consider expenses, reinsurance, taxes, capital requirements, profit targets, and other actuarial assumptions.

## Video

[Insert your video URL here]
