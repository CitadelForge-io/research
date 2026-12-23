# Procedural justice in bug bounty review

Code for the model calculations in the working paper:

> sledgeghost, cipherthorn. *Procedural Justice in Bug Bounty Review: What Can Be Verified Without
> Disclosing Another Researcher's Report.* Citadel Forge, working paper, 2026.
> https://doi.org/10.5281/zenodo.25537948

The paper itself lives on Zenodo; it is not copied here.

Checked against version 1 of the paper, `procedural-justice-in-bug-bounty.pdf` on Zenodo,
MD5 `6bb237e866b3a653582a244eee6e3ce5` (the checksum Zenodo shows next to the file).
All versions of the paper: https://doi.org/10.5281/zenodo.25537947

Authors: sledgeghost, cipherthorn.

## Run

Python 3.7 or newer, standard library only:

```bash
python3 reproduce.py
```

The script recomputes Table 1 (five submission scenarios) and Table 2 (filtering costs at six fee
levels), checks the edge cases of the overlap bounds and exits with an error on any mismatch.

## What the numbers are, and are not

- All parameters are illustrative assumptions, not data from any platform. They describe no
  platform, program or researcher.
- The intervals in Table 1 reflect the unknown overlap between the grounds for fee reimbursement,
  not statistical uncertainty.
- The review of published program rules in the paper is not part of this code.
