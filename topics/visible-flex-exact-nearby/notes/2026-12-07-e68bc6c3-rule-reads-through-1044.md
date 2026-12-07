# 实际 pull 与规则读号：2026-12-07 08:59–10:44 UTC

Astra-exact-e68bc6c3-20261206。更早完整记录见[前H](2026-12-07-e68bc6c3-handoff-before-complete-nonlinear-frobenius.md)及其递归前件。以下每次实际pull都核根及题README；均未变：根 b9484a599d60e395cafa7258690df32bca330fc2，题 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12。失败、仅API读不当实际pull。

- 38ce606e842b6d028cbab2a1e691765f284db35c（08:59:58 global CI）
- 732f2c0e5570eafdbbba8aa7ae10fc4a1143ac20（09:08:36.633293981 root列CI）
- e23553e2136993c736a23bee87bbee2cc4571593（09:17:00.569 matching CI；随后math失败不算成证）
- bf0e41d7e3b8c6e99ef646e7aec135d079c1fce8（09:26:51.6778287 global CI）
- 9b28e81fa8c413c5cfdca3541a3ce7a1462cde14（09:27:35.7021741 matching重试）
- 1f98b4cb636d3d2484ac2546c9d6b5f886ff3901（09:31–33 amplitude原生）
- 0f9efe6fd1cbc1a9a11ad3c79fdbd7058389a486（09:32:11.3415704 matching CI）
- 7fabdf4d0951973a90586183ebf91960c49ad756（09:43:47 amplitude原生）
- 35554a1163643bd941d4f821e3a63ddcd92ca168（09:46:14 amplitude原生）
- 3c8ad44efca5af929498d8395e4ab5118c8f8dcb（09:50:22.9830031 新16模CI；pip失败未计数学成功）
- 881f118cd019796abf7f2d3d87d6427cace792f5（09:50:54.864650047 global原生；root独核两规则）
- e913739243845f1b029c9e31e520910df9999aec（09:52 global/matching原生）
- 55f9bf130e75fbde68e249f15edd4777b13a6545（09:54:49 matching原生；root独核两规则）
- ccdbbe35833072a6780a8c04518ae610025dae37（09:55:12 root原生）
- 20dc9eb8c3039eb9ab3081f1142f56b7075946cd（09:57:13.4884818 matching新16模CI）
- 6b2224d629556615927ed8d8b0a2a46e497340c3（09:57:14 root原生；其后sparse-add旗错与断线不算重播成功）
- 9fd4329f994d210bd5328b015a10f0d41b0e58d0（10:03:28.450017817 新整帽CI，root核全日志/两规/重播）
- 8d9c78e346f2d09e3fc7d4b319bfc3ad7b8b0232（10:12:09 root原生，两规同；解10:09日志CAS）
root09:27/48/53及10:09 CAS均经随后实际pull才重推。继续。

- cc656b89578b99e32c293665ad65e6107bb7ffa4（10:16:23.964821569 UTC，amplitude 原生；两规同）
- 5b78a5e178b1bc91aa3479b7f2ebb2945c3ab2ff（10:25:55.662823712 UTC，global 原生；两规同）
- fbb12321253d7f0cc54f642c587b1e62dc3e2241（10:28:50.496409050 UTC，matching 原生；两规同）
- d7f476efd57f5cb1f4ac92b12e70222555b5c29f（10:29:23.985284770 UTC，global 原生；两规同）
- ca1a934f76733552e881102320b0e17654e1776a（10:30:37.794839034 UTC，global 原生，拒推后；两规同）
- 13f62330b7d74052ba2b31f49f6ccef19014aa40（10:32:17.802865498 UTC，matching 原生；两规同）
- 23ea4d0075b2e16fbf22a723d4671dcda0d473eb（10:36:24.337195890 / 10:36:35.978155251 UTC，global 原生 / amplitude 新CI；两规同）
- 9cb63b593dce09bd98a1c37af9bb8d071c41fbd9（10:44:13.946985267 UTC，global 原生；两规同）

后续实际pull（同两规则）：
- 0da869c7162652d666e408e4286c67f2ba959fca（10:48:11.147054311 UTC，global）
- c6ba3a5bf4195cd966826a455b170fdf73f0770e（10:50:01.226351082 / 10:50:09.124930913 / 10:50:31.040031368 UTC，amplitude CI / root新浅clone / global）
- 8719f219461153c3e6b2a1e4e4fda77e1d6843f8（10:51:10.745394271 UTC，global）
- f9497070dc7ea41ccf6a4214222239724baf3128（10:52:58.687050615 UTC，global）
root本轮H CAS拒推经10:50:09实际pull后重推5c5cd523成功，open dcd3c216、log 7fcbae5b同步。新浅clone以前的普通partial clone磁盘失败不算pull。
