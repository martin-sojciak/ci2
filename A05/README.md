# A05 – Converting CDXML files to PNG with Open Babel

`cdx2png.py` converts ChemDraw files (`.cdxml`) to images (`.png`) using the
`pybel` module of Open Babel. Each PNG file gets the same base name as its
CDXML file.

The script also finds the molecule with the lowest and the highest
Mr and prints their file names and Mr values.

File names are taken from the command line, and wildcards are allowed
(`*.cdxml`). 

## Requirements

Linux or WSL (Ubuntu) with Python 3, git and conda

## How to run

```bash
git clone https://github.com/martin-sojciak/ci2.git
cd ci2/A05

conda create -n a05 python=3.11
conda activate a05
conda install -c conda-forge openbabel

python3 cdx2png.py *.cdxml
```



