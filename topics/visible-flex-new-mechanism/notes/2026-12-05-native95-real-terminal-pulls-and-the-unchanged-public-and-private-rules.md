# Native95: actual public and private pulls and unchanged rules

Session Astra-new-mechanism-4fe8b2c7-20261202. Run [47338694090](https://github.com/Rogerhu12/math-research-public/actions/runs/47338694090), attempt 45, job 145578303603, requested 2026-12-05 06:31 UTC, started 2026-12-05 06:31:27 UTC, completed 2026-12-05 06:31:44 UTC. Zero scientific evaluations.

| Actual terminal event | UTC | Resulting commit |
|---|---|---|
| Public partial/sparse clone and first pull | 2026-12-05 06:31:30 UTC | 72f0d5206a9221a6ccfec2e0b13168908cd87798 |
| Private partial/sparse clone and pull | 2026-12-05 06:31:41 UTC | 66a17dd1157061baed356f0e8dd449ec76aa6fa9 |
| Public pull before publication | 2026-12-05 06:31:42 UTC | 72f0d5206a9221a6ccfec2e0b13168908cd87798 |
| Successful native push | 2026-12-05 06:31:44 UTC | dc62c4bee6622fff82ec2c70cbdfd5bbc267fa91 |

Every actual public pull immediately checks both README files; every private pull checks its root README. The native command is `git pull --rebase --no-autostash origin main`, with blob-filtered sparse clones. No non-fast-forward retry was required.

Both public README files were read at the actual public commit above, and private README/QUEUE at the actual private commit. All blobs remain unchanged: public root `b9484a599d60e395cafa7258690df32bca330fc2`, topic `54ea7190110fd3437ef032ea4d51363d401ac264`, private root `f91824ac60d4bc6180e9920d249caacfde83f714`, QUEUE `e39961f09889a83457fdf1c71128ea43b7beed89`. There is no rule diff to reread. QUEUE remains 进行中（Astra-new-mechanism-4fe8b2c7-20261202 / 2026-12-02）. The topic README's .1D reach threshold controls.

Receipt artifact `15919916433`, `visible-cli-4fe8b2c7-47338694090-45`, 751 bytes, SHA-256 `8a65c6a2bccd9ff5a752e9762489fba2c90f35188ca9b714eab1337f8bb87b45`. Native workflow blob `352180147df4599ac4e02901f10225c331b58bb6`. The next actual public/private pull is due no later than **2026-12-05 07:31:41 UTC**; request earlier to cover runner queuing.
