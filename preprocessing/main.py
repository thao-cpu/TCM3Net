import os

from raw_processing import RawBLEProcessor
from alignment import BLEAlignment
from filter import BLEFilter
from dataset import DatasetBuilder


class PreprocessingPipeline:

    def __init__(self):
        self.BASE_DIR = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

        self.RAW_DIR = os.path.join(
            self.BASE_DIR,
            "dataset",
            "raw"
        )

        self.PROCESSED_DIR = os.path.join(
            self.BASE_DIR,
            "dataset",
            "processed"
        )

    def run(self):

        RawBLEProcessor(
            raw_folder=os.path.join(
                self.RAW_DIR,
                "BLE Data"
            ),
            output_file=os.path.join(
                self.PROCESSED_DIR,
                "raw_ble.csv"
            )
        ).merge_csv()


        BLEAlignment(
            ble_file=os.path.join(
                self.PROCESSED_DIR,
                "raw_ble.csv"
            ),
            label_file=os.path.join(
                self.RAW_DIR,
                "5f_label_loc_train.csv"
            ),
            output_file=os.path.join(
                self.PROCESSED_DIR,
                "aligned.csv"
            )
        ).run()

        BLEFilter(
            input_file=os.path.join(
                self.PROCESSED_DIR,
                "aligned.csv"
            ),
            output_file=os.path.join(
                self.PROCESSED_DIR,
                "filtered.csv"
            )
        ).run()


        DatasetBuilder(
            input_file=os.path.join(
                self.PROCESSED_DIR,
                "filtered.csv"
            ),
            output_file=os.path.join(
                self.PROCESSED_DIR,
                "dataset.csv"
            )
        ).run()

if __name__ == "__main__":
    pipeline = PreprocessingPipeline()
    pipeline.run()