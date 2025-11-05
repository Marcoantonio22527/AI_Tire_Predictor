import pandas as pd

def analyze_tire_data(file_path):
    """Leest de F1 data en analyseert de slijtage (Wear Rate)."""

    df = pd.read_csv(file_path)

    print("--- F1 Data Slijtage Analyse ---")

    # Groepeer de data op bandencompound en bereken het gemiddelde
    average_wear = df.groupby('Compound')['Wear_Rate'].mean().sort_values(ascending=False)

    print("\nGemiddelde Slijtage per Bandencompound:")
    print(average_wear)

    # De 'AI'-beslissing
    best_compound = average_wear.index[-1]

    print(f"\nConclusie: De meest duurzame compound in deze data is de {best_compound}.")

analyze_tire_data('f1_data.csv')