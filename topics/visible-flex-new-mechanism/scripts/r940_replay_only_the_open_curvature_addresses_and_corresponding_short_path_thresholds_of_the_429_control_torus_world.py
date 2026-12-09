"""Enclose the accepted integrable 429-control world on the actual contact cells returned for it."""
import sys
from flint import ctx
import actual_remaining_successive_cells as cells
from registered_torus_changed_physical_proof import geometry

if __name__ == '__main__':
    ctx.prec = 188
    cells.actual_selected = geometry
    cells.main()
