# Run160: actual public administration of the unchanged Run158 posterior certificate

Status: independent A2 administration prepared after the actual unit2 upload-binding failure. The existing scientific source S, original source O and entire original ledger remain unchanged. Sections 1–11 retain the original A1 protocol; section 12 records the concrete A2 correction and single unit3 continuation. This prepared package does not claim that the repair bootstrap or unit3 has run.

Run160 is an independent administrative run number. It executes the six already reviewed files named run158_continuous_certificate and run158-continuous-certificate-*. It does not modify the original Run158 or Run159 inputs, selected metrics, optimizers, stages, audits or budgets.

## 1. Three real immutable source checkouts

Every public worker has three separately checked source HEADs:

| Name | Checkout | Meaning |
| --- | --- | --- |
| S | scientific | The actual commit containing all six unchanged posterior science inputs |
| A | administrative | The independently reviewed Run160 executor and workflow |
| O | original-run158 | e60877cbff16c65cc24cad2903319a8ec06de575, the complete original Run158 source |

The administrative checkout HEAD and GITHUB_WORKFLOW_SHA must both equal A. The scientific checkout must equal S. The original checkout must equal O. No mutable main checkout substitutes for these source identities.

The configuration identifies all six original Run158 files and all six posterior scientific inputs by full repository path, complete bytes and SHA256. Before restoring parents or starting science, the executor reads and hashes all twelve whole files. The original Python environment and complete dependency arguments are unchanged. Actual pip download/wheel identities remain in the public raw artifact.

The source request and configuration are data. They are not executed as shell code. Workflow inputs enter environment variables; the artifact receipt is parsed as JSON. No token is written into a source, parameter, receipt or output file.

## 2. The inactive first-launch template

run160-launch-INACTIVE.json is deliberately inactive and contains null fields for identities that do not exist in this delivery. It is not a usable parent receipt.

Root first publishes the exact scientific and administrative sources through the ordinary git workflow, records actual S and A, and sets the dedicated visible-larger-run160-control ref to A. The initial actual dispatch has:

- source_commit: actual S;
- admin_source_commit: actual A;
- root_run: empty, so the real first Run160 workflow run becomes the chain root;
- unit: the string 0;
- activation: BOUND_ACTUAL_PARENT;
- parent_receipt_json: a JSON string containing the complete actual original-refine parent receipt.

The parent receipt uses schema run160-actual-uploaded-parent-v1 and kind original_refine. Its original source is O and original root run is the actual 46588052099. Its run_id, run_attempt, artifact_id, artifact_name, archive_bytes, archive_sha256 and actual administrative source are supplied only from the actual full completed original refinement artifact. The previously observed refinement run is not presumed to contain the final F3 if it has not finished.

The initial artifact must be named by the original producer convention:

    run158-full-ORIGINAL_ROOT-refine-ACTUAL_RUN-ACTUAL_ATTEMPT

The exact final artifact may belong to a genuine later continuation of the original refinement. No fixed guessed final run id appears in this package.

The root-authorized public CLI dispatch is:

    gh workflow run visible-larger-run160-continuous-certificate.yml \
      --repo Rogerhu12/math-research-public \
      --ref visible-larger-run160-control \
      --json < ACTUAL_DISPATCH_INPUTS.json

ACTUAL_DISPATCH_INPUTS.json has the six workflow input fields above. The parent_receipt_json value is a string produced by ordinary JSON serialization of the actual receipt object, not the unfilled template object. Authentication is supplied only through the actual command-line environment. The dispatch response is administrative acknowledgement, not a scientific result.

An inactive dispatch skips the worker. It is never described as successful scientific execution.

## 3. Whole original parent verification and restoration

run160_artifacts.py verifies the actual artifact through the GitHub artifact endpoint and the exact workflow run attempt endpoint. It checks:

- actual artifact id, full name and non-expired status;
- actual workflow run id and actual attempt;
- actual administrative head SHA and repository;
- complete ZIP byte count;
- the complete API/receipt SHA256, accepting either bare lowercase 64-hex or the explicit sha256: prefix.

The artifact source HEAD is the workflow's actual administrative A. The scientific S is independently checked in the artifact's actual worker result and in the immutable state binding. These two sources are not conflated.

The original download API is called with GitHub authentication only until its explicit redirect. The signed storage URL is fetched in a new request without the GitHub Authorization header. HTTPS and the allowed storage-host suffixes are checked. The full ZIP is streamed to runner disk, counted and hashed. Its entire size and SHA256 must equal the actual metadata and receipt before any member is used.

Extraction includes every actual ZIP member. Absolute paths, parent traversal, special files, symlinks, duplicate files and overwrite attempts are rejected. Each file is streamed completely, its actual bytes and SHA256 are recorded, and its complete size must agree with the ZIP member. The ZIP reader checks the original CRC. No table, array, history or scientific state is truncated to a convenient size.

A failed extraction is never passed to the driver as a completed parent. Its real failure and available incomplete owned staging data are retained. The complete original artifact remains identified by its public immutable parent pointer.

The official endpoint and archive semantics are documented at [GitHub Actions artifacts](https://docs.github.com/en/rest/actions/artifacts). Uploaded artifact ids and digests are actual outputs of the pinned [upload-artifact action](https://github.com/actions/upload-artifact); the action's actual digest and the API digest are compared before a successor is accepted.

## 4. The true original scientific binding

The complete original refinement artifact is restored under original-input/. Its actual worker-result.json must identify the original source O, actual original root, actual parent run/attempt, actual administrative source and completed refinement role.

The six actual files used by the mathematical driver are retained with their original bytes:

| Driver role | Relative path inside the complete original artifact |
| --- | --- |
| frozen_record | scientific/frozen/frozen_metric.json |
| frozen_input | scientific/frozen/frozen_input.npz |
| F1_complete | scientific/refinements/F1/complete.npz |
| F2_complete | scientific/refinements/F2/complete.npz |
| F3_complete | scientific/refinements/F3/complete.npz |
| refinement_record | scientific/refinements/refinement_complete.json |

The once-frozen record must have the already observed 21866 bytes and SHA256 a3aeec95726c4413c04fe7f81bf58acd5d43a2dafde8144e7ff8ccb00eccd022. The metric digest remains 08aab08f43f9546bff9186b1b2f0e383a2093de1dc26a57b737165bf855070d4. A different design is not silently selected.

The initial actual-final-parent.json is built from those real complete file identities, the actually downloaded original artifact identity, S, the exact three certificate program identities and the exact parameter identity. It uses the scientific driver's original run158-actual-final-certificate-parent-v1 schema.

The original numerical status is not a new acceptance gate. A completed original candidate with failed numerical gates still goes through the full declared posterior algorithm. Conversely an API job success is not sufficient: the mathematical driver itself invokes the original complete-state validators for frozen D3 and all F1--F3 counts, sources, vector digests, metric coefficients and descriptor.

The complete parent binding is retained byte-for-byte on later workers. The administrative executor does not rewrite its run metadata or parameter hashes to accommodate a different input.

## 5. One actual driver unit per public raw upload

The executor calls the existing driver with its real CLI:

    python topics/visible-flex-larger-amplitude/scripts/run158_continuous_certificate/run158_certificate_driver.py \
      --original-source ACTUAL_ORIGINAL_CHECKOUT \
      --input-root ACTUAL_OUTPUT/original-input \
      --input-binding ACTUAL_OUTPUT/bindings/actual-final-parent.json \
      --parameters topics/visible-flex-larger-amplitude/computations/run158-continuous-certificate-parameters.json \
      --out ACTUAL_OUTPUT/certificate

A genuine continued ledger additionally receives --resume-parent with the actual run158-certificate-actual-worker-parent-v1 record.

The driver is invoked exactly once by each Run160 executor. That invocation retains its original limit of 256 complete box evaluations, its original C1/C2/C3 subdivision/degree budgets, all original coefficients and all original classification rules. There is no solver mode, audit mode, quick mode or small preliminary experiment.

The scientific subprocess receives the restored local inputs and source identities. GitHub/user authentication credentials are removed from that subprocess environment because the mathematical program needs no authenticated network operation.

If the complete original algorithm is not finished, the whole output is uploaded first. Only after the upload action returns a real artifact id and digest, the metadata check confirms them, and the complete small after-upload receipt is itself uploaded, is a successor dispatch considered.

The successor restores that actual full public artifact, verifies its full ZIP, compares the exact whole ledger size/SHA256, and constructs --resume-parent from the verified actual downloaded artifact. A nonexistent local artifact, a presumed later upload or the current process id cannot serve as the parent.

If restoration failed before any original input became ready, the failed attempt is still uploaded and recorded. Its successor retries the same true earlier parent and the same administrative unit index. It does not claim that an empty failed worker advanced the scientific ledger.

## 6. Continuation carries the complete original ledger

The public raw artifact contains the entire output tree:

- original-input/: all original refinement archive members;
- bindings/: the immutable actual final binding and each real resume-parent record;
- certificate/: the entire scientific SQLite ledger, journal if present, full current status, final certificate or explicit failure;
- administrative/: complete actual worker histories, downloads, pull histories, rule differences and prior owned metadata;
- current worker-result.json and the actual preupload snapshot.

Every previous complete scientific evaluation remains inside the unchanged mathematical ledger. No positive or negative result is reclassified administratively. The exact scientific stop rules remain those in the original six scientific inputs: a complete classified closed cover, or all original unresolved-domain budgets exhausted with explicit unresolved leaves.

The complete SQLite state stays in actual Actions artifacts as the next scientific input. It is never copied into the topic repository, a control commit or a Release. The root rule restricting committed files to 5 MB does not authorize truncating an actual artifact ledger. Raw data that can be recomputed are not republished as repository payload.

The raw upload uses include-hidden-files so a complete original archive member cannot disappear solely because of its name. The output contains no stored authentication credential.

Large state size does not permit a smaller mode count, a smaller split budget, an omitted time interval or a shorter scientific input.

## 7. Hourly ordinary pulls and immediate rule checks

The immutable S, A and O source checkouts are not changed by git pull. A separate owned partial clone performs actual ordinary git pulls of main for publication and rule inspection.

Every actual pull, including the immediate non-fast-forward pull --rebase, immediately checks the immutable root README and topic README blob identities against the explicitly read approved identities. On a change, only the actual difference is read and retained. A known change raises RulesChanged even if saving the first journal or reading the second file fails. A failed rebase is aborted and all actually confirmable HEAD/origin-main states are checked before a later fetch, reset or retry.

The actual successful-pull clock advances only after a real successful pull and completed unchanged-rule check. A failed publication with a successful pull is recorded as such; it does not falsely label a failed pull recent. Publication is attempted every 3000 seconds during restoration, dependency installation and scientific execution, and failed publication attempts have a 60-second retry interval. Work never treats an unchecked or at-least-one-hour-old pull as current authorization.

Known changed rules are preserved with the full actual scientific state and the current worker stops starting new scientific units under the old administrative binding. Root reads the actual difference and supplies the updated reviewed administrative binding. S, O, the original selected g, the completed mathematical ledger and the original scientific budgets remain unchanged.

Environment, disk, memory, network and rate-limit failures are actual retry conditions, not claims of topic completion. The active research task continues while the concrete execution issue is resolved.

## 8. Ordinary publication, capacity and marker preservation

Only a compact current Run160 note and its own HANDOFF navigation line are written by this executor. The exact marker is

    <!--run160-continuous-certificate-->

and the visible run number is 160. All other existing markers and text remain. A duplicate Run160 marker is an explicit error; the code does not remove unrelated markers to make room.

The current note records actual source identities, actual scientific PID/return code, actual parent and uploaded artifact identities, actual frozen metric/ledger identities when available, actual continuation/completion/failure status and the last real dual-README pull. It does not infer any of these from a green job icon.

The complete metadata census counts every topic blob path at the immutable actual publication HEAD, never a truncated tree table. If a recursive metadata response is truncated, the complete nonrecursive tree walk is used. It does not read large scientific blob bodies. Actual HANDOFF and whole-topic size limits are checked before staging.

Publication stages only the owned note and HANDOFF. It uses ordinary git commit/push. A non-fast-forward rejection immediately enters the actual rebase/check/push loop until the authorized publication succeeds. The owned temporary checkout can be reset during conflict recovery; the original immutable science or raw state is never reset.

Complete cumulative pull/publication histories stay in the real raw/administrative artifacts. The topic note carries current facts and immutable pointers instead of appending every earlier administrative row forever.

## 9. Soft and hard infrastructure interruptions

The administrative soft deadline is 14400 seconds after worker startup. On it the executor sends SIGTERM to the unchanged driver, which handles that request only after a complete current box. There is deliberately no old 20-second forced-kill window for a scientific box.

The executor continues actual hourly pulls while that box returns. It writes the actual state and uploads it before another unit. The scientific node budget is unchanged by time spent restoring an artifact or installing dependencies.

The host workflow also has its real finite infrastructure timeout. If that outer limit actually interrupts the process, the preservation step verifies the recorded actual PID/start-time and waits for the actual child to become quiescent before snapshotting. An absent final worker result is labeled an interruption, not completion. Complete earlier SQLite transactions and any actual journal remain in the raw archive and are checked/restored by the original driver on the next true parent.

Any failure to obtain a stable full state is explicit. The last true public parent remains available; it is not overwritten by an incomplete state that is called successful.

## 10. Actual outcomes and truthful dispatch

| Actual outcome | Administrative behavior |
| --- | --- |
| Driver returns complete and its full cover proves every sufficient condition | Record the actual continuous geometric certificate; no successor unit |
| Driver completes the full original algorithm with failed or unresolved sufficient conditions | Record that exact complete negative/unresolved result; no false positive |
| Driver returns its original CONTINUE status | Upload every actual state byte, then dispatch from the actual uploaded parent |
| Original parent is not yet complete or any identity differs | Explicit failure; no alternate parent or guessed final state |
| Dependency, network, storage or memory interruption | Preserve the actual state and retry the unchanged remaining science from its true parent |
| Known README change | Preserve state/difference and stop new units under the old administrative rules |
| Runtime scientific defect | Preserve its real failure and full state for the concrete source correction; never call it a proved or completed topic |

The driver is the authority for complete scientific coverage. The executor requires its complete closed-partition and same-input fields before accepting a complete algorithm result. The original machine-floor and limiting-exact-branch obligations remain separate, as declared by the six original scientific inputs.

Before continuation, the dedicated dispatch ref is checked to equal A. The whole actual raw-parent receipt is supplied as the next workflow input. Both current API HTTP 200 responses and legacy 204 acknowledgements are recorded according to what actually returned. A returned workflow run id is preserved; a started child or PID is not invented.

Dispatch intent is saved before POST. An interrupted acknowledgement is recorded as ambiguous and is not blindly reposted as if a child could not already exist. Root resolves that concrete actual state using the public run metadata while continuing the overall task.

An actual after-upload receipt artifact precedes dispatch. A second small administrative artifact preserves the real dispatch acknowledgement or exception. Neither administrative acknowledgement nor a job conclusion is a proof of the topic goal.

## 11. Complete source layout and review scope

The administrative modules are:

| File | Responsibility |
| --- | --- |
| run160_topic_metadata_census.py | Complete immutable-tree census and actual administrative runtime identities |
| run160_admin.py | Three-source bindings, exact whole-file checks, actual pull/rule gateway, ordinary publication and dispatch |
| run160_artifacts.py | Actual API run/attempt/artifact verification, complete safe ZIP restoration and true scientific parent binding |
| run160_executor.py | One real scientific unit, actual process/dependency history, hourly pulls and complete state preservation |
| run160_after_upload.py | Quiescent preupload snapshot, actual uploaded receipt, faithful result classification and parent-backed successor |
| run160-admin-config.json | Fixed reviewed administrative parameters and all twelve complete source identities |
| run160-launch-INACTIVE.json | Explicit unbound first-launch data template |
| run160-administration.md | This complete administrative protocol |
| visible-larger-run160-continuous-certificate.yml | Independently pinned public workflow |

All source files are complete small text. No local or JavaScript science, scientific import, AST/test run, reduced grid, partial budget or invented public result was used to prepare them. The first actual public Run160 execution is the complete declared certificate on the actual original final F3 input after root binds its real immutable parents.

## 12. Independent A2 after the actual complete unit2 output

### 12.1 Actual evidence and its limits

The original certificate science remains S = ab0349d391b7007facf9c58a3c7d96ca6a8e3343. The complete original Run158 source remains O = e60877cbff16c65cc24cad2903319a8ec06de575 and original root 46588052099. The Run160 root remains 46608349857.

The actual unit2 run is 46631625352, attempt 1, job 142587391538. Its original scientific child PID 3861 returned zero at 2026-12-01T11:52:50.624690+00:00. The complete producer note is 23273 bytes, Git ba7ed4d73a8f6f49eea5698bf7dbf8bb4a6435c4, SHA256 b10d4b54e7c38469c3ac63450d902d71ab0d0aafbe6b8084f846a24409e29796. It reports the original 256 complete box evaluations for this worker, C1 cumulative 768, negative 564, unresolved 204 and pending 1280. These are actual original reports, not a new scientific acceptance test. The original algorithm is still incomplete.

The actual workflow science, preservation and raw-upload steps succeeded. The uploaded-artifact binding step failed; the next-dispatch step was skipped. The specific exception has not been presumed from those statuses. The public repair reads the complete original small error receipt, preserving its actual error type, message, traceback and full identity. It records a HTTP404 diagnosis only if that is what the actual original exception says.

The two immutable current artifacts are:

| Role | Actual id | Whole ZIP bytes | Whole SHA256 |
| --- | --- | ---: | --- |
| run160-full-46608349857-unit-2-46631625352-1 | 15484443081 | 27337342 | 0fd5272104096caf6696ce01e950af79083e635a2a907f37731c701366d61f25 |
| run160-receipt-46608349857-unit-2-46631625352-1 | 15484502877 | 939 | 762b720a106b2c157d68b7d23e8c26a8bbf197fc0fef4addb5a708d0135f2be7 |

The unit2 original science console is 71238 bytes with SHA256 466c7ca82f46594e51073f624b5b0a0e75058df5faa7a376035fcf03a5363ddd. The complete actual_ledger_identity.json is 1186 bytes with SHA256 cd5967ef5ba3a1736dec25d6e7deece3112eaeafdf337c6ee323e34a9bec5bdc. The current worker_status.json is 1831 bytes with SHA256 4982cd24ce866e6608c8015e8dc05d2166c3d5b52657a11140ed51f57f1848d1.

No current unit2 SQLite identity is guessed from the old note's unit1 after-upload entry. In particular, the earlier 917504-byte ledger with SHA256 27837458c1d750cdbe42020a731b59d1d749f182eeba87dea8c132c0bf9c2e37 belongs to the actual unit1 raw 15472037947. The repair preserves that previous parent and computes the entire current unit2 ledger byte count and SHA256 from the full actual unit2 ZIP.

### 12.2 Minimal actual executor changes

The original run160_executor.py and visible-larger-run160-continuous-certificate.yml remain byte-for-byte unchanged. All six certificate inputs, all six original Run158 inputs, all parameters, Python/dependency versions, actual 256-box driver invocation and scientific termination semantics are unchanged.

The common API function now retries only read-only GET operations after actual network failures, partial reads, HTTP408/429/5xx, and newly created artifact HTTP404. Backoff delays are 2, 4, 8, 16, 32 and 60 seconds. An artifact metadata response that has not yet populated its actual whole digest/size is reread. A present different digest remains a hard mismatch. Each actual retry is logged with operation, time, status and type; no authentication token or signed download URL is logged.

POST callers never enter that retry wrapper. A lost POST acknowledgement remains ambiguous and is preserved for reconciliation. No automatic second workflow dispatch follows it.

The whole parent ZIP download uses the same bounded read-only policy. A transport retry obtains a fresh signed URL for the same actual artifact id and starts a new whole ZIP hash on its own temporary file. It does not append partial data, skip members, compress scientific values or change the parent. Extraction starts only after the whole original ZIP byte count and SHA256 match. Every original ZIP member remains included.

The metadata census reads the actual immutable topic root nonrecursively, then complete child-subtree metadata. A truncated or transiently failed recursive child table contributes zero and falls back to complete directory metadata. It does not make a giant topic-wide recursive response a prerequisite to current publication. All existing full-count, duplicate-path, exact-HEAD and no-scientific-body rules remain.

The after-upload implementation additionally preserves its complete actual GET history. Its original current-result, whole-snapshot/ledger, true-uploaded-parent and scientific continuation logic is unchanged.

### 12.3 Independent branch and source roles

A2 is the actual new ordinary publication commit, assigned by root only after publishing this complete package. The new dedicated ref is visible-larger-run160-control-a2 and points to that actual A2. The old visible-larger-run160-control ref stays at its historical A1. It is not fast-forwarded over unrelated main work.

The unchanged worker workflow already obtains RUN160_ADMIN_DISPATCH_REF from github.ref_name. The updated A2 configuration permits the new dedicated ref. Both the checked-out executor and the actual scientific workflow GITHUB_WORKFLOW_SHA must still equal A2. S and O remain their own separately checked immutable checkouts.

The raw unit2 parent still says admin_source_commit = A1 = S. It is not relabelled A2. The restoration validator checks the parent workflow head against the parent's own actual administrative identity; the current worker identity is checked independently. The original entire ledger and full input binding are therefore valid parents of the new A2 worker without fabricating a prior A2 science run.

### 12.4 Whole original recovery before any continuation

The dedicated run160_unit3_recovery.py and push workflow are pure administration. They import no scientific module, invoke no scientific program, inspect no SQLite numerical row, and execute no scientific fixture. They make no ref or repository mutation.

The bootstrap verifies every complete current A2 payload, its complete manifest, its own script/workflow at both A2 and its actual launch commit C, all six scientific source files at main and S, and all six original source files at main and O. It also verifies the full historical A1 manifest and all nine historical A1 payload identities. Every actual owned main pull immediately checks both approved READMEs, before subsequent work.

The complete actual original job metadata must still show the observed skipped dispatch. The bootstrap then obtains the original job-log redirect and performs an unauthenticated HEAD against the signed storage URL. Only an unencoded, fully sized text log below 100000 bytes is read whole. Unknown-size, larger or unavailable logs receive an explicit metadata/read record; they do not become a new scientific admission condition. The independent original small error receipt is restored in full and its whole actual exception is retained.

The raw archive is downloaded and restored in full with its exact actual size, digest, run, attempt and A1 head. The current worker-result and preupload snapshot must identify unit2 and the real old run. The entire ledger must match that snapshot. The immutable input binding and all its complete frozen/F1–F3 files are checked by their real byte identities. The actual previous unit1 parent and original Run158 parent metadata remain explicitly recorded.

The original small reports, exact original science console, all original error-receipt members and eligible full original job log are preserved in the new recovery evidence artifact. The original scientific raw is not copied to Git or Release. Its full downloaded temporary state remains an unchanged public-runner copy; the next original executor restores the same original public raw again using the derived real parent receipt.

The permission to continue uses the original after-upload semantics only: continue_same_original_budget is true, science_failed and rule_change are false, and the actual full input is ready. No added gate tests a numerical answer, number of evaluations, approximate completion field, stage size or mesh. If the real original producer did not authorize continuation, the recovery records that fact and does not manufacture unit3.

### 12.5 Inactive main request, actual intent, one CLI call

The main request run160-unit3-recovery-request.json remains INACTIVE. Root publishes A2 first, creates the new independent control-a2 ref at A2, and creates a dedicated visible-larger-run160-unit3-recovery launch branch from A2. Only on that launch branch does root set admin_source_commit to the actual A2 and authorize to CONTINUE_ORIGINAL_RUN160_FROM_COMPLETE_UNIT2. All other fixed parent/source/manifest bindings remain the delivered values.

The launch commit C is a real later bootstrap commit and is recorded as such. It is not disguised as A2 or as the historical unit2 run. The original worker workflow is dispatched at A2, so its unchanged strict A2 workflow/source binding holds.

Before POST the complete workflow-run inventory is read with pagination. The historical A1 branch must contain exactly the actual completed unit0, unit1 and unit2 runs 46608349857, 46613975836 and 46631625352. The same workflow must have no existing dispatch at A2. A known or ambiguous successor stops a duplicate attempt. The whole inventory and immediate README checks are repeated immediately before dispatch.

The recovery intent contains the exact newly recovered unit2 parent receipt, actual old and new administrative identities, actual source/manifest identities, whole request identity, actual bootstrap run/attempt/commit and full recovery evidence. The actual intent file is uploaded before dispatch; its actual API id, name, digest, workflow owner and attempt are checked with GET-only propagation retries.

Exactly one command is then attempted:

    gh workflow run visible-larger-run160-continuous-certificate.yml \
      --repo Rogerhu12/math-research-public \
      --ref visible-larger-run160-control-a2 --json

Its JSON input binds S, actual A2, root 46608349857, unit 3, BOUND_ACTUAL_PARENT and the full actual unit2 receipt string. The old unit2 scientific invocation is never reexecuted. Ordinary stdout, stderr, return code, any actually returned run URL, or an ambiguous exception are preserved. A CLI acknowledgement does not invent a child PID or scientific result.

The whole recovery evidence is uploaded even on an administrative failure. The initial launch request is not a new scientific first-launch template. It is one narrowly bound continuation of the existing original certificate chain.
