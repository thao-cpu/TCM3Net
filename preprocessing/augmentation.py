import os
import numpy as np
import pandas as pd

class BLEAugmentation:

    RSSI_FILL_VALUE = -100
    def __init__(
        self,
        input_file,
        output_file,
        noise_std=2,
        dropout_rate=0.05,
        random_state=42
    ):
        self.input_file = input_file
        self.output_file = output_file
        self.noise_std = noise_std
        self.dropout_rate = dropout_rate
        self.random_state = random_state
        np.random.seed(self.random_state)

    def run(self):


        data = pd.read_csv(
            self.input_file,
            low_memory=False
        )

        feature_columns = [
            column
            for column in data.columns

            if (
                ":" in column
            )

        ]

        features = data[
            feature_columns
        ].copy()

        noise = np.random.normal(
            loc=0,
            scale=self.noise_std,
            size=features.shape

        )

        valid_mask = (
            features != self.RSSI_FILL_VALUE

        )

        features = features.where(
            ~valid_mask,
            features + noise

        )


        dropout_mask = (
            np.random.rand(
                *features.shape
            )
            < self.dropout_rate

        )

        dropout_mask = (
            dropout_mask
            &
            valid_mask

        )

        features = features.mask(
            dropout_mask,
            self.RSSI_FILL_VALUE
        )


        features = features.clip(
            lower=-100,
            upper=-20

        )


        data[
            feature_columns
        ] = features


        os.makedirs(
            os.path.dirname(
                self.output_file
            ),
            exist_ok=True

        )

        data.to_csv(
            self.output_file,
            index=False

        )


if __name__ == "__main__":
    BASE_DIR = os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )

    )

    augmenter = BLEAugmentation(
        input_file=os.path.join(
            BASE_DIR,
            "dataset",
            "processed",
            "dataset.csv"

        ),

        output_file=os.path.join(
            BASE_DIR,
            "dataset",
            "processed",
            "train_dataset.csv"
        ),

        noise_std=2,
        dropout_rate=0.05

    )

    augmenter.run()