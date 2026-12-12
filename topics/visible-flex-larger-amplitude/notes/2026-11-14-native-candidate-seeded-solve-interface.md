# Actual23 完整候选进入原 native solve/J/audit：独立入口

日期：2026-11-14。对象仍是 request17 的全部 112 个非零物理高度系数、原 M112/N2048、RK12、576 个 shooting stage、原 finite tail 方程与全部原容差。

这是一次 **native-only 的新真实求解接线**。当前只有代码与已保存字节的接口核对；本 note 不报告新 solve、Jacobian、audit 已通过。初始化输入来自 [actual23 的真实完整 no-J 探针](2026-11-14-public-same-RK-candidate-v3-actual23.md)：原归一残差由 `13414069.968482966` 降到 `0.04177307820740199`，576 段原 flow guard 全过，仍高于原 `2e-9` 求解容差。

## 1. 新文件与唯一行为变化

[Original interface specification, lines 8–30](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-native-candidate-seeded-solve-interface.md?plain=1#L8-L30).

## 2. 字节、配置与历史绑定

[Original interface specification, lines 32–60](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-native-candidate-seeded-solve-interface.md?plain=1#L32-L60).

## 3. Actions CLI

`TOPIC` 是公开仓库本课题目录，`SOURCE_TOPIC` 是原 source-dependencies 已逐 SHA 恢复的 `visible-flexible-closed-surface` 源目录。大原件可按现有公开资产恢复方式先取到这些路径，不能换配置或拿其他 H 的 state。

```bash
python "$TOPIC/computations/geometry_20261114_native_candidate_seeded_solve.py" \
  --source-topic "$SOURCE_TOPIC" \
  --failed-directory "$TOPIC/notes/public-actions-43598917532-1-coupling112trust/full-DN112" \
  --cold-probe-summary "$TOPIC/notes/public-actions-43602823170-1-coldtailprobe/cold-tail-residual/summary.json" \
  --first-candidate-summary "$TOPIC/notes/public-actions-43603818345-1-zerorkprobe/same-RK-candidate-native-probe/summary.json" \
  --v2-candidate-summary "$TOPIC/notes/public-actions-43604874829-1-zerorkprobev2/same-RK-candidate-native-probe-v2/summary.json" \
  --candidate-directory "$TOPIC/notes/public-actions-43605912092-1-zerorkprobev3/same-RK-candidate-native-probe-v3" \
  --node-heap 6144 \
  --out "$OUT/native-actual23-seeded-full"
```

`--out` 必须为空。只能在 `Rogerhu12/math-research-public` 的 GitHub Actions 运行。原 Node heap 的 6144 MB 是资源参数，未改变任何数值配置。

## 4. 成功与失败保全

[Original interface specification, lines 80–86](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-native-candidate-seeded-solve-interface.md?plain=1#L80-L86).

## 5. 已做的本地范围

只对保存的 metadata/压缩原件做 SHA、行列数、精确浮点数相等与 signed-zero 恢复核验；真实恢复得到全部 577×224 状态和 9,546 个负零。Python AST、Node 源及生成的 outer-loader/唯一插入块/原 loop 合成文本均仅作语法检查。没有本地调用 native constructor、initializer、ODE、evaluate、solver、Jacobian 或 audit。新完整求解的事实以之后公开 Actions 回执为准。
