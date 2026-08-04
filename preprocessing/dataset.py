import os
import pandas as pd


class DatasetBuilder:

    RSSI_FILL_VALUE = -100

    def __init__(
        self,
        input_file,
        output_file,
        window_size="1s"
    ):

        self.input_file = input_file
        self.output_file = output_file
        self.window_size = window_size

    def run(self):

        data = pd.read_csv(
            self.input_file,
            low_memory=False
        )

        data["timestamp"] = pd.to_datetime(
            data["timestamp"],
            errors="coerce"
        )

        data = data.dropna(
            subset=[
                "timestamp",
                "beacon_id",
                "rssi",
                "room",
                "floor"
            ]
        )

        data["beacon_id"] = data["beacon_id"].astype(int)

        data["window"] = data["timestamp"].dt.floor(
            self.window_size
        )

        feature_table = data.pivot_table(

            index=[
                "user_id",
                "window"
            ],

            columns="beacon_id",

            values="rssi",

            aggfunc="mean"

        )

        feature_table = feature_table.reindex(
            columns=range(1, 26)
        )

        feature_table = feature_table.fillna(
            self.RSSI_FILL_VALUE
        )

        feature_table.columns = [
            str(i)
            for i in feature_table.columns
        ]

        feature_table = feature_table.reset_index()

        room = (

            data

            .groupby(
                [
                    "user_id",
                    "window"
                ]
            )["room"]

            .agg(
                lambda x: x.mode().iloc[0]
            )

            .reset_index()

        )

        floor = (

            data

            .groupby(
                [
                    "user_id",
                    "window"
                ]
            )["floor"]

            .agg(
                lambda x: x.mode().iloc[0]
            )

            .reset_index()

        )

        dataset = feature_table.merge(

            room,

            on=[
                "user_id",
                "window"
            ]

        )

        dataset = dataset.merge(

            floor,

            on=[
                "user_id",
                "window"
            ]

        )

        dataset = dataset.sort_values(
            [
                "user_id",
                "window"
            ]
        )

        os.makedirs(
            os.path.dirname(
                self.output_file
            ),
            exist_ok=True
        )

        dataset.to_csv(
            self.output_file,
            index=False
        )


if __name__ == "__main__":

    BASE_DIR = os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )

    builder = DatasetBuilder(

        input_file=os.path.join(
            BASE_DIR,
            "dataset",
            "processed",
            "filtered.csv"
        ),

        output_file=os.path.join(
            BASE_DIR,
            "dataset",
            "processed",
            "dataset.csv"
        ),

        window_size="1s"

    )

    builder.run()