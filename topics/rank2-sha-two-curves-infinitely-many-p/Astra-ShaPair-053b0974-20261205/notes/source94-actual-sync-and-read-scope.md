# Source94: actual synchronization and reading scope

GitHub Actions run 48466934693 attempt 5, job 148986113345, completed successfully. Root read the entire decoded job log, 7,381 bytes (SHA256 b2389cf00d0bbf560183b432b3b1d7f842a392548021f52ab9d02236fab61547, including its initial BOM). The job actually executed a partial clone and a main pull in each source. The two receipts give:

- Public ca8b15edcc50240ccf9b749601e235e5d6e826e8 at 2026-12-10 07:46:32 UTC. Root b9484a599d60e395cafa7258690df32bca330fc2 and topic 4efd0d91f756df1546b584bfcb5a0b57dd2a821b unchanged; clean.
- Private 25a2e67ef90f05b213adebfaf9b9a5b2efcb4451 at 2026-12-10 07:49:36 UTC. Root f91824ac60d4bc6180e9920d249caacfde83f714 unchanged; clean.

The previous private success was 06:46:01 UTC. A local pull hit a slow-transfer failure, then the host disconnected and the API had its rate limit; the metadata-only job started at 07:45:10 UTC, but the private receipt was 3 min 35 s beyond the hourly interval. A concurrent native retry timed out, and another private clone ended in a signal-9 fetch failure. None is counted as a successful pull. Start the next cycle early. The actual normal public pulls before R305, R306, R307 are in the publication receipts.

## Scope of the source increment

From the previous public read to b5090ade2c499078090928c6126c99bf7c880ac6, root read the native in-scope name-status diff, the complete new peer 7c14e9b2 HANDOFF and log, the mother HANDOFF and all new log lines. Peer 7c14's R1 proof had already been read in full. The subsequent API comparison through ca8b15ed covered 43 commits and 172 listed files. The 118 entries of the pair-topic directory were compared directly at both endpoints: only this session changed between those endpoints. Root read the mother HANDOFF at the final public cut and the additions to its log in that last comparison. R1578 includes the fixed-positive-depth complex-value result in that source's own setup; R1580's integral interpolant preserves specified one-prime faces and does not assert all mixed values or a new original center bound. No claim of a full proof audit of every new mother manuscript is made.

Nine prefix issues were returned, with no new title. The overlap from 06:42:59 on #84, #85 and #86 yielded respectively 0, 5 and 0 comments. The five #85 comments are our R303 through R307 receipts; R306/R307 were posted after API recovery. The other six issues' update dates predate the overlap.

In the private source 22 directory entries were compared at the two immutable cuts. The two changed sessions' HANDOFFs were read in full and their logs had the old files as exact prefixes. Only read metadata is recorded:

- 484698d4: HANDOFF blob 7a417839b2cfca6f7740f76742e02279777a9669; log blob 774870605d03213c39bd5b667273c20b25479d9e; all 861 added characters read.
- d05e1c1f: HANDOFF blob 8b137ea6435e0be6e1b56a39e9a121bb4e565c73; log blob 4e427990dc991309d4c4406675377f7f2ad0d3ae; all 6,740 added characters read.
- QUEUE blob 31ee37ebbb277ad0fc71e7b7557c5357746cfe5d: the requested topic row still has the correct multi-session status. Route report blob 57da5ce49308df184a46661a834c6eb26964ad98 unchanged.

The API outage was observed at 07:23:31 UTC; the next main-ref probe succeeded at 07:44:48 UTC. At public main d29f57078015b01ac7fe8c12e65a5484e6d2f4a0 both R306 and R307 matched their complete registered proof texts. This is a remote read, not a literal pull.
