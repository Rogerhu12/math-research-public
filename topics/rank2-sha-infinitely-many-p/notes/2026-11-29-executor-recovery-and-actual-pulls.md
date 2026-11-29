# 2026-11-29：执行器恢复、临时对象重建与实际两库 pull

10:55 UTC 起旧执行器不可用；最后此前实际 pull 为公开10:50:32、私库10:49:59。14:42:16 首次恢复 pwd；旧公开工作树和两库 Git objects 位于 /dev/shm，均已随环境丢失，持久 refs/配置/草稿仍保留。14:42 的首次 pull 在 cd 即失败，不能计作 pull。

按原 blob:none、单 main、稀疏工作树重建，两库采用256提交历史，没有使用depth1。Git对象、工作树均在 /dev/shm；原持久元数据和所有草稿均保留。共享工作盘耗尽引发私库 index.lock 和随后公开 ref.lock 写失败；这些尝试不登记成功。旧可重建 index 精确移至临时空间，字节与SHA已核；最终把两库活动 Git 元数据完整复制到 /dev/shm，再实际 pull --rebase 成功。没有删其他会话文件、没有在本地执行数学代码、没有将凭据写入配置或文件。

第一次两库完整成功：公开 2026-11-29 14:53:03 UTC/main 4f3f76f19ae94089e63dae8b9ba04980dae3e81b；私库14:53:10 UTC/main 8a2cd9b843682a141ea566dbbeda788acdd5193b。四 README 与已读 blob 相同，差异为空，QUEUE 原认领保持。该点关闭此前每小时实际 pull 的客观缺口；之前API快照仍不计作pull。随后每次结论继续实际两库pull，最新已读提交见HANDOFF。

当前工作树 /dev/shm/rank2-public-worktree-20261129-1444、/dev/shm/rank2-private-worktree-20261129-1444；活动gitdir分别 /dev/shm/rank2-public-git-20261129-1452、/dev/shm/rank2-private-git-20261129-1452；objects分别 /dev/shm/rank2-public-objects-20261129-1444、/dev/shm/rank2-private-objects-20261129-1444。根工作区的 math-research-public、math-research 符号链接指向上述工作树。GIT_INDEX_FILE 分库明确指向 /dev/shm/rank2-public-index-20261129-1444、/dev/shm/rank2-private-index-20261129-1444，以免满盘再阻断引用更新。实际pull见证暂存 /dev/shm/rank2-latest-read-20261129-1452.json，并在可写时更新 checkpoints/rank2-latest-read.json。

旧持久草稿 R295§57、R1078§§38–40 尚须按原哈希逐字取回再发布，不能依据登记号假装已经提交。API期已推正文保在 main；不重新发布。活动临时 Git 若再次丢失，直接从已推 main 按同样部分克隆恢复，未推证明仍须保留持久草稿或原 blob/session 文本。

14:57 UTC 执行器再次断连，创建后续提交进程被执行服务拒绝（transport disconnected/recovery timed out）。根立即经API读取main和本题正文确认尚无§13推送，继续依README8小文本备用通道；最新已证实际pull仍是上述14:53两条，未用API更新时间冒充。恢复后先检查可能残留的工作树修改，再实际两库pull和README差异。若先前提交进程有任何残留，按远端已推正文逐字核对，不重复提交。

## 15:53小时边界后的实际重试

15:51:06、15:52:50及15:55:57 UTC再次实际调用执行器均返回“No usable execution environment”。14:53的两库实际pull已超过一小时；当前无法完成新pull，未以API替代。执行器恢复后立即检查残留、实际pull --rebase并只读四README差异。 原v22生产于15:51:07的API作业状态仍为in_progress。备用提交只更新小文本，未声称实际Git同步或生产通过。

## 19:59恢复与薄稀疏重建

19:59执行器返回，旧临时Git已丢。19:59–20:09在/dev/shm以blob:none、稀疏、256历史重建，两库实际pull成功；20:19再次分别pull到b4142bd02811d38e426abe387c1bdc9d767c76e8（20:19:05）及a8fab9597eff96a9c63dc71461017b6c69a5ccef（20:19:35）。第一导数提交36ac6f0经rebase为8bb103d后仍遭非FF，立即pull/retry时signal9；20:24执行服务又失联。20:24:50远端新证明路径404，确认未推。

20:28恢复后原2000临时树亦丢；本次仅稀疏检出所需README/H/open/log/index及结果文本，64历史、blob:none、单main，小缓存/单线程，未完整克隆或删除别会话文件。当前public/private工作树为/dev/shm/rank2-public-worktree-20261129-2028、/dev/shm/rank2-private-worktree-20261129-2028，.git在各树内部；根math-research-public、math-research链接同步。20:28:44公开实际pull到4a91909a896f1d774dfc7a0e931000e7febcdba6，20:29:49私库到e6a4a546c7a71cdaeb167eb06892bed5e03c3d62。

本次发表前再实际pull：公开2026-11-29 20:40:48 UTC/4444328fd00f31cfbb0b6a5b9626b68c7ae10312；私库2026-11-29 20:40:42 UTC/96555f1d5ab179a3cfa001a275b8c09aaf33caee。每次四README差异空，QUEUE正确。所有API快照仍不充作pull；既有原证明由持久草稿哈希还原，依根8直接终端push。

## 20:53 再次失联

R1080第一导数条件定理在001f79135e2ab09d3be1b22c324de2f2b168e681已成功终端推送。其前三次非FF均立即实际pull/rebase并重推；最后成功实际读公开8681eb66a54615af112b440b0e2c60b2ff0c6f98（20:44:44）、私库9a8855e42eebf3a86576d94aecd352b4dbd54655（20:44:50），四README差异空。下一惰性扩展发表前的实际pull返回merge died of signal9/137，20:53后的两次执行探测均transport disconnected；该次没有登记成功。执行器不可用期间仅按根8备用API保小文本，恢复后检查远端已推正文及本地残留，再实际pull，禁止重复重放。
