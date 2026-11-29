#!/usr/bin/env python3
"""Verify the fixed public software request and bind the complete boundary checker to one run."""
import ast
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import StringIO
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import time


HERE = Path(__file__).resolve().parent
TOPIC = HERE.parent
ROOT = TOPIC.parents[1]
REQUEST = TOPIC / "ci" / "original-krylov-native-v22-software-request.json"
WORKFLOW = ROOT / ".github/workflows/rank2-sha-original-krylov-native-v22-software.yml"
REQUEST_SHA = "ab8ad54cdf924e090d1a951d56214d055fe59201d008ed9cfdbec6143a7b110d"
MANIFEST_SHA = "f709a798f1acfe1bee79bbb7631fa6502b6be2d7f500f628f653c2dff8dfcdf6"
IMAGE = "sagemath/sagemath@sha256:19995db6194f4a4bab18ce9a88556fd15b9ed5e916b4504fefe618a7796ddbdb"
REPOSITORY = "Rogerhu12/math-research-public"
CHECKS = (
    ("check-original-krylov-native-v22.py", "RANK2_KRYLOV_NATIVE_V22_SOFTWARE"),
)
PREFIX = "RANK2_KRYLOV_NATIVE_V22_PUBLIC_SOFTWARE"
THREADS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")
CREDENTIALS = ("GITHUB_TOKEN", "GH_TOKEN", "ACTIONS_RUNTIME_TOKEN", "ACTIONS_ID_TOKEN_REQUEST_TOKEN")
GIB = 1024 ** 3


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


def digest(data):
    return sha256(data).hexdigest()


def require(test, message):
    if not test:
        raise RuntimeError(message)


def emit(marker, data):
    raw = encode(data)
    print(marker + "_RESULT " + raw.decode(), flush=True)
    print(marker + "_SHA256 " + digest(raw), flush=True)


def source_binding():
    require(os.environ.get("GITHUB_ACTIONS") == "true" and
            os.environ.get("GITHUB_REPOSITORY") == REPOSITORY, "Public research Actions required")
    raw = REQUEST.read_bytes()
    require(digest(raw) == REQUEST_SHA, "Changed fixed software request")
    request = json.loads(raw)
    pins = request["source_sha256"]
    require(request["source_files"] == sorted(pins) and len(pins) == 48 and
            request["source_manifest_sha256"] == MANIFEST_SHA == digest(encode(pins)) and
            request["checks"] == [name for name, _ in CHECKS], "Changed fixed source manifest")
    actual = {}
    for name, expected in pins.items():
        require(Path(name).name == name, "Expected a source basename")
        data = (HERE / name).read_bytes()
        actual[name] = digest(data)
        require(actual[name] == expected, "Changed software input " + name)
        if name.endswith(".py"):
            ast.parse(data, filename=name)
    source = os.environ["RANK2_SOURCE_SHA"]
    run = os.environ["RANK2_RUN_ID"]
    attempt = os.environ["RANK2_RUN_ATTEMPT"]
    require(re.fullmatch("[0-9a-f]{40}", source) and run.isdecimal() and attempt.isdecimal() and
            os.environ["RANK2_IMAGE"] == IMAGE, "Incomplete source, run, or image identity")
    return dict(request_id=request["request_id"], request_sha256=digest(raw),
                run_id=run, run_attempt=attempt, repository=REPOSITORY, source=source,
                root_readme_blob=os.environ["RANK2_ROOT_README_SHA"],
                topic_readme_blob=os.environ["RANK2_TOPIC_README_SHA"],
                image=IMAGE, source_file_sha256=actual, source_manifest_sha256=digest(encode(actual)),
                launcher_sha256=digest(Path(__file__).read_bytes()),
                workflow_sha256=digest(WORKFLOW.read_bytes()))


def validate_multichain(receipt):
    manual = receipt["manual"]
    require(receipt["kind"] == "original_short_graph_multichain_software_only" and
            [row["field_degree"] for row in manual] == [1, 2, 2] and
            all(row["actual_chain_lengths"] == [0, 3, 2] and
                row["actual_zero_pivot_nonzero_tail"] is True and
                row["actual_complete_column_popov_return"] is True for row in manual) and
            manual[2]["actual_structure_constants"] == [22, 1] and
            manual[2]["actual_modulus_discriminant"] == 2 and
            manual[2]["actual_ground_field_products_and_inverses_returned"] is True,
            "Missing actual Popov, multichain, or non-binomial field return")
    admitted, declined = receipt["actual_prime_admissions"], receipt["actual_quadratic_original_pairs"]
    require(0 < admitted < 8 and 0 < declined < 8 and
            receipt["full_chart_comparisons"] == admitted + declined == 8 and
            receipt["actual_post_ideal_tamper_rejections"] == 2 and
            receipt["actual_proper_subgraph_rejections"] == 2 and
            receipt["production_geometry_claimed"] is False, "Missing whole ideal comparison or rejection")


def validate_krylov(receipt):
    require(receipt["kind"] == "complete_krylov_boundary_software_only" and
            receipt["original_rank306_geometry_executed"] is False,
            "Unexpected mathematical production claim")
    manual=receipt["manual"]
    require(len(manual)==2 and [m["field_degree"] for m in manual]==[1,2] and
            [m["actual_constant_field_views"] for m in manual]==[2,1],
            "Missing the actual prime and quadratic coefficient fields")
    for row in manual:
        require(row["original_pivot_degrees"]==[2,1,0] and row["actual_chain_lengths"]==[0,1,2] and
                all(row[k] is True for k in ("complete_original_B_and_C_returned",
                    "zero_length_unit_returned","in_range_nonmember_rejected",
                    "out_of_range_degree_rejected")) and
                re.fullmatch("[0-9a-f]{64}",row["complete_H_sha256"]),
                "A complete boundary, actual paired product, or negative check did not return")
    validate_multichain(receipt["complete_old_graph"])
    require(digest(encode(receipt["complete_old_graph"]))==
            receipt["original_complete_graph_result_sha256"],
            "Missing the same actual eight-graph suite")


def validate_native(receipt):
    require(receipt["kind"] == "exact_native_krylov_boundary_software_only" and
            receipt["original_rank306_geometry_executed"] is False,
            "Unexpected native production claim")
    direct = receipt["direct"]
    require(len(direct) == 3 and [r["field_degree"] for r in direct] == [1, 2, 2] and
            direct[0]["modulus"] is None and direct[2]["modulus"] == [7, 28, 1] and
            all(r["exact_boundary_rows"] == 4 and
                all(r[key] is True for key in ("independent_boundary_formula_returned",
                    "independent_full_Sage_products_returned", "high_degree_product_returned",
                    "second_actual_right_view_returned")) for r in direct),
            "Incomplete independent exact native polynomial comparisons")
    usage = receipt["actual_native_usage"]
    require(set(usage) == {"plans", "coordinates", "products", "prime_products", "quadratic_products"} and
            all(isinstance(value, int) and value > 0 for value in usage.values()) and
            usage["products"] == usage["prime_products"] + usage["quadratic_products"],
            "An actual native field or kernel was not used")
    binding = receipt["binding"]
    backend = binding["backend"]
    pins = json.loads(REQUEST.read_bytes())["source_sha256"]
    names = ("original_krylov_boundary_native_v22.pyx", "original_krylov_boundary_native_binding_v22.py")
    require(binding["source_sha256"] == {name: pins[name] for name in names} and
            binding["mathematical_instances_executed_by_preparation"] == 0 and
            binding["original_v21_gate_body_changed"] is False and
            binding["original_v21_boundary_formula_changed"] is False and
            binding["coefficient_fields_identified"] is False and
            backend["kind"] == "exact-full-original-boundary-convolution" and
            backend["original_constant_degrees"] == [1, 2] and
            backend["all_input_coefficients_round_tripped"] is True and
            backend["original_quadratic_generator_retained"] is True and
            backend["scalar_projection_used"] is False and backend["fractional_solve_used"] is False and
            backend["polynomial_quotient"] == "exact division by the specified chain monomial",
            "Changed full native coefficient fields, sources, or mathematical gates")
    validate_krylov(receipt["legacy_boundary"])
    require(digest(encode(receipt["legacy_boundary"])) == receipt["legacy_boundary_sha256"],
            "The complete unchanged legacy checks did not return in this same run")


def unique_line(lines, prefix):
    marker = prefix.encode() + b" "
    matches = [line[len(marker):] for line in lines if line.startswith(marker)]
    require(len(matches) == 1, "Missing or duplicated line " + prefix)
    return matches[0]


def receipt_from(stream, prefix):
    lines = stream.splitlines()
    body = unique_line(lines, prefix + "_RESULT")
    reported = unique_line(lines, prefix + "_SHA256")
    require(reported == digest(body).encode(), "Unbound complete result " + prefix)
    result = json.loads(body)
    require(body == encode(result), "Non-canonical full result " + prefix)
    return result, digest(body), len(body)


def checker_record(name, marker, stream):
    receipt, hashed, size = receipt_from(stream, marker)
    if name == CHECKS[0][0]:
        validate_native(receipt)
    else:
        raise RuntimeError("Unreviewed checker path")
    return dict(check_script=name, fixture_result=receipt, fixture_result_sha256=hashed,
                fixture_result_bytes=size, checker_output_bytes=len(stream), checker_output_sha256=digest(stream))


def execute():
    binding = source_binding()
    # Sage 10.6 sage-env resets OPENBLAS_NUM_THREADS to 1. Restore the
    # already inspected four-thread request before importing either fixture.
    # Record only this allowlist; never print values of credential variables.
    before = dict(thread_counts={t: os.environ.get(t) for t in THREADS},
                  credential_keys_present={t: t in os.environ for t in CREDENTIALS},
                  numpy_preloaded="numpy" in sys.modules)
    print(PREFIX + "_RUNTIME_BEFORE " + encode(before).decode(), flush=True)
    require(not before["numpy_preloaded"] and
            not any(before["credential_keys_present"].values()),
            "The numerical backend was already loaded or host credentials entered the container")
    for thread in THREADS:
        os.environ[thread] = "4"
    runtime = dict(before=before, thread_counts={t: os.environ.get(t) for t in THREADS},
                   numpy_preloaded="numpy" in sys.modules,
                   credential_keys_present={t: t in os.environ for t in CREDENTIALS})
    require(all(os.environ.get(t) == "4" for t in THREADS) and
            all(t not in os.environ for t in CREDENTIALS), "Incorrect isolated execution environment")
    emit(PREFIX + "_RUNTIME", runtime)
    print(PREFIX + "_SELECTOR " + encode(binding).decode(), flush=True)
    records = []
    started = time.monotonic()
    for name, marker in CHECKS:
        output = StringIO()
        try:
            with redirect_stdout(output), redirect_stderr(output):
                runpy.run_path(str(HERE / name), run_name="__main__")
        finally:
            data = output.getvalue().encode("utf-8")
            print(PREFIX + "_BEGIN " + name, flush=True)
            sys.stdout.buffer.write(data)
            sys.stdout.buffer.flush()
            print(PREFIX + "_END " + name, flush=True)
        require(data.endswith(b"\n"), "Incomplete checker output")
        records.append(checker_record(name, marker, data))
    require(binding == source_binding(), "Software sources changed within the complete checker execution")
    emit(PREFIX + "_PUBLIC", dict(binding=binding, runtime=runtime, checkers=records, status="PASS",
        elapsed_seconds=time.monotonic() - started, same_container=True, time_budget_seconds=420,
        cpu_limit=4, memory_limit_gib=16, swap_inclusive_limit_gib=16,
        original_rank306_geometry_executed=False, heavy_producer_executed=False))


def host_contract():
    binding = source_binding()
    container = json.load(sys.stdin)[0]
    config, host = container["Config"], container["HostConfig"]
    names = dict(item.split("=", 1) for item in config["Env"])
    launches = ["-python", str(Path(__file__).resolve().relative_to(ROOT)), "--execute"]
    require(config["Image"] == IMAGE and config["Entrypoint"] == ["/usr/bin/sage"] and
            config["Cmd"] == launches and config["WorkingDir"] == "/work" and not config["Tty"] and
            host["NetworkMode"] == "none" and host["Init"] is True and
            host["NanoCpus"] == 4_000_000_000 and host["Memory"] == host["MemorySwap"] == 16 * GIB,
            "Unexpected Docker execution or resource configuration")
    mounts = [m for m in container["Mounts"] if m["Destination"] == "/work"]
    require(len(mounts) == 1 and mounts[0]["Type"] == "bind" and mounts[0]["RW"] is False and
            Path(mounts[0]["Source"]).resolve() == ROOT and
            not any(m["Destination"].startswith("/work/") for m in container["Mounts"]),
            "Expected the complete read-only source checkout")
    fixed_env = ("GITHUB_ACTIONS", "GITHUB_REPOSITORY", "RANK2_SOURCE_SHA", "RANK2_RUN_ID",
                 "RANK2_RUN_ATTEMPT", "RANK2_ROOT_README_SHA", "RANK2_TOPIC_README_SHA", "RANK2_IMAGE")
    require(all(names.get(t) == os.environ[t] for t in fixed_env) and
            all(names.get(t) == "4" for t in THREADS) and
            all(t not in names for t in CREDENTIALS), "Unexpected container provenance or credentials")
    require(container["Id"] == os.environ["RANK2_DOCKER_ID"], "Docker container identity changed")
    emit(PREFIX + "_CONTRACT", dict(docker_id=container["Id"], binding=binding,
        actual_nano_cpus=host["NanoCpus"], actual_memory_bytes=host["Memory"],
        actual_memory_swap_bytes=host["MemorySwap"], actual_network=host["NetworkMode"],
        source_mount_read_only=True, host_credentials_absent=True, thread_counts={t: names[t] for t in THREADS},
        actual_entrypoint=config["Entrypoint"], actual_arguments=config["Cmd"], software_timeout_seconds=420))


def host_after():
    # The raw complete attached stream is preserved even if either checker aborts.
    stream = sys.stdin.buffer.read()
    sys.stdout.buffer.write(stream)
    sys.stdout.buffer.flush()
    envelope, hashed, size = receipt_from(stream, PREFIX + "_PUBLIC")
    binding = source_binding()
    require(unique_line(stream.splitlines(), PREFIX + "_SELECTOR") == encode(binding) and
            envelope["binding"] == binding and envelope["status"] == "PASS" and
            envelope["original_rank306_geometry_executed"] is False and
            envelope["heavy_producer_executed"] is False and envelope["same_container"] is True and
            (envelope["time_budget_seconds"], envelope["cpu_limit"], envelope["memory_limit_gib"],
             envelope["swap_inclusive_limit_gib"]) == (420, 4, 16, 16),
            "Host and container returned different source or resource bindings")
    runtime, runtime_hash, runtime_bytes = receipt_from(stream, PREFIX + "_RUNTIME")
    require(runtime == envelope["runtime"] and
            unique_line(stream.splitlines(), PREFIX + "_RUNTIME_BEFORE") == encode(runtime["before"]) and
            runtime["numpy_preloaded"] is False and runtime["before"]["numpy_preloaded"] is False and
            not any(runtime["credential_keys_present"].values()) and
            not any(runtime["before"]["credential_keys_present"].values()) and
            runtime["thread_counts"] == {t: "4" for t in THREADS},
            "The actual before-import thread restoration or credential boundary changed")
    rows = []
    for name, marker in CHECKS:
        begin = (PREFIX + "_BEGIN " + name + "\n").encode()
        end = (PREFIX + "_END " + name + "\n").encode()
        require(stream.count(begin) == stream.count(end) == 1, "Changed checker output boundaries")
        entry = checker_record(name, marker, stream.split(begin, 1)[1].split(end, 1)[0])
        require(receipt_from(stream, marker)[1] == entry["fixture_result_sha256"],
                "Unexpected duplicate or unbound checker receipt")
        rows.append(entry)
    require(rows == envelope["checkers"], "Independent full host outputs and combined envelope differ")
    docker_id = os.environ["RANK2_DOCKER_ID"]
    status = subprocess.check_output(["docker", "wait", docker_id], text=True, timeout=20).strip()
    require(status == "0", "The inspected Docker container did not exit successfully")
    emit(PREFIX + "_HOST", dict(status="PASS", docker_id=docker_id, container_exit_code=int(status),
        source=binding["source"], run_id=binding["run_id"], run_attempt=binding["run_attempt"],
        complete_attached_stream_bytes=len(stream), complete_attached_stream_sha256=digest(stream),
        runtime_result_bytes=runtime_bytes, runtime_result_sha256=runtime_hash,
        public_result_bytes=size, public_result_sha256=hashed, verified_source_count=len(binding["source_file_sha256"]),
        complete_fixture_result_sha256=[r["fixture_result_sha256"] for r in rows],
        complete_checker_output_sha256=[r["checker_output_sha256"] for r in rows]))


if __name__ == "__main__":
    commands = {"--host-contract": host_contract, "--host-after": host_after, "--execute": execute}
    require(len(sys.argv) == 2 and sys.argv[1] in commands, "Select one fixed software-check stage")
    commands[sys.argv[1]]()
