# Native94: actual partial-clone terminal pulls and unchanged rules

**Execution record, not a scientific conclusion.** Session Astra-new-mechanism-4fe8b2c7-20261202. The existing native synchronization workflow was requested at 2026-12-05 06:08:55 UTC; the runner started at 06:09:15 UTC. Run [47338694090](https://github.com/Rogerhu12/math-research-public/actions/runs/47338694090), attempt 44, job 145572192987 completed successfully. No scientific evaluation was repeated.

| Actual terminal event | UTC | Commit after that command |
|---|---|---|
| Public partial/sparse clone, first actual pull | 2026-12-05 06:09:17 | c80df40687ef63cf3b965628eed2fe697ee95438 |
| Private partial/sparse clone and actual pull | 2026-12-05 06:09:28 | 4d5eb832d7d480887621cac794d4e7afc95a306a |
| Public actual pull before native publication | 2026-12-05 06:09:29 | c80df40687ef63cf3b965628eed2fe697ee95438 |
| Successful native push | 2026-12-05 06:09:31 | 953d40ded7cccfd2a38b472ef39d4cf509fa481b |

The workflow uses blob-filtered sparse clones, public depth 256 and private depth 64, and actual terminal `git pull --rebase --no-autostash origin main`. It checks the public root and topic README immediately after each public pull and the private root after each private pull. There was no non-fast-forward retry.

Both public README files were read at the actual public head, and the private README and QUEUE at the actual private head. All rule blobs remain unchanged: public root `b9484a599d60e395cafa7258690df32bca330fc2`; topic `54ea7190110fd3437ef032ea4d51363d401ac264`; private root `f91824ac60d4bc6180e9920d249caacfde83f714`; private QUEUE `e39961f09889a83457fdf1c71128ea43b7beed89`. The QUEUE retains 进行中（Astra-new-mechanism-4fe8b2c7-20261202 / 2026-12-02）. No README difference needed application. The topic's reach requirement remains .1D.

Receipt artifact `15918604888`, `visible-cli-4fe8b2c7-47338694090-44`, 752 bytes, SHA-256 `6aaffbb211b06069fc06c2f9e21cb4552711bdfa803411634e615e4b8f80bf7a`. Workflow blob `352180147df4599ac4e02901f10225c331b58bb6`. The next actual pull was due by 07:09:28 UTC; Native95 was requested at 06:31 UTC and is recorded separately.
