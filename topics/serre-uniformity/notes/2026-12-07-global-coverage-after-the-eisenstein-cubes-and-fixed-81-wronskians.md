# 固定 81 公共分歧消除后的全局覆盖和下一反向输入

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。用 $K$ 表示原模 $p$ 非裂正规化子商二次域，$M=\mathbf Q(\sqrt{-3})$，$k$ 为原二挠判别式域。这三个域各有独立定义。本文审计的证明均要求同一原 $E/\mathbf Q$、同一异常素数，且 $E$ 非 CM。

## 尚须证明的两个素数投影

对 $p>37$ 记 $\mathcal J_p$ 为 $X_{\rm ns}^+(p)$ 上全部非尖非 CM 有理点的 $j$ 像。若以下两个集合均有限，取并集最大元（添 $37$）即给所求非显式绝对界：
$$
 \{p:\mathcal J_p\cap\mathbf Z\ne\varnothing\},\qquad
 \{p:\mathcal J_p\setminus\mathbf Z\ne\varnothing\}.
$$
其中任一个的无界性也须由实际非 CM 有理点在无界素数上实现才能给反例。两者目前仍开放。以下三项按整性、原商和立方类辨别量词。

* **整 $J$ 且为有理立方。** $K=M$ 的整支已由 R2003 及 R2027 清空。$k=M$ 的有理立方（任意 $K$）先由 R2005 排空。$K\ne M$ 且 $k\ne M$ 仍须排除跨 $p$ 的原曲线。$h_K>1$ 时 R2009 对每一个该 $K$ 有绝对有效的 $p\ll|\operatorname{disc}K|^{2786}$；随 $p$ 变化的 $K$ 可以越过任意固定判别式窗。$h_K=1$ 且 $p\equiv1\bmod4$ 的**全部整立方**已有跨 $p$ 有界结论。异商 $K\ne K_3$ 取 R2004 的 $p^2<44d$；同商 $K=K_3=\mathbf Q\sqrt{-d}$ 时，R1927 给 $[|J-1728|]=[d]$，而 $[3(t^2+12t+144)]=[d]$，$J=t^3$。故 $t=12\pm3u^2$，$d v^2=27(u^4\pm12u^2+48)$，$u,v\in\mathbf Z$。每个固定 $d$ 对应的四次多项式平方自由，Siegel 给有限 $t$，每个非 CM $t$ 再用开像定理。此即 R2023 的 $C=1$ 覆盖拼合，有限性毋须列五域。$p\equiv3\bmod4$、$K\ne M$ 的其余类数一整立方没有由此给出共同界。
* **整 $J$ 且非有理立方。** R15 的 $p\equiv1\bmod3$ 分解迫整 $J$ 本身为立方，所以这里只需 $p\equiv2\bmod3$。$J=a u^3$ 中无立方因子代表 $a>0$ 可以变化且可含 $p$。在 $K=M,p\equiv11\bmod12$ 的最新[变化立方扭证明](2026-12-07-varying-cubic-twists-in-the-same-original-supersingular-discs.md)中，如果 $(a,6p)=1$、$a\equiv\pm1\bmod9$、$\prod_{q\mid a}(-3/q)=+1$ 且 $\operatorname{rad}(a)\le p^{1-\varepsilon}$，则对充分大的 $p$ 这一整族被三槽排空。这里固定任意 $\varepsilon>0$，界可依 $\varepsilon$。整立方的 $p\equiv5\bmod12$ 排除不自动覆盖非立方，更不覆盖其它原 $K$。
* **非整 $J$。** 原 $p$ 与 $2,3$ 均非分母素，任意 $q\mid\operatorname{den}J$ 有 $p\mid v_q(J)$ 且 $q\equiv\pm1\bmod p$。同一变化立方扭证明允许非整平方分母，包括 $a=1$ 的全部这些 $p\equiv11\bmod12$ 原有理立方。R2003 对 $K=M$ 的所有有理立方另排 $p\equiv5\bmod12$，故 $K=M$ 的有理立方非整新前沿确为**不平方分母**。其余 $K$、其余立方类和任意分母仍有同一原点未覆盖的量词。$p\equiv1\bmod3$ 时 $J=A^3/B^p$ 不等于 $J$ 本身为有理立方；判断非整点时须保分母。

固定 81 的[本原无例外证明](2026-12-07-no-common-level-nine-neighbor-wronskian-at-the-original-prime.md)对 $p\equiv1\bmod12$、原 $9,p$ 同非裂商、$H_2=S_3,k\ne K$ 一律给 $(p+1)/2$ 的每个本原特征实际 MW 与正强制中央零。其定理的形式量词允许整及非整，但 [R1953](../results/R1953-original-two-nine-disjointness-and-small-prime-classes.md) 已用 Baran 的九阶整点表及 R1940 的奇根同余排光全部原整 $J$ 的这一小层。R2018 也已在 $p\not\equiv\pm1\bmod9$ 的非整支给出全部奇旋转。因此消除八个剩余值带来的新必然条件精确落在原非整 $J$、$p\equiv1\bmod36$ 的同商分支；其中是否有真实非 CM 例仍属开放。本身没有排除该小层中的原曲线；逆向仍要该同一包的非零中央值或同一低域实际 Selmer 上界。它也不推出精确阶为 $(p+1)/2$ 每个真因子的点。R2020 的全部原点六层二择只在一个指定角色缺失时给 $h(J)\le p(p-1)\log p+O(p\log p)$；即使得到该高度，上下界之间仍无矛盾。R1944–45 全原匹配图已有 $\gg\log p$ 真边，仍缺该同图的覆盖数 $o(\log p)$ 或独立的同点相交上界。低权 Robert 和七进类群分支仍受 R1912 的真实浅三次假设，不能从每个原例直接转入。

## 为何不平方分母是同一三槽最接近的扩展

在 $K=M$ 且有理立方 $J$ 的余支，令 $n$ 为既约正分母的平方自由部分。若 $n>1$，每个 $q\mid n$ 实际满足
$$
 q\equiv\epsilon_K(q)\pmod p,\qquad \epsilon_K(q)=(-3/q);
 \qquad q\equiv\epsilon_K(q)\pmod {3p}.
$$
理由是原射影 Tate 惯性幺幂在 $p'$ 群中平凡，Frobenius 特征比为 $q$。在 $q=1\bmod p$ 时射影为标量，而 $q=-1\bmod p$ 时为有两个不同有理本征线的对合，必须在非裂 Cartan 外。故固定 $n>1$ 自动约束 $p$，变化 $n$ 不受此界。特别 $n>1$ 时 $n\ge 3p-1$，原绝对值环类均值使用的 $n<p^{1-\varepsilon}$ 在这里没有覆盖。

若 $n=q$ 单素且 $q\equiv1\bmod4$，在同一原六层曲线上，$\delta\lambda^3$ 的额外角恰为 $\chi_q\circ N_{M/\mathbf Q}$：在 $q$ 处它抵消 $v_q(J-1728)$ 奇所致的二次惯性，$2$ 处未歧，其余原局部论证保留。原平方水平 $N_d p^2$ 在新实二扭下保持正根号；三个 $r=1,3,9$ 的原 CM 轨均应读 $\psi_d(\chi_q\circ N)\chi^{\pm r}$。标量方向 $N(n')=(n')^2$，其主项只剔除 $q$ 的 Euler 因子。非标量方向在每个模 $p$ 射线格上带 $\chi_q$ 作用于完整非退化二元二次型。[非平方分母证明](2026-12-07-an-original-nonsquare-denominator-prime-beyond-the-ring-class-length-barrier.md)已把新角的长壳抵消与同一原盘的三槽合并：在 $q\le p^{1+1/10000}$ 内全部原点的素数投影有界。更大的 $q$、多素数 $n$ 和负号仍留在原非整量词中。Heath–Brown 的二元型 Burgess 估计适用素于判别式的奇平方自由模数，具体条件见 [Theorem 3 和 Lemma 2](https://arxiv.org/abs/1411.4816)。

对 $K\ne M$ 的一组实际原分支还可严格判断根号。取整有理立方 $J$、$h_K=1$、$D_K$ 奇且 $(D_K,6)=1$。令 $\delta=\chi_{J-1728}|_K$，$\lambda$ 为本原射影旋转。对每个奇 $\ell\ne p$，势好真惯性在 $K$ 上进非裂 Cartan；其中投射三阶由 $\lambda^3$ 杀，投射二阶来自真四阶自同构，原 $E[2]$ 上为换位，故 $\delta\lambda^3$ 未歧。真四阶元模二不能恒等，因为 $I+2A$ 的平方模四必为 $I$。在 $2$ 处，势好稳定纤维的射影惯性在普通型或 $A_4$ 内，与循环 Cartan 的交只可能有 $1,2,3$ 阶；所以 $\delta\lambda^3$ 在二惯性上的阶至多二。$K_p/\mathbf Q_p$ 未歧二次，原 $\lambda$ 与 $\delta$ 在有理单位上平凡，且 $\mathcal O_K^\times=\{\pm1\}$。类数一给出与之有相同 $p$ 单位的唯一仅在 $p$ 分歧环类角 $\chi$。余角的平方处处未歧，故平凡；二次余角来自有理二扭，因为它在共轭下不变且复共轭给域塔的二阶分裂。可选其有理平方类 $d\in\{1,-1,2,-2\}$：其它可能分歧素仅为 $K$ 唯一奇分歧素，其有符号基本判别式的角色限制到 $K$ 平凡。于是对 $r=1,3,9$ 得实际母包 $L(E_0^{(d)}/K,\chi^{\pm r},s)$。四个母式的有理水平分别为 $36,144,576,576$，可由二处三阶 tame 惯性扭以二次角色的导子、三处指数二得到。其基变换到 $K$ 的总根数为 $\chi_K(-N_d)=-1$；再取这类 $p$ 环类角不改根号。确实其它有限处的未歧修正乘在有理主理想上，$p$ 处 $\pi_{K,p}$ 球形行列式一，反圆分局部角的标准 Gauss 根数为迹零单位上的符号（分迹层求和），在两个参数中出现两次；平凡角亦不改。故三个原裸 CM 包在该分支全为负根号，没有整立方 $K=M$ 时的同一秩零消费者。这里 $D_K$ 偶及其它非平凡 Artin 因子各有自己的局部条件。

改原 $K$ 的成本更大。固定六层 Jacobian 的 CM 域仍是 $M$，若 $K\ne M$，原二面体旋转不在这个 CM 域上分裂为两个同一环类字符。于是已算好的三个局部 Picard–Fuchs 槽，尚无来自原 $K$ 的同一组全球谱零投影。把 $K$ 替入求和符号会改变实际椭圆曲线的 Hecke 角色，不能给覆盖。

## 新近一手文献的量词

Bisatt–Furio–Lombardo 从给定模 $p$ 非裂正规化子像出发分类当地及整体 $p$ 进像，并把一般情形收缩到某一深度 $n\ge1$，原命题允许 $n=1$。Jaswal 两份 2026 年 11 月稿分别处理 $X_{\rm ns}^+(25)$ 与 $X_{\rm ns}^+(121)$ 的固定有理点。Derickx–Hashimoto–Najman–Shnidman 有限参数化的总结果假设有效 Serre 一致性。Mayle–Rouse 的固定水平秩零椭圆商法也未提供对本题所有原 $p$、所有原 $K$ 的同一充分条件。这些论文可校准模型、局部类型和固定层方法。没有从这些结论得到上述两个素数投影的有限性。

[Bisatt–Furio–Lombardo](https://arxiv.org/abs/2603.04021) · [Jaswal，25](https://manvirjaswal.github.io/papers/xns-25/) · [Jaswal，121](https://arxiv.org/abs/2611.25183) · [Derickx–Hashimoto–Najman–Shnidman](https://arxiv.org/abs/2602.20964) · [Mayle–Rouse](https://doi.org/10.1007/s40993-026-00817-z)
