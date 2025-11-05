# AI Tire Predictor Prototype (eXcelleRes Labs)

This project serves as a proof-of-concept for applying Software Development and data analysis techniques to Formula 1 race strategy. It demonstrates competency in reading and processing external data (Digital Skills) and generating actionable insights through code (Programming Skills).

## Project Goal

To simulate the analysis of race data, specifically tire performance, to determine the most durable compound under given track conditions. This is a foundational step towards building a Machine Learning model for race strategy optimization.

## Technologies Used

-   **Python:** Used for data manipulation and analysis.
-   **Pandas Library:** Essential for reading the CSV data and calculating statistical averages.

## Data Structure (`f1_data.csv`)

The data file contains simulated lap information:
-   `Race`: The track location.
-   `Laps`: Number of laps analyzed.
-   `Track_Temp`: Simulated track temperature in Celsius.
-   **`Compound`**: Tire type (Soft, Medium, Wet).
-   **`Wear_Rate`**: Simulated wear rate (higher number means faster degradation).

## Conclusion of the Prototype

The Python script groups the data by 'Compound' and identifies the compound with the lowest average `Wear_Rate`, concluding it is the most durable choice based on the simulated input.