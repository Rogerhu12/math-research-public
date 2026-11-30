"""Check that the nested mounting compiler really binds independently verified source checks before issuing a receipt."""
import hashlib
import importlib.util
import inspect
from pathlib import Path
from types import SimpleNamespace


HERE=Path(__file__).resolve().parent
MODEL="13ad08d7026a734c846d7fa6261bb1a3d6c75288ad6f5ab205b70c0c1dadf192"
REAL_CERTIFIER="3c0eea0822969f044b47e84da770b3b7314af1098f33d2e6ad7abf62ad0fbf2c"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(name,expected):
    p=HERE/(name+".py")
    if digest(p)!=expected:raise ValueError(("Different source",name))
    spec=importlib.util.spec_from_file_location(name,p)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


def certify():
    report={}
    report.update(reduced_arm_proof_source=digest(__file__),remaining=0)
    return report


def main():
    model=load("3f95_strong_actual_short_arm_model",MODEL)
    actual=load("3f95_strong_reduced_arm_geometry",REAL_CERTIFIER)
    if inspect.getsource(actual.certify).count("report.update(reduced_arm_proof_source=digest(__file__),")!=1:
        raise ValueError("The complete proof does not have the expected unique final composition")
    for material in ("fixture1","fixture2"):
        checks=dict(source=MODEL,material_chart=material,complete_metric="example")
        R=SimpleNamespace(certify=certify,__file__=__file__,digest=digest)
        model.mount(R,dict(complete_metric_SHA256="example"),checks)
        r=R.certify()
        if r!={"remaining":0,"reduced_arm_proof_source":digest(__file__),"actual_mounted_input":checks,"actual_mount_source":MODEL}:
            raise ArithmeticError(("The mathematical input was not stored during proof compilation",material))
    print("Bound two distinct fixture material checks inside emitted proof; original physical field not reconstructed.")


if __name__=="__main__":main()
