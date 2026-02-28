import matplotlib.pyplot as plt
from core.contracts import DataOutput


class ChartOutput(DataOutput):

    def display(self, data):

        if isinstance(data, dict):
            x = list(data.keys())
            y = list(data.values())

            plt.bar(x, y)
            plt.xticks(rotation=45)
            plt.title("GDP Analysis")
            plt.tight_layout()
            plt.show()

        else:
            print("Chart output supports dictionary data only.")