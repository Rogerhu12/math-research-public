# Archived native output payloads removed; exact provenance retained

**维护记录；不新增数学结论，不重算旧作业。**

The metadata-only tree audit found 245414888 bytes in 16515 topic blobs at topic tree f846004231f10990fa9e06160fee905c573b880c. The old notes/actions-* directories contained 44981039 bytes of copied native JSON and gzip output. Source files and proof text are not the payloads selected here.

This ordinary forward commit removes **594 recomputable output payloads, 47875618 bytes**: 508 generated files under notes/actions-* and 86 complete computational returns. It preserves every native receipt and source-binding file in those directories (198 files), all scripts, all named request/configuration files, all unique construction inputs, all Markdown mathematics and the current native artifacts. It creates no Release asset and rewrites no history.

The exact pre-cleanup commit is **730605d575dfcd7b1438da7d1052919ff36dfbae**. [The metadata selection script](../scripts/r940_identify_the_archived_native_output_payloads_removed_from_main.py) recovers every removed path and blob SHA from that commit without reading all scientific blobs. A specific historical payload remains recoverable from that exact Git object; receipt.json in its original directory still names the original run, source commit and request provenance. Old links to a removed raw payload should be interpreted at the pre-cleanup commit, not as an instruction to repeat its old run.

Only the separately inspected December return and dated 2026-11-28/29 historical output records are included. Active r940 input configurations are excluded. The selected computation names are actual output returns, native stdout, cost ledgers and terminal receipts. They are not request files. The three explicitly added returns were inspected structurally: their large fields are source receipts/selected original arrays/stage results, recovered endpoint metadata/costs, and the already returned true hard trial group. They are likewise retained in Git history, with their summaries/proofs unchanged.

Concurrent conclusions and source changes are kept through an expected-head update. Before each attempt, the two rule blobs are checked, the current computation blobs are compared against the selected exact SHAs, and every affected old Actions output directory is compared with its retained tree SHA. A changed file causes an explicit refusal to delete that selection; an ordinary branch race causes a fresh-tree retry. The ongoing scientific jobs are unaffected.
