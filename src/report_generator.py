# src/report_generator.py

import pandas as pd
import os


def generate_report(data, summary, ticker):

    os.makedirs("outputs/reports", exist_ok=True)

    # Save processed dataset
    data.to_csv(f"outputs/reports/{ticker}_final_dataset.csv",
                index=False)

    # Create summary dataframe
    summary_df = pd.DataFrame(summary.items(),
                              columns=['Metric', 'Value'])

    # Save summary report
    summary_df.to_csv(
        f"outputs/reports/{ticker}_summary_report.csv",
        index=False
    )

    print("\nReport generated successfully.")