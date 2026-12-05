# Run 42 intermediate Fermi reports

The original run [46154734602, job 141008777374](https://github.com/Rogerhu12/math-research-public/actions/runs/46154734602/job/141008777374) completed successfully. The scientific child returned 0 on 2026-11-28 at 15:18:55 UTC. Its finite trial failed the geometric problem. The [terminal observer](run42-bent-fermi-phase-46154734602-1.json) records the scientific command, input binding and every original document. The [original interpretation](2026-11-28-run42-complete-fermi-and-same-point-mesh-launch.md) records the mesh and numerical conclusions.

Six intermediate measurements occupy 54,395 bytes in the working tree. Their common path is `topics/visible-flex-larger-amplitude/notes/run42-bent-fermi-phase-46154734602-1-stage-NN-return.json`. The listed sizes and SHA-256 digests were checked against the current full contents and the corresponding entries in `scientific_documents`.

| NN | Bytes | SHA-256 |
|---|---:|---|
| 00 | 8424 | `76f755704d34b027e1eeab922f5ad34bac6f75e74bb03c2b24e6f817b0cc72f8` |
| 01 | 8397 | `fcb526606fb1a3420dd90edcd1b284ea37662d3932aed4cd286db5e84978bda6` |
| 02 | 8439 | `46001db17c8f13a16281130d1f551b891f59eabf9f168e4c4c5c379258662c93` |
| 03 | 8451 | `509de85af32dbcd752baf369eda633f8ebbd78f8e8438b00ac2a6c76c2ca184f` |
| 04 | 8481 | `b776e3be839c0ba3bbb3e45e8b379e72fa59c7ba71487b5297f981ddb83889be` |
| 05 | 12203 | `ab72cc7a2db4672cc9b2c1f72986c056251f2d86484f2ce023eb2838104990f7` |

For exact historical bytes use `git show 44b2a225208b2d83076ce381a53a1e31195c3ff4:<path>`. For scientific reproduction, use source commit `1541cfa06cba2ed3f8787cb3c20d21d013af8a7d`, its original environment and dependencies specified in the observer. From the topic directory run

```sh
python -u scripts/resume_20261128/bent_fermi_phase.py \
  --params computations/bent-fermi-phase-design-v1.json \
  --geometry-source scripts/resume_20261126/r753_rectifying_cylinder_and_cap_fans.py \
  --export-source scripts/resume_20261128/closed_body_mesh_terminal.py \
  --out /tmp/run42-reproduction
```

The script writes these JSON measurements after computing each stage and continues with its in-memory state. The six reports are reproducible outputs. Stage 06 and 07, the geometry, summary, observer, numerical sources and parameters stay available. In particular the current stage 06 and 07 files are 15,962 and 25,214 bytes, whereas the terminal observer lists 17,928 and 29,401 bytes. These two pairs of byte representations were not used in this six-file retirement.

## Two intermediate R751 cap diagnostics

The curvature discrepancy was resolved in run 46156319188. The [full original investigation](2026-11-28-R751-cap-forensics-and-original-raw-replay.md) preserves both intermediate reports at their original immutable commits, with the original uncompressed report hashes and the later measured NumPy aliasing cause. The final trace and the run 46153716771 intermediate consumed by the operator script remain in the working tree.

| Run / successful job | Bytes in current compact representation | SHA-256 of those bytes | Source commit |
|---|---:|---|---|
| 46151602924 / 140999229999 | 33261 | `a6d054a3d3c62715256ac37d2908588efe6af716a0e6b0757d4548900308269c` | `72f20474143e769506f86c3760b6eae3bc114655` |
| 46154833248 / 141009083637 | 48424 | `82a8cf6da5f77af724712aabec4ae9331db47f7427bd1251190c77b6b2e75542` | `a3156f3c418987365a450b474fb0e034104b6204` |

Each filename is `r751-actual-curvature-mixed-atlas-RUN-1.json` under the topic's `notes/`. For the exact compact bytes, use the same `44b2a225` commit and full path as above. The original views remain available for [run 46151602924](https://github.com/Rogerhu12/math-research-public/blob/6911c06ce5a90b0cd03232a9a42d0f19fc44e63b/topics/visible-flex-larger-amplitude/notes/r751-actual-curvature-mixed-atlas-46151602924-1.json) and [run 46154833248](https://github.com/Rogerhu12/math-research-public/blob/f6639c3e6825a16a2093f199016bd1794e39ab51/topics/visible-flex-larger-amplitude/notes/r751-actual-curvature-mixed-atlas-46154833248-1.json).

For scientific reproduction use the indicated source commit and the original `visible-larger-r751-cap-forensics.yml` or `visible-larger-r751-trace-cap-operator.yml` workflow environment. Run the corresponding command from the topic directory:

```sh
python -u scripts/resume_20261126/forensic_r751_original_caps.py --report /tmp/r751-forensic.json
python -u scripts/resume_20261126/trace_r751_original_cap_operator.py --report /tmp/r751-operator.json
```

The original forensic replay regenerated its inputs. The final identity tracer regenerated the actual cap matrices and only cited the operator run by number. Neither consumes either retired report. The eight intermediate report files in this note total 136,080 bytes.
