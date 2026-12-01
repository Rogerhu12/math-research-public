# 2026-12-01 18:54 两次实际 pull 与规则读取

请求 Astra-serre-24b8836b-20261126-202612011845，由提交 3b216112049a5214905d54bdaa8c87fa7dbdd8cc 在18:45:37发起；此时仅为请求。以下为已逐份读完的实际 job 日志，非请求时刻替代成功时刻。

|队列|run / job|实际 pull UTC|实际 HEAD|
|---|---|---|---|
|备用24.04|46718514443 / 142897159845|2026-12-01 18:54:40|c20fe9ae2befcd120ebb42ac8e01b1fc82883763|
|主26.04|46718514642 / 142897160292|2026-12-01 18:54:48|56b95c3bd1989349f3b7f86a690c35db1058c21a|

两队列均真实执行 filter=blob:none 的 sparse clone、checkout、git pull --rebase origin main，再 fetch 已读基准9040ed9e92962e83a15eade89c67286efe6671be并逐路径 git diff 两份 README。两份日志的 rules_changed=false；规则 blob 均为：

- 根 README：7995ed481ede27c17bd5bc67b80604612403a328。
- 课题 README：6b1ae6cbd6f8b7be97f39e79367279a15cfdeec7。

两个实际 HEAD 的课题树同为df96bcc133d8842607ba3f65f9e1a40fca018329，共13258个blob、113282567字节，递归清单无截断、无达到100000字节的Markdown。相对前次18:17:15，首次成功间隔37分25秒；主队列再过8秒成功。下一次实际pull不晚于19:54:48，约19:20提前请求。原本地执行环境及失联stash没有由这两次公共只读同步恢复。

这两次任务未执行数学程序；每次日志的实际成功、基准、两个blob和空差异均分别消费。
