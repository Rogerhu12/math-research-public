"""First official exact check of the prescribed R932 world and all endpoint comparisons."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

from r885_complete_named_scientific_operands import Book, put, raw, sha


def exact(value):
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {key: exact(item) for key, item in value.items()}
    if isinstance(value, (tuple, list)):
        return [exact(item) for item in value]
    return value


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True, type=Path)
    ap.add_argument("--request-path", required=True, type=Path)
    args = ap.parse_args()
    root = Path("r932-source-certificate-state")
    root.mkdir(exist_ok=True)
    request_bytes = args.request_path.read_bytes()
    request = json.loads(request_bytes)
    config = json.loads(args.config.read_bytes())
    if request["source_sha256"][str(args.config)] != sha(args.config.read_bytes()):
        raise ValueError("different registered certificate input")
    if config["upper_corner"] != ["1/50", "1/250", "3/1000"] or config["ordered_count"] != 676:
        raise ValueError("different port envelope or pair inventory")
    identity = sha(raw([config, request["source_sha256"]]))
    book = Book(root, identity, config["seconds"])
    (root/"actual-request.json").write_bytes(request_bytes)
    put(root/"parameters.json", config)
    destination = root/"all-ordered-slice-bounds.json"
    initial = [config["operation"], config["upper_corner"]]
    status = dict(identity=identity, complete=False, next=initial,
                  full_common_metric_established=False, exploratory_prior=config["provenance"])
    put(root/"final.json", status)

    captured = []

    def capture_slices(table):
        pairs = table["squared_bounds"]
        if len(table["bands"]) != 26 or [(i,j) for _,i,j in pairs] != [
                (i,j) for i in range(26) for j in range(26)]:
            raise ArithmeticError("ordered slice inventory differs")
        captured.append(exact(table))

    def compute():
        # Material initialization and every exact certificate operation occur in this charged call.
        from r932_complete_slices_and_rigid_inertia_of_the_marked_solids import moments
        result = exact(moments(*config["upper_corner"], capture_slices))
        return result

    try:
        result = book.unit(initial[0], initial[1], compute)
        put(root/"all-exact-geometry-and-inertia.json", result)
        if captured:
            put(destination, captured[0])
        elif not destination.exists():
            put(destination, result["reference"]["slice_bounds"])
        if json.loads(destination.read_bytes()) != result["reference"]["slice_bounds"]:
            raise ValueError("the saved 676-row table differs from the paid original")
        selected = {name: result[name] for name in (
            "unmarked_mx_lower", "added_cap_horizontal_x_moment_lower",
            "endpoint_centered_inertia_difference_lower", "area_upper",
            "thin_tube_volume_per_width_upper", "rigid_endpoint_hausdorff_lower")}
        geometry = result["reference"]
        selected.update({k: geometry[k] for k in (
            "reference_normal_radius","diameter_upper","opposing_waist_lower","grip")})
        status.update(complete=True, next=None, selected=selected, ordered_pairs=676,
                      table_sha256=sha(destination.read_bytes()),
                      result_sha256=sha((root/"all-exact-geometry-and-inertia.json").read_bytes()))
    except Exception as exc:
        if captured and not destination.exists():
            put(destination, captured[0])
        status.update(error=type(exc).__name__+": "+str(exc), next=book.next)
        raise
    finally:
        status.update(new_units=book.new, retained_reads=book.old,
                      exclusive_scientific_ns=book.ns, book_io_ns=book.io)
        put(root/"final.json", status)
        print("R932_EXACT_SOURCE_CERTIFICATE", raw(status).decode(), flush=True)


if __name__ == "__main__":
    main()
