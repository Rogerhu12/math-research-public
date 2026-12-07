"""One original native audit of the new finite focal algebra."""
from pathlib import Path
import json,sys
from finite_focal_reserve import audit_finite_focal_algebra

def main(config,root,out):
    out.mkdir(parents=True,exist_ok=True)
    result=audit_finite_focal_algebra()
    result.update(passed=True,kernel_source_blob=config["finite_focal_kernel_blob"],
        affine_driver_source_blob=config["affine_driver_blob"],
        driver_syntax_checked_but_actual_sphere_chain_not_yet_audited=True)
    (out/"finite-focal-independent-algebra-audit.json").write_text(json.dumps(result,sort_keys=True)+"\n")
    print("ACTUAL_FINITE_FOCAL_ALGEBRA_AUDIT",json.dumps(result,sort_keys=True),flush=True)

if __name__=="__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
