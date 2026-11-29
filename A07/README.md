# A07 - Seven molecules of acetic acid placed at the vertices of a regular heptagon.

Open Babel converts acoh.smi to acoh.pov, which acoh7.pov includes and POV-Ray renders into an image of seven acetic acid molecules at the vertices of a regular heptagon.
## Requirements
- Git
- Conda

## Commands

Clone:
```bash
git clone https://github.com/martin-sojciak/ci2.git
cd ci2/A07
```

Environment:
```bash
conda create -n acoh7 -c conda-forge --file requirements.txt
conda activate acoh7
```

Convert SMILES to POV:
```bash
obabel acoh.smi -O acoh.pov --gen3D
```
Then edit `acoh.pov`: delete the `#include`, `camera`, `light_source` and
`background` lines, so that only atoms and bonds remain.

Render:
```bash
povray +Iacoh7.pov +A
```
