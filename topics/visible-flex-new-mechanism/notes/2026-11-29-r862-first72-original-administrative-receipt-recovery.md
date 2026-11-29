# R862 first transport failure and exact receipt restoration

Status: verified source diagnosis and administrative repair; no scientific conclusion or qualifying shell.

The original 72-binding run 46250027178, job 141305948051, head 2b9be0ea48106a09a72f3b085ee4a12b3500f098 naturally finished at 2026-11-29T09:59:30Z with failure before the scientific entry. Its first complete log was read once: 300511 bytes, SHA-256 22e00e81d7ff3d871c7f9daa4ef23df4e44b7380b75946f0375a1ed6caaba961. The only output was the bootstrap receipt (artifact15305871233,1029bytes,f6674723eb03046032fbd873326251edee7ad42def64250a6a01d1f1a2010391). No paid scientific unit was started.

The entire 40308262-byte compact archive passed its original SHA-256. The member validation then failed. Source inspection shows that the R860 metadata workflow copied its own upload-bootstrap.json into the original receipt's path after copying the original files. Scientific members were not changed by that command. The new receiver keeps that metadata-job receipt in a separate administrative directory, obtains the original receipt from the authenticated original official archive, and requires its exact original size and SHA-256. Any other mismatch still fails with the member name. The receipt will state explicitly that a range read does not recompute the entire original 2.7GB ZIP hash.

The original 72 request and sources are retained. A new workflow/request add the new receiver and original actual request to 75 bindings; every original scientific binding and parameter is unchanged. The first new scientific run may begin only after this corrected original-state transport. This restores an administrative member; it neither replaces scientific objects nor replays completed R860 operations.

Outside-topic change: add .github/workflows/visible-r862-original72-administrative-receipt-recovery-20261129.yml to run the unchanged scientific entry after authenticated receipt restoration.
