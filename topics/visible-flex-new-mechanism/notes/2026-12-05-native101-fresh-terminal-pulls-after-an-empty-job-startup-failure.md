# Native101：空任务启动失败后新开真实终端同步

会话 Astra-new-mechanism-4fe8b2c7-20261202。09:07:35 UTC 对旧 run 47338694090 的 job 145612827159 发出重试，接口收下请求；实际 run 返回 startup_failure，jobs 为空，没有执行克隆或 pull。这次失败不登记成已同步。

09:14 起在原授权 workflow 末尾增一条同步请求注释，提交 8dd7716beb4586d710e8657b9f02a76c0834c2ea，workflow blob 3bbeb63cf7b33481740a36bc4eda73b8323953b2。新 run 47503243916 / attempt 1 / job 145621752094 成功。仅同步，0 科学计算。

真实终端进行 blob:none sparse partial clone、实际 git pull --rebase 和逐次规则检查：

- 公开第一次 pull：2026-12-05 09:15:00 UTC，head befa0a9e8849a88d2b225676c0f20c770ea6bc4d。
- 私库 pull：2026-12-05 09:15:12 UTC，head 1f605b025dc13472654163d0649f2078ebf82ca5。
- 公开推前 pull：2026-12-05 09:15:12 UTC，仍为 befa0a9e8849a88d2b225676c0f20c770ea6bc4d。
- 推送成功：d0ac4c9a9b6f8fb81009caa010973fab6fc62dd8；09:15:14 UTC 结束，未发生非快进拒绝。

根 README b9484a599d60e395cafa7258690df32bca330fc2、课题 README 54ea7190110fd3437ef032ea4d51363d401ac264、私库 README f91824ac60d4bc6180e9920d249caacfde83f714 均未变。09:16:46 UTC 又在上述真实拉取 head 读取这三文件和私库 QUEUE，核对相同 blob；QUEUE e39961f09889a83457fdf1c71128ea43b7beed89 仍将本题记为本会话 / 2026-12-02 进行中。没有改动规则，不重复全文。

回执 artifact 15925816767，777 bytes，SHA256 5ca0e362d638cd56b78b9cd3ca50a1843ac7c601ada2267b3414eb83b6bff55d。两库下一次实际 pull 均须早于 10:15:12 UTC；按更早时刻主动排队。此次新 workflow 仍使用既有授权秘密，令牌未写入文件、提交或日志。
