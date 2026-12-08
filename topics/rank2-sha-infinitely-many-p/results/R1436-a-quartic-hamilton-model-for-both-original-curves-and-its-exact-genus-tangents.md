# R1436 — 四次角色稿的局部转移更正

**状态：原 Hamilton 版本及其二维三进整型结论已撤回；本页给出错误的直接反证。主目标未完成。**

2026-12-08 19:32 UTC，根审读发现局部自扭与原稿所称的一维环面线不相容，三位子代理分别重新核验并撤回此前通过意见。错误存在于源稿提交 [857521eb77838a7b11935ed143ca54e4ee5853e3](https://github.com/Rogerhu12/math-research-public/blob/857521eb77838a7b11935ed143ca54e4ee5853e3/topics/rank2-sha-infinitely-many-p/notes/2026-12-08-a-quartic-dyadic-mediator-and-two-distinct-ordinary-genus-fields-for-the-two-original-rank-two-curves.md) 的四元数选择与随后旧型计算。历史提交保留，不作 amend 或历史改写。

## 不依赖 epsilon 约定的局部反证

令 $F=\mathbf Q_3$，$L=F(\sqrt{-3})$，$\eta=\epsilon_{L/F}$。本稿的新局部系统为 $\pi=\operatorname{AI}_{L/F}\xi$，其中心角色为一，且有自扭
$$
 \pi\simeq\pi\otimes(\eta\circ\det).
$$
因此存在可逆算子 $S$ 满足
$$
 S\pi(g)=\eta(\det g)\pi(g)S.
$$
在标准嵌入 $L^\times\subset\mathrm{GL}_2(F)$ 上，$\det t=N_{L/F}t$，故 $S$ 与整个 $L^\times$ 作用交换。取正常化元 $b=\operatorname{diag}(1,-1)$，它在 $L$ 上诱导共轭。由于 $-1$ 不是 $L/F$ 的范数，
$$
 \eta(\det b)=\eta(-1)=-1,\qquad S\pi(b)=-\pi(b)S.
$$

原稿在此使用的两条角色 $\nu=\Omega_3,\Lambda_3$ 均在单位上平凡，$\nu(\sqrt{-3})=\pm1$，且在 $F^\times$ 上平凡。所以 $\nu^{-1}=\nu$。若 split 表示中存在这条环面线，Tunnell–Saito 重数一定理给其维数为一。$S$ 保该线，而 $b$ 把 $\nu$ 送到 $\nu^{-1}=\nu$，也保该线。两个可逆算子在一维线上都是非零标量，不能反交换。这是矛盾。因此两条线在 split $\pi$ 中都不存在，必须位于其三进除代数的 Jacquet–Langlands 转移中。

## 原稿的符号错误与影响范围

[Prasad, On an extension of a theorem of Tunnell, Theorem 1.1及随后Remark](https://www.numdam.org/article/CM_1994__94_1_19_0.pdf) 使用 $\psi_L=\psi_F\circ\operatorname{Tr}_{L/F}$ 时，split 判据为
$$
 \epsilon(1/2,\sigma_\pi|_{W_L}\otimes\nu^{-1},\psi_L)\,
 \omega_\pi(-1)=+1.
$$
本例 $\omega_\pi=1$。两个 $L$ 上的角色为 $\xi\nu^{-1}$ 及其逆，epsilon 乘积等于 $(\xi\nu^{-1})(-1)=\eta(-1)=-1$，故应选 division。原稿把从 $L$ 诱导回 $F$ 的 Langlands lambda 因子又加入已在 $L$ 上写出的判据，重复计入 $\eta(-1)$。

所以以下部分不能使用：

- 新四次输入位于 $B_{2,\infty}$ 的断言；
- split $\mathrm{GL}_2(\mathbf Q_3)$ 的两个 unit-trivial 环面线及其所谓全二维 $W_1$；
- 以这项错误旧型为前提的 signed 比较实现及后续六期邻点构造。

正确局部位置为三进除代数；全局候选是 $B_{3,\infty}$，须重新给出真实 $2,3,5$ 全部旧向量及 signed 比较后才能恢复模型结论。导子16的四次角色、四个 primitive CM 因子的分解、两个不同 imaginary genus 字段与 holomorphic 二点行列式的论证并不依赖上述 split 旧型；仍应在修正全文中逐项核对，不能据此沿用撤回的几何步骤。

原有 R1432–R1435 未使用这个新四次模型。特别 R1432 在三进处的原角色具有非自反的三次单位部分，正常化元交换的是不同角色线，不受上面自反角色的一维反交换矛盾影响。研究继续；任何后续修复均以新提交给出完整正文。
