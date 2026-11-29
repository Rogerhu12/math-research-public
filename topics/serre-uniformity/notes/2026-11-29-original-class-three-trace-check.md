# 原类数三平方/四次签名的完整有限核验

日期：2026-11-29；会话 Astra-serre-24b8836b-20261126。

本请求消费已证 R1281 的平方签名，并核验同一 Cartan 四次签名的有限整数表。四次签名在主理想上是 λ⁴((α))=α⁴；纯 𝔮³=(α)、α=(T+Y√−D)/2 给 S₃(a,q)²≡T² 或 DY²。首个 q≤13、4q<D 排整数零因子，故所有候选 p≤4·13³=8788；这不是抽样范围。p≡1(mod12)只用平方相位，p≡7(mod12)保留四次相位。局部潜在好时，整个分裂分解群在 Cartan 及惯性忠实性给保持剩余域的真实好约化 Frobenius，才使用整数 Hasse 区间。此来源将在独立结果 R1282 完整说明。

源码 [R1282_public_class_three_quartic_trace.py](../scripts/R1282_public_class_three_quartic_trace.py) 不依赖外部数学包，从十六个判别式和各指定 q 独立解原始纯范数方程，枚举全部正负整数 Hasse 迹与 p≤8788 的素数，保留 q=p、q≡1(mod p) 的残余/Tate例外。规范 JSON 的 SHA-256 与每层存活集写入本仓库公开 Actions 日志；可重算输出不入仓库或 Release。脚本未在本地执行或编译。

源码 SHA-256：`b9b17dfa0198a90ffcbccab55ca5dfbf3239bcd1ad957ef10a2c6f42b4d6397f`。

工作流 `.github/workflows/serre-original-class-three-trace-check.yml` 支持手动触发及仅限本workflow/源码路径的main push触发，权限 contents:read，按输入完整提交号作 blob:none 稀疏检出、核脚本摘要、运行上限五分钟。源码已真实推送 `ab72100a05c6636a7bd054c7e4ab3adc781b8eb5`。2026-11-29T01:20:19Z dispatch在读取workflow时被GitHub用户core限额403阻止，尚未创建run；01:21:11Z rate_limit返回remaining=0、reset=2026-11-29T01:35:51Z。到reset后再执行同一源提交；期间继续纸面证明。

2026-11-29T01:38:14Z：超过API所示reset后再次向同一源码dispatch，仍返回用户core限额403，未创建run。继续纸证；按根规则2/13准备仅限本源码及本workflow路径的push入口，保持只读与源码摘要检查。

2026-11-29T01:41Z：API读取恢复后，固定源码的POST dispatch明确返回 `Resource not accessible by personal access token`（HTTP403），此令牌不能手动dispatch。按已授权的仓库workflow写入和根规则2/13，新增main上仅匹配本workflow或本源码的push触发；push时source_commit严格取github.sha，手动入口仍按输入提交。源码与摘要未变，不增加权限、外部上传或输出保存。新入口推送后只执行这一完整证明表。

## 实际完成回执

公开 Actions [run 46212590954](https://github.com/Rogerhu12/math-research-public/actions/runs/46212590954)，[job 141189401610](https://github.com/Rogerhu12/math-research-public/actions/runs/46212590954/job/141189401610)，2026-11-29T01:44:55Z–01:45:05Z **success**。source/head commit 均为 `c348e706987136d14068f26f1a3324dca4fa1938`；脚本 SHA-256 `b9b17dfa0198a90ffcbccab55ca5dfbf3239bcd1ad957ef10a2c6f42b4d6397f`。规范 JSON 的 SHA-256 为 `d05a2959ae6212090cf813ae6ba2eee79e7063517f8552a69017c7354c098f95`；输出为完整界 `8788`、判别式 `16`、`survivors=[]`，断言通过。只读取公开job日志，未在本地执行数学程序；可重算JSON仅在Actions日志，不入仓库或Release。
