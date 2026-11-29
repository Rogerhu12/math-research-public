#!/usr/bin/env python3
"""Host provenance for the same full original shadow with verified native boundary kernels.

Only the existing public PASS reader receives the workflow read token.  The
mathematical process is offline, has a read-only source mount, and writes no
recomputable data file.  This launcher performs no mathematics.
"""
import argparse
import hashlib
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path
from original_shadow_receipt_tools import canonical, digest, add_pinned_arguments, pinned_request

REPOSITORY = "Rogerhu12/math-research-public"
IMAGE = "sagemath/sagemath@sha256:19995db6194f4a4bab18ce9a88556fd15b9ed5e916b4504fefe618a7796ddbdb"
TOPIC = Path("topics/rank2-sha-infinitely-many-p")
REQUEST = TOPIC/"ci/original-krylov-native-shadow-v22-request.json"
WORKFLOW = Path(".github/workflows/rank2-sha-original-krylov-native-shadow-v22.yml")
HERE = Path(__file__).resolve().parent


RUNTIME_PREFIX = b"RANK2_KRYLOV_NATIVE_V22_PRODUCTION_RUNTIME"
THREADS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")
CREDENTIALS = ("GITHUB_TOKEN", "GH_TOKEN", "ACTIONS_RUNTIME_TOKEN", "ACTIONS_ID_TOKEN_REQUEST_TOKEN")


def read_actual_runtime(stream):
    # The producer emits these three bounded lines before all mathematical imports.
    # The unbuffered pipe leaves every later byte available for the live stdout relay.
    def payload(suffix):
        prefix = RUNTIME_PREFIX + suffix
        line = stream.readline(4097)
        sys.stdout.buffer.write(line)
        sys.stdout.buffer.flush()
        if len(line) > 4096 or not line.endswith(b"\n") or not line.startswith(prefix):
            raise RuntimeError("Missing or malformed initial producer runtime record")
        return line[len(prefix):-1]

    before_raw = payload(b"_BEFORE ")
    runtime_raw = payload(b"_RESULT ")
    reported_hash = payload(b"_SHA256 ").decode("ascii")
    runtime = json.loads(runtime_raw)
    before = json.loads(before_raw)
    keys = {"thread_counts", "credential_keys_present", "numpy_preloaded"}
    if (set(runtime) != keys | {"before"} or set(before) != keys or
            runtime["before"] != before or before_raw != canonical(before).encode() or
            runtime_raw != canonical(runtime).encode() or
            hashlib.sha256(runtime_raw).hexdigest() != reported_hash):
        raise RuntimeError("The producer runtime binding or canonical digest changed")
    for record in (before, runtime):
        if (set(record["credential_keys_present"]) != set(CREDENTIALS) or
                any(record["credential_keys_present"][key] is not False for key in CREDENTIALS) or
                record["numpy_preloaded"] is not False or set(record["thread_counts"]) != set(THREADS)):
            raise RuntimeError("The actual runtime records do not establish an isolated before-import state")
    if runtime["thread_counts"] != {key: "4" for key in THREADS}:
        raise RuntimeError("The actual before-import four-thread restoration failed")
    return dict(runtime=runtime, runtime_result_bytes=len(runtime_raw), runtime_result_sha256=reported_hash)


def read_g14(stream, expected, source, run, attempt, runtime):
    def payload(suffix):
        marker = b"RANK2_DEGREE_BLOCK_G14_" + suffix + b" "
        line = stream.readline(8193)
        sys.stdout.buffer.write(line)
        sys.stdout.buffer.flush()
        if len(line) > 8192 or not line.endswith(b"\n") or not line.startswith(marker):
            raise RuntimeError("Missing or malformed current paired software receipt")
        return line[len(marker):-1]
    raw = payload(b"RESULT")
    reported = payload(b"SHA256").decode("ascii")
    result = json.loads(raw)
    require_keys = ("source", "run_id", "run_attempt", "actual_runtime_sha256", "block_sha256",
                    "actual_binder_sha256", "original_returns_sha256")
    values = (source, run, attempt, runtime["runtime_result_sha256"],
              expected["original_degree_block_rectangular.py"], expected["original_degree_block_binding.py"],
              expected["original_descended_pencil_returns.py"])
    assert tuple(result[key] for key in require_keys) == values
    assert raw == canonical(result).encode() and hashlib.sha256(raw).hexdigest() == reported
    assert result["stage"] == "whole paired physical software returned"
    assert result["original_rank306_computed_by_fixture"] is False
    cases = result["cases"]
    assert [item["field_degree"] for item in cases] == [1,2]
    for item in cases:
        assert item["input_rows"] == [5,3] and item["source_ranks"] == [2,1]
        assert item["independent_determinant_degrees"] == [1,1] and item["exact_attached_multipliers"] == [1,3]
        assert item["all_paired_rows_returned"] is True and item["actual_degree_rounds"] >= 2
        assert len(item["refusals"]) == 4 and all(x is True for x in item["refusals"])
        for key in ("actual_source_sha256", "actual_square_pair_sha256", "actual_reciprocal_pair_sha256"):
            assert len(item[key]) == 2 and all(len(x) == 64 and not set(x)-set("0123456789abcdef") for x in item[key])
    return dict(actual_software_g14_sha256=reported, actual_software_g14_bytes=len(raw))


def progress(stage, **kw):
    print("RANK2_TRIANGULAR_ARTINIAN_HOST "+canonical(dict(stage=stage, **kw)),
          file=sys.stderr, flush=True)


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def request_arguments(root):
    raw = (root/REQUEST).read_bytes()
    assert len(raw) <= 32768
    obj = json.loads(raw)
    assert set(obj) == {"schema", "prime", "first", "packet", "phase", "trace_method",
                        "q_precision", "batch_size", "kernel_method", "linear_algebra", "run_api_preflight",
                        "source_sha256", "workflow_sha256"}
    assert obj["schema"] == "rank2-original-triangular-artinian-request/v22"
    assert type(obj["prime"]) is int and obj["prime"] in (29, 41)
    cli = ["--prime", str(obj["prime"])]
    keys = ("job", "run", "run_head", "source", "result_sha256")
    for stem in ("first", "packet"):
        pin = obj[stem]
        assert isinstance(pin, dict) and set(pin) == set(keys)
        for key in keys:
            if key in ("job", "run"):
                assert type(pin[key]) is int and pin[key] > 0
            else:
                assert isinstance(pin[key], str)
            cli += ["--"+stem+"-"+key.replace("_", "-"), str(pin[key])]
        assert pin["source"] == pin["run_head"]
    parser = argparse.ArgumentParser(add_help=False, allow_abbrev=False)
    add_pinned_arguments(parser)
    checked = pinned_request(parser.parse_args(cli))
    assert obj["phase"] == "shadow"
    assert obj["linear_algebra"] == "complete-krylov-native-paired-original-shadow-v22"
    assert type(obj["run_api_preflight"]) is bool
    assert (obj["prime"], obj["q_precision"], obj["batch_size"], obj["kernel_method"],
            obj["run_api_preflight"]) == (29, 2453, 64, "minimal", False)
    assert obj["trace_method"] in ("artinian",)
    assert type(obj["q_precision"]) is int and obj["q_precision"] >= 2453
    assert type(obj["batch_size"]) is int and obj["batch_size"] > 0
    assert obj["kernel_method"] in ("minimal", "hermite")
    extra = ["--phase", obj["phase"], "--trace-method", obj["trace_method"],
             "--q-precision", str(obj["q_precision"]),
             "--batch-size", str(obj["batch_size"]), "--kernel-method", obj["kernel_method"]]
    if obj["run_api_preflight"]:
        extra.append("--run-api-preflight")
    checked.update({key:obj[key] for key in ("phase", "trace_method", "q_precision", "batch_size", "kernel_method", "linear_algebra", "run_api_preflight")})
    expected_sources = obj["source_sha256"]
    assert isinstance(expected_sources, dict) and len(expected_sources) == 112
    assert all(isinstance(k, str) and isinstance(v, str) and len(v) == 64
               and set(v) <= set("0123456789abcdef")
               for k, v in expected_sources.items())
    workflow_hash = obj["workflow_sha256"]
    assert isinstance(workflow_hash, str) and len(workflow_hash) == 64
    assert set(workflow_hash) <= set("0123456789abcdef")
    return cli, checked, hashlib.sha256(raw).hexdigest(), extra, expected_sources, workflow_hash


def main():
    if (os.environ.get("GITHUB_ACTIONS") != "true" or
            os.environ.get("GITHUB_REPOSITORY") != REPOSITORY):
        raise SystemExit("Use only the public repository Actions host.")
    root = Path(os.environ["GITHUB_WORKSPACE"]).resolve()
    assert HERE == root/TOPIC/"scripts"
    source = git(root, "rev-parse", "HEAD")
    assert source == os.environ["GITHUB_SHA"] and len(source) == 40
    run, attempt = os.environ["GITHUB_RUN_ID"], os.environ["GITHUB_RUN_ATTEMPT"]
    assert run.isdecimal() and attempt.isdecimal()
    cli, request, request_hash, extra, expected_sources, workflow_hash = request_arguments(root)
    names = (
        "launch-original-triangular-artinian-shadow.py",
        "produce-original-triangular-artinian-shadow.py",
        "produce-original-linear-fiber-artinian-shadow.py",
        "original_linear_fiber_frobenius.py",
        "original_pair_reset_row_reduction.py", "original_quadratic_norm_field.py",
        "original_triangular_artinian_values.py", "original_triangular_preimage_tools.py",
        "original_polynomial_row_reduction.py", "original_degree_bounded_row_reduction.py",
        "original_ys_equation_transport.py", "original_ys_geometry_transport.py",
        "original_full_w_basis_transport.py", "original_w_ideal_transport.py",
        "original_miller_batch_units.py",
        "original_ys_integral_image_tools.py",
        "original_ys_scalar_colon_tools.py",
        "launch-original-artinian-shadow.py", "produce-original-artinian-shadow.py",
        "produce-original-cube-section-fractions.py", "original_cube_compact_sections.py",
        "original_ys_artinian_norm_tools.py", "original_ys_exact_reuse.py", "original_ys_fraction_bridge.py", "original_ys_artinian_shadow_consumer.py",
        "original_affine_fast_operations.py", "original_section_ring_embedding.py",
        "original_ys_divisor_ideal_tools.py", "original_ys_closed_point_tools.py",
        "original_ys_local_value_tools.py", "original_shadow_relative_six_tools.py",
        "original_shadow_coefficient_tools.py", "original_shadow_tate_trace_tools.py",
        "original_affine_multiplication.py", "produce-original-y-affine-normalization.py",
        "produce-original-y-colon-apery.py", "produce-original-y-global-section-and-ys.py",
        "produce-original-tuv-section-fractions.py",
        "produce-original-map-section-fractions.py", "section_quotient_algebra.py",
        "read-original-shadow-pass-receipts.py", "original_shadow_receipt_tools.py",
        "produce-original-shadow-local-input.py", "original_good_prime_germ_tools.py",
        "check-r873-original-cm-petersson-degree.py", "original_low_weight_cm_tools.py",
        "produce-r917-original-global-rr-q-lattice.py", "original_pari_m2_basis.py",
        "original_shadow_coordinate_tools.py")
    names = names + ("launch-original-projector-artinian-shadow.py",
                     "produce-original-projector-artinian-shadow.py",
                     "original_projector_hermite.py")
    names = names + ("launch-original-native-row-artinian-shadow.py",
                     "produce-original-native-row-artinian-shadow.py",
                     "original_native_pair_reset.py",
                     "original_native_polynomial_rows.pyx")
    names = names + ("launch-original-complete-quadratic-shadow.py",
                     "produce-original-complete-quadratic-shadow.py",
                     "original_complete_quadratic_returns.py",
                     "original_complete_quadratic_polynomials.pyx")
    names = names + (
        "launch-original-scalar-filtration-shadow.py",
        "produce-original-scalar-filtration-shadow.py",
        "original_native_complete_return_binding.py",
        "original_current_idempotent_square.py",
        "original_scalar_base_divisor_support.py",
    )
    names = names + (
        "launch-original-same-denominator-hermite-shadow.py",
        "produce-original-same-denominator-hermite-shadow.py",
        "original_scalar_primary_return.py",
        "original_function_field_denominator_return.py",
    )
    names = names + (
        "original_row_operation_right_return.py",
        "original_cyclic_denominator_return.py",
        "original_streamed_denominator_return.py",
        "original_adaptive_dixon_solver.py",
        "original_adaptive_scalar_graph.py",
        "launch-original-adaptive-scalar-graph-shadow-v17.py",
        "produce-original-adaptive-scalar-graph-shadow-v17.py",
    )
    names += (
        "original_short_graph_field.py",
        "original_short_graph_kernel.py",
        "original_short_graph_popov.py",
        "original_short_graph_multichain.py",
        "original_short_graph_outer.py",
        "original_short_graph_global.py",
        "original_short_graph_production_binding.py",
        "launch-original-short-global-graph-shadow-v18.py",
        "produce-original-short-global-graph-shadow-v18.py",
    )
    names += (
        "original_descended_pencil_binding.py",
        "original_descended_pencil_kernel.py",
        "original_descended_pencil_physical.py",
        "original_descended_pencil_returns.py",
        "original_descended_pencil_sections.py",
        "original_direct_scalar_fraction_graph.py",
        "original_shadow_local_divisor_tools.py",
        "check-original-descended-pencil.py",
        "launch-original-descended-pencil-scalar-shadow-v19.py",
        "produce-original-descended-pencil-scalar-shadow-v19.py",
    )
    assert len(names) == len(set(names)) == 95
    assert digest({name:expected_sources[name] for name in names}) == "5dfa6a0e3cc3420f710b80ef10401acf275c843088e27de7de72184ad5ca3e76"
    names += ("original_degree_block_rectangular.py", "original_degree_block_binding.py",
              "launch-original-degree-block-pencil-shadow-v20.py", "produce-original-degree-block-pencil-shadow-v20.py")
    assert len(names) == len(set(names)) == 99
    assert digest({name:expected_sources[name] for name in names}) == "6c693315ca89a5a174bade19214ecf58e43f16a3d24880c6c8773aa18525bc35"
    names += ("original_krylov_boundary_rows.py", "check-original-krylov-boundary-rows.py",
              "launch-original-krylov-boundary-shadow-v21.py", "produce-original-krylov-boundary-shadow-v21.py")
    assert len(names) == len(set(names)) == 103
    assert digest({name:expected_sources[name] for name in names}) == "025277e4e00084b4372f8601b17155b4fbe1436cb38d0f9d80b404c08b5f64a1"
    names += (
        "check-original-adaptive-scalar-graph.py",
        "check-original-krylov-native-v22.py",
        "check-original-short-global-graph.py",
        "check-original-short-graph-multichain.py",
        "original_krylov_boundary_native_binding_v22.py",
        "original_krylov_boundary_native_v22.pyx",
        "produce-original-adaptive-scalar-graph-shadow.py",
        "launch-original-krylov-native-shadow-v22.py",
        "produce-original-krylov-native-shadow-v22.py",
    )
    assert len(names) == len(set(names)) == 112
    native_software_sources = (
        "check-original-adaptive-scalar-graph.py",
        "check-original-krylov-boundary-rows.py",
        "check-original-krylov-native-v22.py",
        "check-original-short-global-graph.py",
        "check-original-short-graph-multichain.py",
        "original_adaptive_dixon_solver.py",
        "original_adaptive_scalar_graph.py",
        "original_affine_fast_operations.py",
        "original_affine_multiplication.py",
        "original_complete_quadratic_polynomials.pyx",
        "original_complete_quadratic_returns.py",
        "original_current_idempotent_square.py",
        "original_cyclic_denominator_return.py",
        "original_degree_bounded_row_reduction.py",
        "original_full_w_basis_transport.py",
        "original_function_field_denominator_return.py",
        "original_krylov_boundary_native_binding_v22.py",
        "original_krylov_boundary_native_v22.pyx",
        "original_krylov_boundary_rows.py",
        "original_native_complete_return_binding.py",
        "original_polynomial_row_reduction.py",
        "original_projector_hermite.py",
        "original_row_operation_right_return.py",
        "original_scalar_base_divisor_support.py",
        "original_scalar_primary_return.py",
        "original_section_ring_embedding.py",
        "original_short_graph_field.py",
        "original_short_graph_global.py",
        "original_short_graph_kernel.py",
        "original_short_graph_multichain.py",
        "original_short_graph_outer.py",
        "original_short_graph_popov.py",
        "original_streamed_denominator_return.py",
        "original_triangular_artinian_values.py",
        "original_triangular_preimage_tools.py",
        "original_w_ideal_transport.py",
        "original_ys_artinian_norm_tools.py",
        "original_ys_closed_point_tools.py",
        "original_ys_divisor_ideal_tools.py",
        "original_ys_integral_image_tools.py",
        "original_ys_local_value_tools.py",
        "original_ys_scalar_colon_tools.py",
        "produce-original-adaptive-scalar-graph-shadow.py",
        "produce-original-complete-quadratic-shadow.py",
        "produce-original-native-row-artinian-shadow.py",
        "produce-original-projector-artinian-shadow.py",
        "produce-original-scalar-filtration-shadow.py",
        "section_quotient_algebra.py",
    )
    assert len(native_software_sources) == len(set(native_software_sources)) == 48
    native_software_manifest = digest({name:expected_sources[name] for name in native_software_sources})
    assert native_software_manifest == "f709a798f1acfe1bee79bbb7631fa6502b6be2d7f500f628f653c2dff8dfcdf6"
    native_software_witness = {
        "source": "86535e20039ca1e87086c926286cc2adbd9b7a47",
        "run": 46264245823,
        "job": 141350525537,
        "fixture_sha256": "458afe187f2ecf9d822a0bd801f7c1b0a099ab42cb16cfac4ec6d2ddde9b1f7a",
        "public_sha256": "ff9990de74379c967eb2640e11614f204097a217811be17bec936c6e9d47c711",
        "host_sha256": "2821892060acd5bcb7cd54309606a8be0c33cadae63e7d5b331a80a4d8ad7c1c",
        "source_manifest_sha256": "f709a798f1acfe1bee79bbb7631fa6502b6be2d7f500f628f653c2dff8dfcdf6",
        "workflow_sha256": "7f39eb9a5eefd77161c63d52d196b49f8e0709d57f6427cb90b4e2f3791c308e",
        "launcher_sha256": "d6d9eb583408c39aab92ff9d7cef5a95950b874b927292ffbb6c3ca715cedcad"
    }
    assert set(expected_sources) == set(names)
    files = [TOPIC/"scripts"/name for name in names]+[
        REQUEST, WORKFLOW, Path("README.md"), TOPIC/"README.md"]
    assert not git(root, "status", "--porcelain", "--", *map(str, files))
    hashes = {str(p):hashlib.sha256((root/p).read_bytes()).hexdigest() for p in files}
    for name, expected in expected_sources.items():
        assert hashes[str(TOPIC/"scripts"/name)] == expected, "Pinned source changed: "+name
    assert hashes[str(WORKFLOW)] == workflow_hash
    # The independent public small-software check authenticated this
    # producer source alongside both mathematical helpers. Only the formal
    # production method name changes in the original source body.
    production_bytes = (HERE/"produce-original-adaptive-scalar-graph-shadow-v17.py").read_bytes()
    actual_definition = b'IMPLEMENTATION="complete-adaptive-scalar-graph-native-original-shadow-v17"'
    checked_definition = b'IMPLEMENTATION="complete-adaptive-scalar-graph-native-shadow-candidate"'
    assert production_bytes.count(actual_definition) == 1
    checked_body_sha256 = hashlib.sha256(
        production_bytes.replace(actual_definition, checked_definition, 1)).hexdigest()
    assert checked_body_sha256 == "1ce9798d26d2c1029fc56d8c69afcee57158cef600e19c362729d61dc56c8335"
    short_module_pins = {
        "original_short_graph_field.py": "9ae49859741e3a351ac2efb2548d175ccd66f41aa1e432d73f23b42a782b79d2",
        "original_short_graph_global.py": "b2765725bba9efad1648713b1badc3482c02685e5ae85627ab3677b1d5dce0ef",
        "original_short_graph_kernel.py": "8b7198057c4142877dd3074462c163384c1a8196cbf581191c4f1ce2439dcd70",
        "original_short_graph_multichain.py": "6c9e8d8c77b2d8e09385ff7eeff21b50a31653ab10ae087e5e18164730bf96b7",
        "original_short_graph_outer.py": "1723f3e67615b184af3298d47188c7a9e32bae3acd28f1fa5bca737755349f20",
        "original_short_graph_popov.py": "3c573b3209b1f2de0f707cab596d1f200aa476de56a93936dd474a684b57fae2"
    }
    assert all(expected_sources[name] == value for name, value in short_module_pins.items())
    # These precise 40 source blobs produced the public level-four software receipt.
    # The direct scalar graph and the production rank-306 calculation are additional work.
    pencil_software_sources = (
        "check-original-descended-pencil.py",
        "original_complete_quadratic_polynomials.pyx",
        "original_complete_quadratic_returns.py",
        "original_degree_bounded_row_reduction.py",
        "original_descended_pencil_binding.py",
        "original_descended_pencil_kernel.py",
        "original_descended_pencil_physical.py",
        "original_descended_pencil_returns.py",
        "original_descended_pencil_sections.py",
        "original_full_w_basis_transport.py",
        "original_pari_m2_basis.py",
        "original_polynomial_row_reduction.py",
        "original_projector_hermite.py",
        "original_scalar_base_divisor_support.py",
        "original_section_ring_embedding.py",
        "original_shadow_coefficient_tools.py",
        "original_shadow_coordinate_tools.py",
        "original_shadow_local_divisor_tools.py",
        "original_shadow_relative_six_tools.py",
        "original_shadow_tate_trace_tools.py",
        "original_short_graph_field.py",
        "original_short_graph_kernel.py",
        "original_short_graph_multichain.py",
        "original_short_graph_outer.py",
        "original_short_graph_popov.py",
        "original_triangular_artinian_values.py",
        "original_triangular_preimage_tools.py",
        "original_w_ideal_transport.py",
        "original_ys_artinian_norm_tools.py",
        "original_ys_closed_point_tools.py",
        "original_ys_divisor_ideal_tools.py",
        "original_ys_exact_reuse.py",
        "original_ys_fraction_bridge.py",
        "original_ys_geometry_transport.py",
        "original_ys_integral_image_tools.py",
        "original_ys_local_value_tools.py",
        "original_ys_scalar_colon_tools.py",
        "produce-original-y-global-section-and-ys.py",
        "produce-r917-original-global-rr-q-lattice.py",
        "section_quotient_algebra.py",
    )
    assert len(pencil_software_sources) == len(set(pencil_software_sources)) == 40
    pencil_manifest = digest({name:expected_sources[name] for name in pencil_software_sources})
    assert pencil_manifest == "cd143ac54ad6fe394eba6a6c66009c3e0c7666eb6ff0c8d76807dbbbfd9bba9d"
    readmes = {"root":git(root, "rev-parse", "HEAD:README.md"),
               "topic":git(root, "rev-parse", "HEAD:"+str(TOPIC/"README.md"))}
    manifest = dict(source=source, run_id=run, run_attempt=attempt, image=IMAGE,
                    parameters=request, request_sha256=request_hash,
                    source_file_sha256=hashes, readme_blobs=readmes,
                    mathematical_scope="same original two-chart integral consumer: "+request["phase"]+"",
                    token_location="host public PASS reader only", source_mount="read-only",
                    Sage_network_mode="none", recomputable_data_file_written=False,
                    all_112_code_sources_match_fixed_request=True, all_original_103_pins_preserved=True,
                    same_48_native_software_source_manifest=native_software_manifest,
                    native_software_witness=native_software_witness,
                    all_original_99_pins_preserved=True,
                    all_original_95_pins_preserved=True,
                    complete_boundary_software_source="5ec9fefed80341aab3e8c23b1feb43ad5c144f4b",
                    complete_boundary_software_run=46219042982, complete_boundary_software_job=141209475488,
                    complete_boundary_software_fixture_sha256="9878dc12bb6bbcb35c95ed069dcb252f4b687346be900a39e1cc7b4940c3da27",
                    complete_boundary_software_public_sha256="5deb43bd9385fb614d17a60440d0e1b461fb0cf58386549447f8b3a3f620b257",
                    previous_adaptive_software_producer_body_sha256=checked_body_sha256,
                    short_software_run=46145004405, short_software_job=140978975713,
                    short_software_source="6b17ab13cc4d1d38b4854403e5abf9ab471e7bd3",
                    short_software_public_result_sha256="29ae41a19547eb9c1838bd7837c6217228c0f69fd8e7797941e9e725b2c59096",
                    six_short_mathematical_module_sha256=short_module_pins,
                    descended_pencil_software_run=46151076917, descended_pencil_software_job=140997639248,
                    descended_pencil_software_source="c5ac865e508ff7e4f6ead488e8ce8d54ac95787b",
                    descended_pencil_software_public_sha256="f86b163e19a1053ba02c7ee05f05a2f1b5a937818b49219fd18670fa0669e099",
                    same_40_descended_pencil_software_source_manifest=pencil_manifest,
                    level1156_and_rank306_certified_by_small_software=False,
                    direct_scalar_graph_sha256=expected_sources["original_direct_scalar_fraction_graph.py"],
                    current_direct_scalar_graphs_certified_in_software=False,
                    actual_workflow_matches_fixed_request=True)
    progress("pinned original PASS request and source checked", **manifest)
    progress("host manifest digest", sha256=digest(manifest))
    host_env = os.environ.copy()
    host_env["PYTHONDONTWRITEBYTECODE"] = "1"
    clean_env = {key:value for key, value in host_env.items()
                 if key not in ("GH_TOKEN", "GITHUB_TOKEN", "RANK2_GITHUB_TOKEN",
                                "RANK2_ACTIONS_READ_TOKEN", "RANK2_GITHUB_PAT")}
    container = "rank2-triangular-artinian-shadow-"+run+"-"+attempt
    values = {
        "GITHUB_ACTIONS":"true", "GITHUB_REPOSITORY":REPOSITORY,
        "RANK2_SOURCE_SHA":source, "RANK2_RUN_ID":run,
        "RANK2_RUN_ATTEMPT":attempt, "RANK2_IMAGE":IMAGE,
        "RANK2_LINEAR_ALGEBRA":request["linear_algebra"],
        "RANK2_ROOT_README_SHA":readmes["root"],
        "RANK2_TOPIC_README_SHA":readmes["topic"],
        "PYTHONDONTWRITEBYTECODE":"1", "PYTHONUNBUFFERED":"1",
        "OMP_NUM_THREADS":"4", "OPENBLAS_NUM_THREADS":"4", "MKL_NUM_THREADS":"4"}
    command = ["docker", "run", "--rm", "--init", "--network", "none",
               "--cpus=4", "--memory=16g", "--memory-swap=16g",
               "--name", container, "-i"]
    for key, value in values.items():
        command += ["-e", key+"="+value]
    command += ["-v", str(root)+":/work:ro", "-w", "/work",
                "--entrypoint", "/usr/bin/sage", IMAGE, "-python",
                str(TOPIC/"scripts/produce-original-krylov-native-shadow-v22.py"), *cli, *extra]
    reader, sage, relay, success = None, None, None, False
    started = time.monotonic()

    def interrupted(signum, frame):
        raise InterruptedError("Public host pipeline interrupted by signal "+str(signum))

    old = {s:signal.signal(s, interrupted) for s in (signal.SIGTERM, signal.SIGINT)}
    try:
        reader = subprocess.Popen([sys.executable, str(HERE/"read-original-shadow-pass-receipts.py"), *cli],
                                  cwd=root, env=host_env, stdout=subprocess.PIPE)
        sage = subprocess.Popen(command, cwd=root, env=clean_env, stdin=reader.stdout,
                                stdout=subprocess.PIPE, bufsize=0)
        reader.stdout.close()
        runtime_receipt = read_actual_runtime(sage.stdout)
        g14_receipt = read_g14(sage.stdout, expected_sources, source, run, attempt, runtime_receipt)
        progress("verified the current whole paired software gate", **g14_receipt)
        relay = subprocess.Popen(["cat"], cwd=root, env=clean_env, stdin=sage.stdout)
        sage.stdout.close()
        progress("verified the current producer before-import runtime", source=source, run_id=run,
                 run_attempt=attempt, **runtime_receipt)
        reader_returncode = reader.wait(timeout=600)
        progress("original PASS reader exited", returncode=reader_returncode)
        assert reader_returncode == 0, "Both true original PASS receipts are required."
        remaining = 21000-(time.monotonic()-started)
        assert remaining > 0
        sage_returncode = sage.wait(timeout=remaining)
        relay_returncode = relay.wait(timeout=max(1, 21000-(time.monotonic()-started)))
        progress("offline complete original source solver exited", returncode=sage_returncode,
                 stdout_relay_returncode=relay_returncode)
        assert relay_returncode == 0
        assert sage_returncode == 0, "The offline original integral consumer failed with return code "+str(sage_returncode)
        success = True
        progress("both original authentication and requested original integral consumer gates succeeded",
                 source=source, run_id=run, elapsed_seconds=time.monotonic()-started,
                 actual_before_import_runtime_sha256=runtime_receipt["runtime_result_sha256"], **g14_receipt)
    finally:
        if not success:
            progress("pipeline incomplete; no mathematical PASS is asserted", source=source, run_id=run)
            for child in (reader, sage, relay):
                if child is not None and child.poll() is None:
                    child.terminate()
            subprocess.run(["docker", "rm", "-f", container], env=clean_env,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           timeout=30, check=False)
            for child in (reader, sage, relay):
                if child is not None:
                    try:
                        child.wait(timeout=15)
                    except subprocess.TimeoutExpired:
                        child.kill()
                        child.wait(timeout=15)
        for sig, handler in old.items():
            signal.signal(sig, handler)


if __name__ == "__main__":
    main()
