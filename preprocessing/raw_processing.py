import os
import glob
import pandas as pd


class RawBLEProcessor:

    def __init__(self, raw_folder, output_file):
        self.raw_folder = raw_folder
        self.output_file = output_file

    def merge_csv(self):

        csv_files = sorted(
            glob.glob(os.path.join(self.raw_folder, "*.csv"))
        )

        if not csv_files:
            raise FileNotFoundError(
                f"No CSV files found in {self.raw_folder}"
            )

        os.makedirs(
            os.path.dirname(self.output_file),
            exist_ok=True
        )

        first = True

        for file in csv_files:

            df = pd.read_csv(
                file,
                header=None,
                names=[
                    "user_id",
                    "timestamp",
                    "device_name",
                    "beacon_mac",
                    "rssi",
                    "tx_power"
                ]
            )

            df = df.drop(columns=["device_name"])

            df["user_id"] = pd.to_numeric(
                df["user_id"],
                errors="coerce"
            )

            df["timestamp"] = pd.to_datetime(
                df["timestamp"],
                errors="coerce"
            )

            df["rssi"] = pd.to_numeric(
                df["rssi"],
                errors="coerce"
            )

            df["tx_power"] = pd.to_numeric(
                df["tx_power"],
                errors="coerce"
            )

            df = df.dropna(
                subset=[
                    "user_id",
                    "timestamp",
                    "beacon_mac",
                    "rssi"
                ]
            )

            df.to_csv(
                self.output_file,
                mode="w" if first else "a",
                header=first,
                index=False
            )

            first = False


if __name__ == "__main__":

    BASE_DIR = os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )

    processor = RawBLEProcessor(
        raw_folder=os.path.join(
            BASE_DIR,
            "dataset",
            "raw",
            "BLE Data"
        ),
        output_file=os.path.join(
            BASE_DIR,
            "dataset",
            "processed",
            "raw_ble.csv"
        )
    )

    processor.merge_csv()