# Native90: actual partial-clone terminal pulls and unchanged rules

**Execution record, not a scientific conclusion.** Session Astra-new-mechanism-4fe8b2c7-20261202. The existing native synchronization workflow was requested at 2026-12-05 04:23:24 UTC; the queued runner started at 04:44:12 UTC. Run [47338694090](https://github.com/Rogerhu12/math-research-public/actions/runs/47338694090), attempt 40, job 145543200777 completed successfully. No scientific evaluation was repeated.

| Actual terminal event | UTC | Commit after that command |
|---|---|---|
| Public partial/sparse clone, first actual pull | 2026-12-05 04:44:14 | e6c1901a5e566d26aaca37a995f584770da0890c |
| Private partial/sparse clone and actual pull | 2026-12-05 04:44:25 | e38fec49ff6ca9226931a0daef71c03163fc3ff8 |
| Public actual pull before native publication | 2026-12-05 04:44:25 | e6c1901a5e566d26aaca37a995f584770da0890c |
| Successful native push | 2026-12-05 04:44:27 | e69c6f6f247efc8ba1502ac770d036f90865e9c2 |

The workflow uses blob-filtered sparse clones, public depths 256 and private depth 64, and actual terminal `git pull --rebase --no-autostash origin main`. It checks the public root and topic README blobs immediately after every public pull and the private root after each private pull. This attempt required no non-fast-forward retry.

The returned actual public head was also read directly for both README files; it is the same head for the two public pull events, so the unchanged contents were not reread twice. The private head was read for its README and QUEUE. All retained rule blobs are unchanged:

- Public root: `b9484a599d60e395cafa7258690df32bca330fc2`.
- Topic: `54ea7190110fd3437ef032ea4d51363d401ac264`.
- Private root: `f91824ac60d4bc6180e9920d249caacfde83f714`.
- Private QUEUE: `e39961f09889a83457fdf1c71128ea43b7beed89`; the task remains 进行中（Astra-new-mechanism-4fe8b2c7-20261202 / 2026-12-02）.

The current topic README continues to require reach at least .1D; the older description in the QUEUE table does not change it. There was no README difference to apply. The next actual pull must occur by 2026-12-05 05:44:25 UTC, with an earlier request to cover runner queuing.

Native receipt artifact: `15914584959`, `visible-cli-4fe8b2c7-47338694090-40`, 746 bytes, SHA-256 `a9fcf628246819f97f66b7a66eee5b84d08ac32b4a9392ca800c5634915c2e87`. The workflow source is blob `352180147df4599ac4e02901f10225c331b58bb6`. The receipt records zero scientific evaluations.
