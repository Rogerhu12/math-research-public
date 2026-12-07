# D150 原材料控制的完整回放

原页 3199 B，全文 SHA-256 `d6a5f2c05b390959752f40185be862e97b2558af43d662da25a2e84c53be91b8`。[查看固定版本](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D150_complete_control_replay_4f20805d.md)

[第 1–4 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D150_complete_control_replay_4f20805d.md#L1-L4) · 182 B · SHA-256 `2dae71a184e444c58aaa983a50d21d40ea72c1b6bbd8d87e4fe6404934087c4d`

## 原因与范围

[第 5–10 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D150_complete_control_replay_4f20805d.md#L5-L10) · 771 B · SHA-256 `979d2aeec6f91e7a0dcd1f1673f65ef9f4c89d45efe885f151bb24f44e0708b5`

## 核对内容

[第 11–19 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D150_complete_control_replay_4f20805d.md#L11-L19) · 1187 B · SHA-256 `89a5c49f955c101fd0469ec6cb573738eb1d92659492418e4c1ccf6f72554395`

## 复现

[第 20–31 行](https://github.com/Rogerhu12/math-research-public/blob/92855493ed3fa8040504c20d900267cd6a7699ae/topics/visible-flex-held-10pct/mechanics-Mech-q151-dc37bdca-20261202/notes/D150_complete_control_replay_4f20805d.md#L20-L31) · 1059 B · SHA-256 `b6b2b655dafd2baaa8bf43f56a96372bbc10d40abcfd433b8a3117c85f329ed5`

```bash
python scripts/amplitude_D150_actual45_control_replayed_event_4f20805d.py \
  --cache /tmp/q151-cache --grid-dir /tmp/q151-grid --out /tmp/q151-D150-control \
  --plan parameters/amplitude_D150_actual45_control_replayed_event_4f20805d.json \
  --plan-sha de658a12be0f41bfe264c797c91b68d3f766c24eec7c087b92dda9e4aedead2b --verify-controls-only
```
