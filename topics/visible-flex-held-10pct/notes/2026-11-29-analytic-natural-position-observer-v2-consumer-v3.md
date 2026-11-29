# Natural finite-position observation: v2 selector and v3 canonical-target consumer

## Actual status

The current independent sources are prepared:

- `scripts/resume_20261128/analytic/observe_actual_material_position_queries_v2.py`, SHA-256 `076e32c5004e27240856b663373cf5a2f2749fd03486a53d3cd885a04cefe8d8`;
- `scripts/resume_20261128/analytic/compare_natural_material_position_queries_v3.py`, SHA-256 `3088926288247a1b9e9819c09756208ff177f20f20e7bd8490240bbea8a882a6`.

Each current source compiled in memory and each of its `--help`/`--describe` commands returned 0, in the separately recorded preparation calls below. A small index-selector check returned 25 successful assertions. It used artificial arrays solely as inputs to a metadata row selector. It constructed no material object, generated or read no actual position capture, instantiated no true oracle, and computed no numerical posterior. No current numerical process was modified. This preparation is not a successful finite-core error certificate.

The complete proof of the fixed-literal material argument, true-period sector enclosure, all-column posterior norm and optional lifecycle is in [the original observation contract](2026-11-29-analytic-natural-material-position-observer.md). That proof is unchanged. The v2 correction below makes the row selector honor its stated mandatory rows for every allowed observation cap.

## A concrete metadata correction, with the predecessor preserved

The original observer `94d1275b…` ended its selector with `sorted(selected)[:maximum]`. Its default cap 11 was safe: the candidate set has at most the three mandatory rows and eight boundary candidates. However, with a caller-supplied cap between 3 and 10, truncation in original-index order could discard the middle or final row. This was a preparation-time interface defect. No actual capture had been produced by that source.

The old source and its genuine source-only receipt remain unchanged. V2 first defines

$$
A=\{0,\lfloor n/2\rfloor,n-1\},\qquad
B=\operatorname{sorted}(\text{boundary candidates}\setminus A),
$$

and returns the sorted union of $A$ and the first `maximum-len(A)` elements of $B$. For every nonempty original call, $|A|\le3\le\text{maximum}$. Thus the first, middle and final rows are retained, the number of selected rows is at most the explicit cap, and every selected index comes from the actual original call. For the default cap 11, the complete previous candidate set fits, so the returned selection is unchanged. Duplicate mandatory indices for one- or two-row arrays are correctly counted once.

The new observer's only code changes from its frozen predecessor are this selector and the explicit observer/capture v2 schema strings. The intermediate consumer v2 only changed its observer path/SHA and explicit capture/consumer schemas. Consumer v3 additionally makes the target semantics explicit: indexed supplied columns are compared against the canonical true physical targets, without asserting identity of an arbitrary generic provider's parameterization. Its private function and result field names reflect that distinction. Exact inverse replacement restored each complete predecessor text. The numerical comparison arithmetic is unchanged. The original numerical implementation, all query values, parameter columns and output components remain untouched.

## Runnable optional observation interface

For a future owned serial evaluation chain, install on the actual already loaded material module before the desired original query:

```python
record, restore = observer.install(
    actual_material_module,
    new_owned_directory / "natural-material-positions.json",
    context_refs=immutable_execution_refs,
    expected_modes=actual_M,
    minimum_query_points=3,
    maximum_points=11,
)
try:
    original_entry()  # All original numerical calls remain here.
finally:
    restore()
    # Preserve the final optional observation record with the real owner.
```

This is an integration example, not an executed command. The caller must use the actual class with the original `evaluate`, preserve the actual source/command context, and not replace a live process's method. The direct capture contract requires the original successful return and its matching existing cache, with no intervening evaluation of that object. The prepared observer targets the existing serial Python call chain; it is not a general concurrent-object snapshot protocol.

Ordinary optional setup, metadata or storage failure preserves the original numerical return. Original numerical exceptions propagate. Only the selected rows are published, with all physical position columns and all three Cartesian components. No `Ft` or `Ftt` is captured. The output does not claim that supplied position columns differentiate the finite floating position function. Installation and restoration are owned and explicit; the preparation tests did not perform either operation on a real material class.

## Prepared comparison entry

The independent consumer accepts a genuine v2 natural-return capture, the complete paid position report, and a fresh owned output directory:

```text
python compare_natural_material_position_queries_v3.py \
  --actual-capture <actual natural-material-positions.json> \
  --paid-position-report <complete paid position report.json> \
  --outdir <fresh ordinary-ext4 directory>
```

There is presently no matching natural-return capture for this command. These placeholders must not be replaced by an invented input. The current true-oracle source is the frozen `paid_true_material_position_oracle.py`; its paid report is explicitly restricted to the complete initial M40 coefficient vector. The consumer rejects another coefficient vector, physical setting, original material/support source, incomplete indexed column array or literal finite-rule construction. A future M48 or final Newton coefficient vector needs its own paid true reference. A genuine new capture alone does not supply that reference.

The original material class permits a supplied `_fields_provider`. Matching coefficient bits and array dimensions alone does not prove that an arbitrary such provider uses the canonical parameterization. Consumer v3 therefore does not report that identity. Its assertion is the direct numerical one: captured supplied column $j$ differs from the paid canonical true $a_j$ target by at most the computed enclosure. That inequality is valid for the observed vector independently of an asserted origin for the vector. Using it as a derivative certificate for a different solver or generic provider requires the actual complete provider/chain-rule contract separately. Neither this prepared consumer nor a small discrepancy establishes that missing identity.

The reader verifies the actual observer and original material/support source hashes, complete rule capture, immutable execution references, all selected NPZ fields and their literal C-order byte identities. It checks the full argument array, selected row mapping and every physical-column shape. It does not claim to reconstruct unrecorded full-call positions from their hashes.

For each captured binary64 material argument it uses the exact rational value $u$, the true-period interval from the paid oracle, and **every** possible integer sector as proved in the original contract. Negative arguments use the correct interval-division ordering. The verifier has an explicit maximum sector capacity; if exceeded, it rejects the comparison instead of truncating the branch set. It never replays the finite routine's floating floor, local argument, exponential or partial integral, and never substitutes $u/\widehat T$ for the true fraction.

At each selected query it compares the original returned geometry and every supplied physical position column with the true complex planar enclosure. The captured third component is retained in the Euclidean error bound even though the true planar third component is zero. It writes all exact interval boxes and rational upper bounds to the external complete report. Public summaries contain only geometry, first physical q column, highest physical column, maximum physical column and the complete-column norm summaries.

The norm first takes a maximum over selected queries separately for each column and then sums the column squares. It is neither the Frobenius norm of all query samples nor a global bound at uncaptured points. Comparison of the supplied physical columns to the true physical columns does not prove derivative consistency of the finite function. Solver scaling, logarithmic q transformations, computational $\psi$ and family time are not silently introduced.

The consumer only reads paid reference points and continuous derivative bounds. It can perform new exact oracle combinations for the captured arguments but recomputes no original core, inverse, quadrature point, phase sample, field, kernel, RHS or Jacobian. This preparation has not yet performed those oracle combinations either.

## Actual preparation history

The unchanged original observer source is `94d1275bf79b7ead9c4348861a7cadfdf316bf710cfe96bbcec1755a76f4f676`. Its actual source-only tool `4c25a4` returned 0; receipt SHA is `77d547b47a5a3b8acb4bb804a731727fc9807a0817fe80249da05cc0e207ec8b`.

The unchanged original consumer source is `8830b0be03224c04bb7f80f78c6eba53669c2496514b5d523fcf9f114d435a33`. Its actual source-only tool `0495ef` returned 0; receipt SHA is `afbc56d0e8f4de1af42957e9d8295452b0fa94534b6e44eefc1f2eab47aeea21`. It did not read a capture or instantiate the true oracle.

The v2 declared source replacements were checked against the complete frozen predecessor bytes in tool `3991f3`, which returned 0. The later v2 source-only tool `279a5e` returned 0. Both v2 sources compiled, all four CLI calls returned 0, and all 25 pure-selector assertions passed. The fixtures covered row counts 1, 2, 3, 7 and 17, each with caps 3, 4, 11 and 32, plus equality with the predecessor's default-11 selection. Maximum process and child RSS were respectively 25,088 KiB and 23,424 KiB. These figures describe small source/metadata checks, not a numerical field run.

The complete v2 receipt is

`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/analytic-natural-position-observer-consumer-v2-preparation-20261129-a/source-only.json`

with SHA-256 `b7df25c1e10461a92f3b93928419c4545bada4a3a4e14bb6b4a9fb3850aa010c`.

Consumer v3's exact scope-only replacement, in-memory compilation and two CLI returns were subsequently checked in tool `e08c72`, which returned 0. Its unchanged numerical comparison body was not executed. Maximum child RSS was 12,160 KiB. The complete separate receipt is

`/workspace/library-files/held10-execution-7c4e33ee17de-20261129/analytic-natural-position-comparison-v3-source-preparation-20261129-a/source-only.json`

with SHA-256 `d7ccbc0be6f73973881583428ebb4a46c30e33e1be32c190219c2c4043aa6b3e`.

All old sources and receipts remain independent history. No earlier compile return is attributed to new source bytes, and no prepared observer or consumer is labeled as an actual capture or accepted numerical result.
