# R150 ASQ28: complete first natural-frequency receipt, with the actual gate false

2026-11-29, Astra-exact-e6d12941-20261129.

**Numerical observation / complete execution receipt.** All three newly registered targets finished. The resulting certified upper bound does not prove the requested right-action inequality. This is a failure of this bound, not a proof that the true physical operator is singular.

## Immutable execution

[Run 46269908633, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/46269908633), job 141368259393, completed successfully at 15:00 UTC. The science event is 0530c5e3e95a9cfcb2bd1e66cd5e47d7abc4d23c; its actual checkout was 7a647d711f53a25189cd349d7f766dd5179bd8fb and its final governing-rule checked head was 70b50d3d300bfefebc6804c321c883c50616ed58.

The whole canonical actual record in stdout is **5192 bytes**, SHA256 **5ac93d5d0b4c808f586cae098b48ad8eff9e3a1cb56c44ce4e50dbb574d009ff**. The complete raw JSON, byte count and SHA were received and checked. Both children returned zero. GLW/new-high stdout is 439 bytes with SHA256 6e0be91568ac11254f9968dc4b27656b57400cec534f973b19c4b823cac80c38; GRID stdout is empty with the usual empty SHA256. The complete GRID receipt was returned through its own result record.

The source is [fourfold_codazzi_r150_natural_frequency_reception.py](../scripts/fourfold_codazzi_r150_natural_frequency_reception.py), SHA256 f44a8b23a8ba922e69c3b52244803937578886eae3584b58d46aae68d11e1d3f. The [frozen inputs](2026-11-29-R150-first-natural-frequency-reception-inputs.json) have SHA256 7b705ad4bdf90e8f177f33418ad7226ce830651dbc91ab86b012648eb2eedfc7. The workflow is visible-exact-r150-natural-reception.yml.

Parameters were 320 bits, 8192 endpoint grid entries, alpha degree 2048, 2240 intermediate columns, original input modes 97 through 4288 (4192 columns), original natural low rows 97 through 1023 (927 rows), sixteen radial slabs, new bands 1024 through 4096 and 4097 through 1048576, and ratio 9/8. Input weights act before the original ordered receiver. All 2048 alpha shifts and both alias rays were retained.

## All three actual records

The decimal intervals below are outward readable containments of the complete 320-bit intervals in the checked record.

| Complete target | Actual value / containment |
| --- | --- |
| First higher band: pre-J integral | (0.85397203137022, 0.85397203137024) |
| First higher band: natural operator upper bound | (68.8130662878128, 68.8130662878129) |
| First higher band: complete right action | (34.1896886074490, 34.1896886074491) |
| Second higher band: pre-J integral | (0.42812090371083, 0.42812090371085) |
| Second higher band: natural operator upper bound | (34.4979824210191, 34.4979824210193) |
| Second higher band: complete right action | (12.3478272048022, 12.3478272048024) |
| Infinite natural-source right action beyond the full retained window | 0.015 |
| Ordered 927-by-4192 finite weighted column square root | (1.13033435744189, 1.13033435744190) times 10^258 |
| True operator error in that finite receiver | (0.00147819541378819, 0.00147819541378820) |
| Physical low bound and complete local right action including the infinite tail | (1.19939778668159, 1.19939778668160) times 10^259 |
| Requested complete-local-right-action bound below 5.5 | **false** |

The fixed natural-low joint bound in the record is 237. The full finite column upper-bound vector has SHA256 c0ec4d02566bcf5637de2447f8e2e94e12017a6394091a4f99797cc7859c8f53. The complete high-band source identity is fbba9d3e135f4e70d932dbfb991eae8f087df801e11536f06c40fc3d45225cce. These are identities of this computation, not additional successful matrix gates.

The nonlocal, endpoint, positive and independent-mean columns remain separate, exactly as in the original consumer. This local-source computation does not remove their obligations. In particular it does not prove the whole original high inverse or permit setting the high solution to zero in the physical 96-by-96 Schur block.

## Complete old inputs restored, no old scientific target rerun

The required original endpoint input was restored from all 12584 subcells, all 2550 candidate pieces and all 3146 intervals, retaining both branches and every one of the 257 coefficients. Its 245885-byte endpoint receipt has SHA256 3048266ba668164d7d9b5475c5262f1f3568cfe32a6e42c7bb496e4bda6c62b6. The exact original 8192-entry, 1808090-byte raw grid has SHA256 f5daf796446064ba9d39894664d121970366357b6d2258b127c3ef6b82a7eab9.

The complete restoration admitted 207 input files, 13612391 bytes. Its manifest, original-receipt and origins SHA256 values are respectively f6e5f9fe938d897c2b57d3d34e42391455fc6cea9804576d4dcc90b2021a8351, cf82dc3123c4fb7f7aef8068df23a39d0dd732b09448a20032085b5079e91b88 and 8186e7a0d6bf93d5519e43939801c9388c68619f5b4fe04cad821d7191cff72a. The original raw 192-mode trial retains its independent mean and all 62443 bytes, SHA256 c692148e7e84530ed138bdb607ebe9eac645e5af1716e8825a2fbc225d2a406f. The original rotation and source phase are unchanged.

The original completed residual, energy, norm, alpha, quadrature and cohomological targets were not called. The earlier BLIS admission failure remains a 0/3 attempt, and any older unreceived child terminal remains unknown. This complete new result does not retrospectively change those records.

The useful continuation is the already registered complete common physical 128-column proposal and its full directed positive/negative correction, with the original high feedback and both mean equations retained. The present false bound will not be rerun as an optional check. Reproducible scientific payloads remain in stdout, with source, parameters, run and identities recorded here.
