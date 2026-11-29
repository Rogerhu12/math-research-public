#!/usr/bin/env python3
"""Use the physical RHS thread configuration of the original M48 run."""
import os

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "2"

# NumPy owns the physical Fourier products. The independent SciPy QR module
# configures its LAPACK separately during import.
import numpy
from resume_f9f458c8_newton import main


if __name__ == "__main__":
    main()
