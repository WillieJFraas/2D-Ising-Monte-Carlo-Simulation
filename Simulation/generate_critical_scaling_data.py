rom pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

from ising2d import ising2d
import numpy as np

def main():
    Tc = 2 / np.log(1 + np.sqrt(2))
    temperatures = [Tc]
    fields = [0]
    sizes = [8, 16, 32, 64, 128]
    microstates = 10000

    magnet = ising2d(
        temperatures,
        fields,
        sizes,
        microstates,
        output_folder=str(PROJECT_ROOT / "data" / "Part3_Data"),
        save_states=0
    )
    magnet.run()

if __name__ == '__main__':
    main()
