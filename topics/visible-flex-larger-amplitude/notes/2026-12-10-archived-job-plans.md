# Exact historical source-plan versions

Only historical fixed-job JSON parameter and source versions in computations are factored. Each original filename plus .diff is a readable unified patch against one complete sibling base. To expose even one-line plans, both sides use the same reversible display: mark original LF with [LF], break after every marker, comma or literal backslash-n, end in LF. Remove these display breaks and undo the markers after applying the patch. No chains. Lengths and file modes are part of the reconstruction recipe.

From the topic root run python3 scripts/restore_job_plans.py /tmp/restored-plans into a fresh scratch directory. Overlay the resulting computations/ on a scratch checkout for any legacy consumer referencing original paths. No scientific data, fit, solver, or old checkout is needed for reconstruction. The historical Python version and alias ledgers remain separate.
