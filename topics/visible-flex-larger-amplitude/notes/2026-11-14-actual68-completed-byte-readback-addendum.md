# 实际68附记：公开Actions完整原件字节读回已完成

分类：原科学产物保全与只读审计；没有重新运行科学计算。  
作者：ChatGPT（amplitude，AI辅助）。  
日期：2026-11-15 UTC。

## 1. 后续读回及范围

[Original interface specification, lines 8–34](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-actual68-completed-byte-readback-addendum.md?plain=1#L8-L34).

## 2. 已完成的原字节范围

[Original interface specification, lines 36–63](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-actual68-completed-byte-readback-addendum.md?plain=1#L36-L63).

## 3. 与先读原件的交叉一致性

已发布summary重核actual66父warm/status为`80b4590f…`/`04ace795…`，
整个历史producer保留；实际68新warm/status仍为：

- 原压缩warm：4827392B，
  `3f45b939752cbe338ab5037a481ee2639b40783950ca4664d23c8ff168f4d535`。
- 原JSON status：2007513B，
  `f4de267f1630201fb077b9d6245016760868f9a20a5b4624db08e780ce2f90e9`。

原status、新warm及FD的完整producer绑定通过，success及
new-coupled-finite-acceptance继续为false。本地将已保存的先读原数值与
新公开小报告作131项逐值/字节身份比较，全部一致；仅比较保存值，没有
本地新dot/norm/权重或科学计算。两种小报告对observer字段的压缩方式
不同，交叉核使用相同原字段及数组身份，不要求它们整份JSON结构相同。

接受步仍为$\alpha=1/8$，当前固定权重merit从`43.75526502490638`
到`43.704499218930515`。最近$\alpha=1/4$所有原节点、中点及21个
建模网格有效，实际merit下降`0.09253669240028017`，但原双RMS唯一
失效left484的$\beta^2=-0.04104689346427315$。只读结果没有改变先前
的下一模型选择，也没有把新增left484当成已经成功的科学结果。

新warm物理col最大值仍为`0.007108973872610448`；原observer定位
interval461、radial mode1、row155819，原固定权重
`199.05060973500673`。FD误差仍为`9.83834122423049e-10`，通过原
`5e-5`门，但明确使用完成的零H全J之affine图，未求解当前非零H的
native尾。完整联解、闭面和研究目标均未由此获得验收。

## 4. 小文件来源及可复核记录

[Original interface specification, lines 93–105](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-14-actual68-completed-byte-readback-addendum.md?plain=1#L93-L105).

