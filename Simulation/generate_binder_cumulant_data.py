from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

from ising2d import ising2d
import numpy as np

def main():
    # Theoretical critical temperature
    Tc = 2 / np.log(1 + np.sqrt(2))

    # Dense temperature sampling around Tc
    temperatures = np.linspace(2.15, 2.40, 18)

    fields = [0]
    sizes = [8, 16, 32, 64]   # Multiple lattice sizes for Binder crossing
    microstates = 3000        # Increase for smoother curves

    magnet = ising2d(
        temperatures,
        fields,
        sizes,
        microstates,
        output_folder=str(PROJECT_ROOT / "data" / "Part4_Data"),
        save_states=0
    )
    magnet.run()

if __name__ == "__main__":
    main()
