# 权一周期公式的原文范围与source-sync31回执

第51定本native f62f03170c159772f0178a94a4e28f49f72bab33，12790B；root全文读取。original/global独核全部局部表示、∞向量和两ordinary refinement。旧稿拟用TYZ A.3时，root检查其A.2设置发现finite-order前件，而本条Gaussian字符有非平凡∞型；因此发布前换为Cai–Shu–Tian刊本§2 pp2542–2543式(2-1)。root逐行读该设置、formula与测度，核它只有central character及各处Tunnell条件，无finite-order或∞discrete限制。TYZ A.1/A.2仍只用作局部判别。这里不把复数非零体积当study单位。

第50 e0aa2fe84f316ec31cb83c3533f37c53c450eb57已入main；评论07:31遇GitHub secondary content-creation limit，保存完整评论退避，不另换凭据。首次候选fb86fa885b9a14a779c30852933325d75ec49591因并发分叉未入main，已用compare验证；native第一次立即pull因502失败，恢复后完成下列literal rebase pull。

## 完整source-sync31核读回执

```json
{
  "run_id": 48011308838,
  "job_id": 147289644515,
  "decoded_log_bytes": 7381,
  "decoded_log_sha256": "428404e54974bec8c9ce493d598d744c02093468dc6d736f535a78828f2c2951",
  "receipts": [
    {
      "actual_pull": true,
      "actual_pull_read": "ccff2c5008d7d1a13712bf733b1d125d0f805e67",
      "executor": "GitHub Actions",
      "observed_utc": "2026-12-08 07:31:56 UTC",
      "repo": "math-research-public",
      "rule_blobs": {
        "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
        "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
      },
      "rules_unchanged": true,
      "status": ""
    },
    {
      "actual_pull": true,
      "actual_pull_read": "0c4657a2a5de9bb205a2cd0320b96aab86460b9c",
      "executor": "GitHub Actions",
      "observed_utc": "2026-12-08 07:33:36 UTC",
      "repo": "math-research",
      "rule_blobs": {
        "README.md": "f91824ac60d4bc6180e9920d249caacfde83f714"
      },
      "rules_unchanged": true,
      "status": ""
    }
  ],
  "root_read_full_log": true
}
```

## native恢复后的实际pull

```json
{
  "head": "b1e57a359684d873db2d8e5ca5ea2178d272bd03",
  "observed_utc": "2026-12-08 07:34:07 UTC",
  "pins": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "status": ""
}
```

两次public实际pull及private实际pull均逐比README同pin，工作树clean。没有把请求、API ref或失败命令记为actual pull。第50 H逐字归档。

07:44对第50评论退避重试仍为secondary limit，下一次不早于08:04。08:01按相同README blob核回规则18，global只负责整体缺口/路线/外部增量，不再分局部推导。新a7e31c9f会H及#84评论7509603845已接读；通用native余核结果不直接断言原两源的特殊分母。全部九prefix issues已刷新。

08:04:19第50评论成功补交，ID7510375709。08:13:19 native再完成literal rebase pull，回执如下；scope_changes为空，两public README pins同值。第57全研究类型稿引用的Burungale–Tian arXiv2506.03465v2 Th3.1已重新亲读，适用任意p，没有ordinary限制。

```json
{
  "head": "e713e0a4e4077563ea73e9b96ac72a7a4e4666b5",
  "pins": {
    "README.md": "b9484a599d60e395cafa7258690df32bca330fc2",
    "topics/rank2-sha-two-curves-infinitely-many-p/README.md": "4efd0d91f756df1546b584bfcb5a0b57dd2a821b"
  },
  "scope_changes_since_R50": "",
  "status": "",
  "observed_utc": "2026-12-08 08:13:19 UTC"
}
```
