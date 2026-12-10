# Archived source versions: exact restoration

Only historical 13 November exact-resume Python variants in notes are factored. For each variant the complete sibling base is still in notes and the original filename plus .diff is a standard readable unified patch against that one base. There are no chains. No model calculation, output reconstruction, remote archive, or historical checkout is needed. The ledger records modes, byte lengths, Git blobs, SHA-256, patch SHA-256 and the pre-change head.

From the topic root run python3 scripts/restore_archived_versions.py /tmp/old-notes-scratch with an empty target. Overlay that scratch notes/ on a scratch checkout before invoking a historical consumer of any original path or hash. The publisher did this reconstruction and compared every recovered byte directly to its original before publishing. Bases of the existing relative aliases are excluded. Active computations, their sources, and all original parameter and output records are unchanged.
