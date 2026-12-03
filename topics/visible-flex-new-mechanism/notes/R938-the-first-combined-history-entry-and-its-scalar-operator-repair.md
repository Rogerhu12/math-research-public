# 组合后验首入口的真实运算符失败与原输入恢复

本次不产生任何新的连续Gram通过结论。[run47053936108](https://github.com/Rogerhu12/math-research-public/actions/runs/47053936108)，job144072494984，源码提交66cec6d3a9ea4f5cfeaecb54cc04081c26dbc2cb，已通过全部原始归档和源码哈希。实际density与固定轮廓Taylor预计算进入并返回，第一时间圈的节点处理在 arb_poly/arb 不受 python-flint0.8.0 支持处抛 TypeError；完整圈输出数为0。

```json
{
  "entry_wall_ns_including_import": 2458140597,
  "source_sha256": "44ad4a6397bb50b7369c4dda9b8c0b2d3ee206d5841f9c19567e8dbbbebcc362",
  "commit": "66cec6d3a9ea4f5cfeaecb54cc04081c26dbc2cb",
  "run": "47053936108",
  "contained_inner_ns": 2280460180,
  "status": "partial directed enclosure",
  "error": "TypeError(\"unsupported operand type(s) for /: 'flint.types.arb_poly.arb_poly' and 'flint.types.arb.arb'\")",
  "summary_bytes": 1567,
  "summary_sha256": "ec1d4ed10149f23c647c90ebcb6cf5b05abada63397274312d8a944113ba1dde"
}
```

官方artifact15692989828/1384B，ZIP SHA256 8b77fb1692d2853740e74c57c05626380013d5e77eb3cc419b15d41482f6d9d9。内2280460180ns在外2458140597ns内，不能相加。

修复只把 `P=.../dt` 改为 `P=...*(1/dt)`；新入口blob bc7497382e8a2f6ea6c8d42e514ab2f62fac45be，配置5eb4607b7eadfda5b15589544d0cd9cab643774e只更新源码pin。原唯一位置6fd6b36及度量、时间、系数、全部proof参数未变；没有PDE、矩拟合或十二次旧位置重算。已核官方0.8.0源码的arb_poly.__call__对多项式调用compose、evaluate(iter)与arb标量乘法。重启为首次完成全圈认证所必需，前次未完成的标量预计算费用如实保留。
