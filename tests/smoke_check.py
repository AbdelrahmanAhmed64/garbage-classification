"""Run every notebook section with synthetic images and one epoch per stage."""
from pathlib import Path
from tempfile import TemporaryDirectory
import asyncio
import os
import sys

# Use the selector loop for Jupyter's ZMQ sockets on Windows.
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import nbformat
import numpy as np
from nbclient import NotebookClient
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CLASSES = ["battery", "biological", "brown-glass", "cardboard", "clothes", "green-glass",
           "metal", "paper", "plastic", "shoes", "trash", "white-glass"]


def main():
    # Exercise the notebook on CPU without requiring CUDA or network access.
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    notebook = nbformat.read(ROOT / "garbage_classification_project.ipynb", as_version=4)
    with TemporaryDirectory(prefix="garbage-smoke-") as temp:
        root = Path(temp)
        rng = np.random.default_rng(42)
        for name in CLASSES:
            folder = root / "data" / "raw" / name
            folder.mkdir(parents=True)
            for i in range(8):
                pixels = rng.integers(0, 256, (96, 96, 3), dtype=np.uint8)
                Image.fromarray(pixels).save(folder / f"{i}.png")
        for cell in notebook.cells:
            if cell.cell_type == "code":
                cell.source = cell.source.replace('Path(os.environ.get("GARBAGE_DATA_DIR", "data/raw"))',
                                                  'Path("data/raw")')
                cell.source = cell.source.replace("EPOCHS = 30", "EPOCHS = 1")
                cell.source = cell.source.replace('torch.device("cuda" if torch.cuda.is_available() else "cpu")', 'torch.device("cpu")')
                cell.source = cell.source.replace("IMAGE_SIZE = 128", "IMAGE_SIZE = 64")
                cell.source = cell.source.replace("FINE_IMAGE_SIZE = 224", "FINE_IMAGE_SIZE = 64")
                cell.source = cell.source.replace("transforms.Resize(232)", "transforms.Resize(68)")
                cell.source = cell.source.replace('build_model("MobileNetV2", len(class_names))',
                                                  'build_model("MobileNetV2", len(class_names), pretrained=False)')
        notebook.metadata.kernelspec = {"name": "python3", "display_name": "Python 3", "language": "python"}
        NotebookClient(notebook, timeout=600, kernel_name="python3",
                       resources={"metadata": {"path": str(root)}}).execute()
        assert (root / "outputs" / "model_comparison.csv").is_file()
    print("Notebook smoke check passed.")


if __name__ == "__main__":
    main()
