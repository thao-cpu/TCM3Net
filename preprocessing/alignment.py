import os
import pandas as pd


class BLEAlignment:

    USER_MAPPING = {
        90: 97
    }

    def __init__(self, ble_file, label_file, output_file):
        self.ble_file = ble_file
        self.label_file = label_file
        self.output_file = output_file

    def run(self):

        ble = pd.read_csv(
            self.ble_file,
            low_memory=False
        )

        label = pd.read_csv(
            self.label_file,
            low_memory=False
        )

        ble["user_id"] = pd.to_numeric(
            ble["user_id"],
            errors="coerce"
        )

        label["user_id"] = pd.to_numeric(
            label["user_id"],
            errors="coerce"
        )

        ble["timestamp"] = pd.to_datetime(
            ble["timestamp"],
            errors="coerce"
        )

        label["started_at"] = pd.to_datetime(
            label["started_at"],
            errors="coerce"
        )

        label["finished_at"] = pd.to_datetime(
            label["finished_at"],
            errors="coerce"
        )

        ble = ble.dropna(
            subset=[
                "user_id",
                "timestamp"
            ]
        )

        label = label.dropna(
            subset=[
                "user_id",
                "started_at",
                "finished_at"
            ]
        )

        label = label[
            label["activity"] == "Location"
        ]

        label = label[
            label["deleted_at"].isna()
        ]

        reverse_mapping = {
            v: k
            for k, v in self.USER_MAPPING.items()
        }

        label["user_id"] = label["user_id"].replace(
            reverse_mapping
        )

        # Chỉ giữ user tồn tại trong BLE
        label = label[
            label["user_id"].isin(
                ble["user_id"].unique()
            )
        ]

        ble["date"] = ble["timestamp"].dt.date

        label["date"] = label["started_at"].dt.date

        label = label[
            [
                "user_id",
                "date",
                "started_at",
                "finished_at",
                "room",
                "floor"
            ]
        ]

        ble = ble.sort_values(
            [
                "date",
                "timestamp"
            ]
        ).reset_index(drop=True)

        label = label.sort_values(
            [
                "date",
                "started_at"
            ]
        ).reset_index(drop=True)

        aligned = pd.merge_asof(

            ble,

            label,

            left_on="timestamp",
            right_on="started_at",

            by="date",

            direction="backward"

        )

        aligned = aligned[
            aligned["timestamp"] <= aligned["finished_at"]
        ]

        aligned = aligned[
            aligned["user_id_x"] ==
            aligned["user_id_y"]
        ]

        aligned = aligned.rename(
            columns={
                "user_id_x": "user_id"
            }
        )

        aligned = aligned.drop(
            columns=[
                "user_id_y",
                "started_at",
                "finished_at",
                "date"
            ]
        )

        os.makedirs(
            os.path.dirname(
                self.output_file
            ),
            exist_ok=True
        )

        aligned.to_csv(
            self.output_file,
            index=False
        )


if __name__ == "__main__":

    BASE_DIR = os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )

    alignment = BLEAlignment(

        ble_file=os.path.join(
            BASE_DIR,
            "dataset",
            "processed",
            "raw_ble.csv"
        ),

        label_file=os.path.join(
            BASE_DIR,
            "dataset",
            "raw",
            "5f_label_loc_train.csv"
        ),

        output_file=os.path.join(
            BASE_DIR,
            "dataset",
            "processed",
            "aligned.csv"
        )

    )

    alignment.run()