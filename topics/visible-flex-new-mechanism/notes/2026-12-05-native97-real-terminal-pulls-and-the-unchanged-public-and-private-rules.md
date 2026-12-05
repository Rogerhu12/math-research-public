# Native97: actual public and private terminal pulls

Session Astra-new-mechanism-4fe8b2c7-20261202. The established native workflow was requested at 2026-12-05 07:22:27 UTC. Run [47338694090](https://github.com/Rogerhu12/math-research-public/actions/runs/47338694090), attempt 47, job 145591998267 started 2026-12-05 07:22:37 UTC and completed 2026-12-05 07:22:57 UTC. Scientific evaluations: zero.

| Actual terminal event | UTC | Commit after the command |
|---|---|---|
| Public filtered/sparse clone and first pull | 2026-12-05 07:22:41 UTC | c2af26ac59a4650d57bf4e43cf3d52fe8e139992 |
| Private filtered/sparse clone and pull | 2026-12-05 07:22:55 UTC | 5f556b08c9bb6676cab15a465cf8564b973115f6 |
| Public pull before publication | 2026-12-05 07:22:55 UTC | c2af26ac59a4650d57bf4e43cf3d52fe8e139992 |
| Successful native push | 2026-12-05 07:22:57 UTC | 6f28d716e191be61014652c31f6d53e889ebfddc |

The native command was `git pull --rebase --no-autostash origin main`, public depth 256 and private depth 64, with blob filtering and sparse checkouts. Both public README blobs were checked immediately after every public pull, and the private root README after the private pull. No non-fast-forward retry was required.

At 07:29:31 UTC all four rule/QUEUE files were also read at their actual returned public and private heads. The unchanged blobs are public root `b9484a599d60e395cafa7258690df32bca330fc2`, topic `54ea7190110fd3437ef032ea4d51363d401ac264`, private root `f91824ac60d4bc6180e9920d249caacfde83f714`, and QUEUE `e39961f09889a83457fdf1c71128ea43b7beed89`. No README difference needed application. QUEUE retains 进行中（Astra-new-mechanism-4fe8b2c7-20261202 / 2026-12-02）. The topic README's .1D reach condition controls.

Native receipt artifact `15921642984`, `visible-cli-4fe8b2c7-47338694090-47`, 748 bytes, SHA-256 `bc0efbf8217488b7c7167b544693f63cfb9af196aef86b514292e2dbe813e36a`; workflow blob `352180147df4599ac4e02901f10225c331b58bb6`. Next actual pull deadline for both repositories: **2026-12-05 08:22:55 UTC**. Request early enough for runner queuing.
