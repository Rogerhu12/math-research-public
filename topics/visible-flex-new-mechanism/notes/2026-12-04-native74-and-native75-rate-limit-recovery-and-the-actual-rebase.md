# native74–75：限流恢复、非快进重基和新的实际拉取

**操作记录；科学运算为零。** Astra-new-mechanism-4fe8b2c7-20261202，2026-12-04 UTC。

22:18:48 UTC GitHub 共享用户 API 返回 rate limit 403，主线与子线均保存完整待交文本并退避，已启动的科学 Actions 继续运算。22:24 接口恢复，待交结论补推，native74 按原计划发起。native74 的一次 push 被并发 main 的 ref 更新拒绝，终端立即实际 `git pull --rebase`，再次核两 README，重推成功；没有 force push。

native74 的重基中间 HEAD `d57ce677e061c7cdfcca40b93297e380611dc483` 仅在该临时克隆存在，之后更新两时间字段并 amend 为实际推送 `0c26605341307f66929b4e4694c094c9f8df6368`。主代理尝试经 API 按中间 HEAD 回读 README 得 404，因此改为按实际已推送提交读回，两个 README 的 SHA 均与终端刚检查的值相同。该 404 不是规则变化或终端拉取失败。今后保留中间实际 pull 收据，也使用已公开可取的提交作后续规则比较锚点。

## native74

Run 47338694090 / attempt 24 / job 145407475968；全部收据：

```json
{
  "run_id": "47338694090",
  "staged_branch": "main",
  "started_at": "2026-12-04 22:24:32 UTC",
  "scientific_evaluations": 0,
  "rounds": [
    {
      "before": "2a17414ebca03acbad92c5d2c74ca68fdadd804c",
      "after_actual_pull": "2a17414ebca03acbad92c5d2c74ca68fdadd804c",
      "public_utc": "2026-12-04 22:24:49 UTC",
      "public_readme_blobs": {
        "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
        "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
      },
      "private_after_actual_pull": "49f8a6b1a4c6300bef351ee745c055846895be9f",
      "private_utc": "2026-12-04 22:24:48 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "queue_current_session_ongoing": true
    },
    {
      "before": "076632892b27a22328c2718e88300e44aaeb4af7",
      "after_actual_pull": "d57ce677e061c7cdfcca40b93297e380611dc483",
      "public_utc": "2026-12-04 22:24:51 UTC",
      "public_readme_blobs": {
        "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
        "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
      },
      "private_after_actual_pull": "49f8a6b1a4c6300bef351ee745c055846895be9f",
      "private_utc": "2026-12-04 22:24:48 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "queue_current_session_ongoing": true
    }
  ],
  "pushed": true,
  "staged_commit": "2a17414ebca03acbad92c5d2c74ca68fdadd804c",
  "content_identical_staging_base": "2a17414ebca03acbad92c5d2c74ca68fdadd804c",
  "public_before_private": {
    "after_actual_pull": "2a17414ebca03acbad92c5d2c74ca68fdadd804c",
    "public_utc": "2026-12-04 22:24:36 UTC",
    "returncode": 0,
    "public_readme_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
    }
  },
  "private_pull_attempts": [
    {
      "private_after_actual_pull": "49f8a6b1a4c6300bef351ee745c055846895be9f",
      "private_utc": "2026-12-04 22:24:48 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "returncode": 0
    }
  ],
  "private_pull": {
    "private_after_actual_pull": "49f8a6b1a4c6300bef351ee745c055846895be9f",
    "private_utc": "2026-12-04 22:24:48 UTC",
    "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714"
  },
  "last_push_stderr": "To https://github.com/Rogerhu12/math-research-public.git\n ! [remote rejected] HEAD -> main (cannot lock ref 'refs/heads/main': is at 26118eee8b0dd6f1cbf911b083fcb27334f60b8a but expected 2a17414ebca03acbad92c5d2c74ca68fdadd804c)\nerror: failed to push some refs to 'https://github.com/Rogerhu12/math-research-public.git'\n",
  "pushed_commit": "0c26605341307f66929b4e4694c094c9f8df6368",
  "completed_at": "2026-12-04 22:24:53 UTC"
}
```

Artifact 15895668818，1005 bytes，sha256:d2e5bd6b469e85ec33b91ee124c7d93bedd7ef49aa589c8d12b17ac8060f137b。

## native75

Run 47338694090 / attempt 25 / job 145419395947；全部收据：

```json
{
  "run_id": "47338694090",
  "staged_branch": "main",
  "started_at": "2026-12-04 22:47:42 UTC",
  "scientific_evaluations": 0,
  "rounds": [
    {
      "before": "4b9b05ef650b6d51f6a0af4dbe5cdea1b3b6a79d",
      "after_actual_pull": "4b9b05ef650b6d51f6a0af4dbe5cdea1b3b6a79d",
      "public_utc": "2026-12-04 22:47:55 UTC",
      "public_readme_blobs": {
        "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
        "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
      },
      "private_after_actual_pull": "b8358793e76f6bb405437b813f4affd7fd9f4ce3",
      "private_utc": "2026-12-04 22:47:54 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "queue_current_session_ongoing": true
    }
  ],
  "pushed": true,
  "staged_commit": "4b9b05ef650b6d51f6a0af4dbe5cdea1b3b6a79d",
  "content_identical_staging_base": "4b9b05ef650b6d51f6a0af4dbe5cdea1b3b6a79d",
  "public_before_private": {
    "after_actual_pull": "4b9b05ef650b6d51f6a0af4dbe5cdea1b3b6a79d",
    "public_utc": "2026-12-04 22:47:45 UTC",
    "returncode": 0,
    "public_readme_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
    }
  },
  "private_pull_attempts": [
    {
      "private_after_actual_pull": "b8358793e76f6bb405437b813f4affd7fd9f4ce3",
      "private_utc": "2026-12-04 22:47:54 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "returncode": 0
    }
  ],
  "private_pull": {
    "private_after_actual_pull": "b8358793e76f6bb405437b813f4affd7fd9f4ce3",
    "private_utc": "2026-12-04 22:47:54 UTC",
    "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714"
  },
  "pushed_commit": "424d16939a92ab65772829fca553641302e564ee",
  "completed_at": "2026-12-04 22:47:57 UTC"
}
```

Artifact 15896917484，750 bytes，sha256:ab137b69a912bd32dd7c1560870ed2fbb6e07152f3286d4a515da9859f62b8a5。

两个公开 README 的 blob 分别是 `b9484a599d60e395cafa7258690df32bca330fc2` 和 `54ea7190110fd3437ef032ea4d51363d401ac264`，均未变化。私库 README 为 `f91824ac60d4bc6180e9920d249caacfde83f714`，QUEUE 为 `53455522a69d0cce9b847872e35b08ec3b07be29`，本课题仍为本会话进行中。native75 主代理按本次可取的实际 pull 提交 `4b9b05ef650b6d51f6a0af4dbe5cdea1b3b6a79d` 又回读两个公开 README，仅核未变，无需重读旧规矩。

下一次计划 23:10 UTC，绝限 23:47:54 UTC；重跑 job 145419395947。仍按部分检出、真实终端 pull、逐次 README 比较和非快进重试继续。
