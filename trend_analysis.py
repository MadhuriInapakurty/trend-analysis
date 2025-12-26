import pandas as pd
from datetime import datetime, timedelta
import random

# Seed topics
MASTER_TOPICS = [
    "Delivery issue",
    "Food stale",
    "Delivery partner rude",
    "Maps not working properly",
    "Instamart should be open all night",
    "Bring back 10 minute bolt delivery"
]

class TrendAnalysisAgent:
    def __init__(self):
        self.master_taxonomy = MASTER_TOPICS.copy()
        self.processed_data = []

    # Simulated daily ingestion
    def simulate_daily_batches(self, start_date, end_date):
        current_date = start_date

        while current_date <= end_date:
            date_label = current_date.strftime("%b %d")

            # simulate 20–40 reviews per day
            for _ in range(random.randint(20, 40)):
                topic = random.choice(self.master_taxonomy)
                self.processed_data.append({
                    "Date": date_label,
                    "Topic": topic
                })

            current_date += timedelta(days=1)

    def generate_report(self, start_date, end_date):
        df = pd.DataFrame(self.processed_data)

        report = df.pivot_table(
            index="Topic",
            columns="Date",
            aggfunc="size",
            fill_value=0
        )

        # Ensure columns are ordered from START_DATE → END_DATE
        date_order = []
        current_date = start_date
        while current_date <= end_date:
            date_order.append(current_date.strftime("%b %d"))
            current_date += timedelta(days=1)

        return report.reindex(columns=date_order, fill_value=0)


# --- EXECUTION ---
if __name__ == "__main__":
    # Ask user for start and end dates
    start_date_input = input("Enter START date (YYYY-MM-DD): ")
    end_date_input = input("Enter END date (YYYY-MM-DD): ")

    # Convert input strings to datetime objects
    try:
        START_DATE = datetime.strptime(start_date_input, "%Y-%m-%d")
        END_DATE = datetime.strptime(end_date_input, "%Y-%m-%d")
    except ValueError:
        print("❌ Invalid date format. Use YYYY-MM-DD.")
        exit()

    agent = TrendAnalysisAgent()

    # Simulate ingestion for entered date range
    agent.simulate_daily_batches(START_DATE, END_DATE)

    final_report = agent.generate_report(START_DATE, END_DATE)

    print("\n--- TREND ANALYSIS REPORT ---")
    print(final_report)

    final_report.to_csv("trend_analysis_report.csv")
    print("✅ Report saved as trend_analysis_report.csv")