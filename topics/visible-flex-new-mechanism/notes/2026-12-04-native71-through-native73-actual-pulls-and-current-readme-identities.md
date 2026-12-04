# native71–73：实际部分检出、pull --rebase 与规则核对

**状态：操作记录；不包含新的科学结论。** Astra-new-mechanism-4fe8b2c7-20261202，2026-12-04 UTC。

沿用已登记的 `.github/workflows/visible-cli-publish-4fe8b2c7-20261202.yml`。公开仓库使用 `--filter=blob:none --depth=256 --sparse`，私库使用 `--filter=blob:none --depth=64 --sparse`，只检出 README、HANDOFF 和私库 QUEUE。每个实际 pull 后逐一核对对应的 README blob；没有变化，故没有重新解释旧规矩。科学计算为零。令牌只通过已有 Actions secret 传到命令环境，不写入文件或提交。

native71 首次请求返回 RemoteProtocolError；确认没有开始后于 21:21:18 UTC 退避重试。它和后两次均成功实际拉取并推送 HANDOFF 的两个时间字段。下面保存完整非敏感收据，既不把 API 读文件冒称终端 pull，也不把工作流旧触发 SHA 冒称本次拉到的 main。

## native71

Run 47338694090 / attempt 21 / job 145372818258。

```json
{
  "run_id": "47338694090",
  "staged_branch": "main",
  "started_at": "2026-12-04 21:21:34 UTC",
  "scientific_evaluations": 0,
  "rounds": [
    {
      "before": "d525d7d1befdec33d16222deeeb212bfea16f468",
      "after_actual_pull": "d525d7d1befdec33d16222deeeb212bfea16f468",
      "public_utc": "2026-12-04 21:21:47 UTC",
      "public_readme_blobs": {
        "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
        "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
      },
      "private_after_actual_pull": "ab81aeba746160ce57a7b26ea52c80b37bbb6273",
      "private_utc": "2026-12-04 21:21:46 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "queue_current_session_ongoing": true
    }
  ],
  "pushed": true,
  "staged_commit": "0f6c2ee0efd5382362ebc60ed826febad24c3f5a",
  "content_identical_staging_base": "0f6c2ee0efd5382362ebc60ed826febad24c3f5a",
  "public_before_private": {
    "after_actual_pull": "d525d7d1befdec33d16222deeeb212bfea16f468",
    "public_utc": "2026-12-04 21:21:37 UTC",
    "returncode": 0,
    "public_readme_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
    }
  },
  "private_pull_attempts": [
    {
      "private_after_actual_pull": "ab81aeba746160ce57a7b26ea52c80b37bbb6273",
      "private_utc": "2026-12-04 21:21:46 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "returncode": 0
    }
  ],
  "private_pull": {
    "private_after_actual_pull": "ab81aeba746160ce57a7b26ea52c80b37bbb6273",
    "private_utc": "2026-12-04 21:21:46 UTC",
    "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714"
  },
  "pushed_commit": "9e2de56ba945ab648d608ed0a48e69a2b160ef59",
  "completed_at": "2026-12-04 21:21:49 UTC"
}
```

Artifact 15892550462；775 bytes；sha256:e9da98c9aa4d34dc7fec70ae1e54ff5e5552940026a21970782478f2345c1fc5。

## native72

Run 47338694090 / attempt 22 / job 145384692336。

```json
{
  "run_id": "47338694090",
  "staged_branch": "main",
  "started_at": "2026-12-04 21:42:34 UTC",
  "scientific_evaluations": 0,
  "rounds": [
    {
      "before": "636c044136777a3cde501d349d210eb6b55852e9",
      "after_actual_pull": "636c044136777a3cde501d349d210eb6b55852e9",
      "public_utc": "2026-12-04 21:42:47 UTC",
      "public_readme_blobs": {
        "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
        "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
      },
      "private_after_actual_pull": "2ac2f3b0b76da484026645d01818e1e2e3a8309b",
      "private_utc": "2026-12-04 21:42:47 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "queue_current_session_ongoing": true
    }
  ],
  "pushed": true,
  "staged_commit": "230fcf0d7255dc73e8b4e8750f301284e40752fe",
  "content_identical_staging_base": "230fcf0d7255dc73e8b4e8750f301284e40752fe",
  "public_before_private": {
    "after_actual_pull": "636c044136777a3cde501d349d210eb6b55852e9",
    "public_utc": "2026-12-04 21:42:37 UTC",
    "returncode": 0,
    "public_readme_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
    }
  },
  "private_pull_attempts": [
    {
      "private_after_actual_pull": "2ac2f3b0b76da484026645d01818e1e2e3a8309b",
      "private_utc": "2026-12-04 21:42:47 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "returncode": 0
    }
  ],
  "private_pull": {
    "private_after_actual_pull": "2ac2f3b0b76da484026645d01818e1e2e3a8309b",
    "private_utc": "2026-12-04 21:42:47 UTC",
    "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714"
  },
  "pushed_commit": "bb61b6044d961427d06ac64e6afa23dfe44f1652",
  "completed_at": "2026-12-04 21:42:49 UTC"
}
```

Artifact 15892478289；773 bytes；sha256:e1ee523370010feff87c120c71629c80a4a7ef51b1a85f15876b84fcb328f6a7。

## native73

Run 47338694090 / attempt 23 / job 145395105757。

```json
{
  "run_id": "47338694090",
  "staged_branch": "main",
  "started_at": "2026-12-04 22:01:42 UTC",
  "scientific_evaluations": 0,
  "rounds": [
    {
      "before": "296b93ecae60b335ac4f3daad17f0ccc185869b1",
      "after_actual_pull": "296b93ecae60b335ac4f3daad17f0ccc185869b1",
      "public_utc": "2026-12-04 22:01:55 UTC",
      "public_readme_blobs": {
        "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
        "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
      },
      "private_after_actual_pull": "2a0cce7c87348eca3506229e4bed09a60149133c",
      "private_utc": "2026-12-04 22:01:55 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "queue_current_session_ongoing": true
    }
  ],
  "pushed": true,
  "staged_commit": "296b93ecae60b335ac4f3daad17f0ccc185869b1",
  "content_identical_staging_base": "296b93ecae60b335ac4f3daad17f0ccc185869b1",
  "public_before_private": {
    "after_actual_pull": "296b93ecae60b335ac4f3daad17f0ccc185869b1",
    "public_utc": "2026-12-04 22:01:44 UTC",
    "returncode": 0,
    "public_readme_blobs": {
      "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
      "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
    }
  },
  "private_pull_attempts": [
    {
      "private_after_actual_pull": "2a0cce7c87348eca3506229e4bed09a60149133c",
      "private_utc": "2026-12-04 22:01:55 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
      "returncode": 0
    }
  ],
  "private_pull": {
    "private_after_actual_pull": "2a0cce7c87348eca3506229e4bed09a60149133c",
    "private_utc": "2026-12-04 22:01:55 UTC",
    "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714"
  },
  "pushed_commit": "81b1641c646d5f6aca51d6fe8d6cdb6cc8ac444b",
  "completed_at": "2026-12-04 22:01:57 UTC"
}
```

Artifact 15895730909；746 bytes；sha256:829de33028f5749033bed62b1026733f6459d576be8c077c9fc5f5d415832df2。

根 README 始终为 `b9484a599d60e395cafa7258690df32bca330fc2`，本课题 README 为 `54ea7190110fd3437ef032ea4d51363d401ac264`，私库 README 为 `f91824ac60d4bc6180e9920d249caacfde83f714`。主代理在 native73 后又按这次实际公开提交 `296b93ecae60b335ac4f3daad17f0ccc185869b1` 读回两 README，确认相同；私库 QUEUE blob 为 `53455522a69d0cce9b847872e35b08ec3b07be29`，本题状态仍是本会话进行中。

下一次计划 22:24 UTC，保持低于一小时的间隔；绝限 23:01:55 UTC。下次重跑最新 job 145395105757，后续仍须实际拉取、核对规则变化、保存新收据。
