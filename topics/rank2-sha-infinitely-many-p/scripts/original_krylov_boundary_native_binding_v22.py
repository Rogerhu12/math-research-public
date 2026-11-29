"""Install exact native kernels underneath every unchanged v21 full-return gate."""
import os
if (os.environ.get("GITHUB_ACTIONS") != "true" or
        os.environ.get("GITHUB_REPOSITORY") != "Rogerhu12/math-research-public"):
    raise SystemExit("Run only in the named public research Actions.")

import hashlib
from pathlib import Path
import original_krylov_boundary_rows as boundary

HERE = Path(__file__).resolve().parent
SOURCE_DEPENDENCIES = (
    "original_krylov_boundary_native_v22.pyx",
    "original_krylov_boundary_native_binding_v22.py",
)
LEGACY_PLAN = boundary.BoundaryPlan
LEGACY_PRODUCTS = boundary.CompleteRowProducts
NATIVE = None
INSTALLED = False
COUNTS = {"plans": 0, "coordinates": 0, "products": 0, "prime_products": 0,
          "quadratic_products": 0}


def prepare_backend():
    global NATIVE
    if NATIVE is None:
        from sage.misc.cython import cython_import
        NATIVE = cython_import(str(HERE / SOURCE_DEPENDENCIES[0]),
            verbose=0, compile_message=False, use_cache=True, annotate=False,
            sage_namespace=False, create_local_c_file=False, create_local_so_file=False)
    return dict(source_sha256={name: hashlib.sha256((HERE/name).read_bytes()).hexdigest()
                               for name in SOURCE_DEPENDENCIES},
                backend=NATIVE.backend_metadata(),
                mathematical_instances_executed_by_preparation=0)


class NativePlan(LEGACY_PLAN):
    def __init__(self, ring, degrees, eta, rows):
        super().__init__(ring, degrees, eta, rows)
        prepare_backend()
        self.native = NATIVE.NativeBoundaryPlan(ring, self.degrees, self.eta, self.rows)
        COUNTS["plans"] += 1

    def coordinates(self, source):
        result = self.native.coordinates(source)
        COUNTS["coordinates"] += 1
        return result


class NativeProducts:
    def __init__(self, B):
        self.B = B if B.is_immutable() else boundary.outer.freeze_matrix(B)
        self.ring = self.B.base_ring()
        prepare_backend()
        self.native = NATIVE.PolynomialStore(self.ring, self.B)

    def __call__(self, row):
        result = NATIVE.whole_row_product(row, self.native)
        COUNTS["products"] += 1
        key = "prime_products" if self.ring.base_ring().degree() == 1 else "quadratic_products"
        COUNTS[key] += 1
        return result


def install_kernels():
    global INSTALLED
    metadata = prepare_backend()
    if INSTALLED:
        raise RuntimeError("The exact boundary kernels were already installed.")
    if boundary.BoundaryPlan is not LEGACY_PLAN or boundary.CompleteRowProducts is not LEGACY_PRODUCTS:
        raise RuntimeError("A different boundary implementation is already installed.")
    boundary.BoundaryPlan = NativePlan
    boundary.CompleteRowProducts = NativeProducts
    INSTALLED = True
    return dict(metadata, original_v21_gate_body_changed=False,
                original_v21_boundary_formula_changed=False,
                coefficient_fields_identified=False)


def bind():
    metadata = install_kernels()
    metadata["original_binding"] = boundary.bind()
    return metadata


def audit():
    if not INSTALLED or boundary.BoundaryPlan is not NativePlan or boundary.CompleteRowProducts is not NativeProducts:
        raise RuntimeError("The actual native boundary classes are not installed.")
    return dict(COUNTS)
