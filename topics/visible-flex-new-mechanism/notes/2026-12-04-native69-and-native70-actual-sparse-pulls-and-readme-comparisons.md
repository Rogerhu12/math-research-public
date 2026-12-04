# 第69、70次实际部分克隆拉取与规则差异检查

**操作记录，不含新的科学计算。** 公私均由公开Actions中的终端git执行filter=blob:none与非cone稀疏检出；每次实际pull后检查根/课题README，NFF立即pull --rebase再推；未force。
根按receipt的实际heads读取三README与QUEUE。根README b9484a599d60e395cafa7258690df32bca330fc2、题README 54ea7190110fd3437ef032ea4d51363d401ac264、私根f91824ac60d4bc6180e9920d249caacfde83f714在两轮均未变。
69时QUEUE变bf7467e14ee55ad538354a946b1cf566d72c30bf，70时变b566b52f202f1493c2b75cb21808d862c3a560aa；本题状态行分别与前次逐字相同，仍为Astra-new-mechanism-4fe8b2c7-20261202/2026-12-02进行中，其余课题改变未覆盖。
69：attempt19/job145345987988，工件15888015044/776B/e9ecf189913939f68174d6df4d00173ce6cb51de34d10f42a0585f3e98a03da1。
70：attempt20/job145358687160，工件15890212737/781B/e5279ca5afde78e3d4d0e01fa783a45956290e832f5b56dbdbe7019564e33e1c。
两实际操作receipt如下，0科学：

```json
{
  "native69": {
    "run_id": "47338694090",
    "staged_branch": "main",
    "started_at": "2026-12-04 20:35:18 UTC",
    "scientific_evaluations": 0,
    "rounds": [
      {
        "before": "94698680d922272bee7df82f4d32a8441e45cdc0",
        "after_actual_pull": "89ad991a3b821815b24c7a4c2b4e6dd08b9390fc",
        "public_utc": "2026-12-04 20:35:32 UTC",
        "public_readme_blobs": {
          "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
          "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
        },
        "private_after_actual_pull": "5bb9bb2923418688c832caad6a95bc9579d7efd6",
        "private_utc": "2026-12-04 20:35:32 UTC",
        "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
        "queue_current_session_ongoing": true
      }
    ],
    "pushed": true,
    "staged_commit": "94698680d922272bee7df82f4d32a8441e45cdc0",
    "content_identical_staging_base": "94698680d922272bee7df82f4d32a8441e45cdc0",
    "public_before_private": {
      "after_actual_pull": "94698680d922272bee7df82f4d32a8441e45cdc0",
      "public_utc": "2026-12-04 20:35:22 UTC",
      "returncode": 0,
      "public_readme_blobs": {
        "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
        "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
      }
    },
    "private_pull_attempts": [
      {
        "private_after_actual_pull": "5bb9bb2923418688c832caad6a95bc9579d7efd6",
        "private_utc": "2026-12-04 20:35:32 UTC",
        "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
        "returncode": 0
      }
    ],
    "private_pull": {
      "private_after_actual_pull": "5bb9bb2923418688c832caad6a95bc9579d7efd6",
      "private_utc": "2026-12-04 20:35:32 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "pushed_commit": "c2ac51ce0046e2d12bb4ba2123043da01d95f300",
    "completed_at": "2026-12-04 20:35:35 UTC"
  },
  "native70": {
    "run_id": "47338694090",
    "staged_branch": "main",
    "started_at": "2026-12-04 20:57:11 UTC",
    "scientific_evaluations": 0,
    "rounds": [
      {
        "before": "b42cf100b46db50c9aac263d110522d43c1b9f3d",
        "after_actual_pull": "8af532523430348d9eb33363cb1942277e3d9b5b",
        "public_utc": "2026-12-04 20:57:27 UTC",
        "public_readme_blobs": {
          "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
          "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
        },
        "private_after_actual_pull": "07317c087ee0fd0a80189f4049b183ef4199d3bd",
        "private_utc": "2026-12-04 20:57:26 UTC",
        "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
        "queue_current_session_ongoing": true
      }
    ],
    "pushed": true,
    "staged_commit": "b42cf100b46db50c9aac263d110522d43c1b9f3d",
    "content_identical_staging_base": "b42cf100b46db50c9aac263d110522d43c1b9f3d",
    "public_before_private": {
      "after_actual_pull": "b42cf100b46db50c9aac263d110522d43c1b9f3d",
      "public_utc": "2026-12-04 20:57:15 UTC",
      "returncode": 0,
      "public_readme_blobs": {
        "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
        "topics/visible-flex-new-mechanism/README.md": "54ea7190110fd3437ef032ea4d51363d401ac264"
      }
    },
    "private_pull_attempts": [
      {
        "private_after_actual_pull": "07317c087ee0fd0a80189f4049b183ef4199d3bd",
        "private_utc": "2026-12-04 20:57:26 UTC",
        "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714",
        "returncode": 0
      }
    ],
    "private_pull": {
      "private_after_actual_pull": "07317c087ee0fd0a80189f4049b183ef4199d3bd",
      "private_utc": "2026-12-04 20:57:26 UTC",
      "private_root_blob": "f91824ac60d4bc6180e9920d249caacfde83f714"
    },
    "pushed_commit": "2f453397dce069383f0b611b114752d895932e6f",
    "completed_at": "2026-12-04 20:57:29 UTC"
  }
}
```
