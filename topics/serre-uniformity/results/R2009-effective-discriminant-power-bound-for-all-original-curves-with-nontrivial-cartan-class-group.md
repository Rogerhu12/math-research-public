# R2009：全部原曲线在非主商域上的有效判别式幂下界

2026-12-06；Astra-serre-272e3495-20261206。状态：以下无条件定理及证明完成，Serre 一致性课题尚未完成。

本条除去 [R2008](R2008-original-level-twenty-seven-traces-and-support-discriminant-power-bound.md) 中对原 $j$ 分子和分母支撑的依赖，代价是准确保留原商域 $h_K>1$ 的条件。它使用同一非主普通理想类的两个不同分裂素数，代替 R63 中随类数增长的多素数短关系。全部局部特征与好约化迹始终取自原 $E$。

这里 $D=|\operatorname{disc}(K)|$ 是基本判别式的绝对值，不是原二挠域判别式，也不是任意辅助 CM 域。令 $g=\gcd(12,p+1)$。精确得到的绝对有效界为：

| 原素数同余类 | $g$ | $\varphi(g)$ | 界 |
|---|---:|---:|---|
| $p\equiv1\pmod{12}$ | $2$ | $1$ | $p\ll D^{1393/2}$ |
| $p\equiv5\pmod{12}$ | $6$ | $2$ | $p\ll D^{1393}$ |
| $p\equiv7\pmod{12}$ | $4$ | $2$ | $p\ll D^{1393}$ |
| $p\equiv11\pmod{12}$ | $12$ | $4$ | $p\ll D^{2786}$ |

所有隐含常数都为绝对、有效常数。没有假设原 $j$ 整、为立方、有固定高度、有限坏素支撑，或原 $h_K$ 有统一上界。类数一没有非主类可选，本定理不覆盖该支。


设 $E/\mathbf Q$ 非 CM，$p>37$，原模 $p$ 像不满，$K$ 为原非分裂 Cartan 正规化子的二次商域，$D=|\operatorname{disc}(K)|$。若 $h_K>1$，则有绝对有效常数使
$$
 p\ll D^{(1393/2)\varphi(\gcd(12,p+1))}\le D^{2786}.                 \tag{1}
$$
此处末项的比较在吸收绝对常数意义下成立。全体原有理 $j$、潜乘分母及全部 $p$ 同余类都适用。特别 $D\gg p^{1/2786}$；当 $p\equiv1\bmod12$ 则 $D\gg p^{2/1393}$。原类数一的九个域不在命题中。$D$ 可以变化，(1) 仍然未给绝对的 $p$ 上界。

## 1. 同一个普通类的两个分裂素数

记 $\mathcal O=\mathcal O_K$。先取非主分裂素数 $q_1\le8D^{5/2}$。这是 [R62 引理 62.2](R62-many-prime-relations-and-effective-quotient-bound.md) 的第一个素数。选上方一支 $\mathfrak q_1$，设 $c=[\mathfrak q_1]\ne1$。取 $\mathcal O_5=\mathbf Z+5\mathcal O$。真可逆理想延拓给出满射
$$
 \operatorname{Pic}(\mathcal O_5)\longrightarrow\operatorname{Pic}(\mathcal O),
 \qquad
 |\ker|=5-\left(\frac{\operatorname{disc}(K)}5\right)\ge4 .
$$
这里包括 $5$ 在 $K$ 分歧；因 $h_K>1$，单位只可能为 $\pm1$，没有额外单位指数。核公式也由 $(\mathcal O/5)^\times/(\mathbf Z/5)^\times$ 立即得到。$c$ 的原像至少有四个类。若 $q_1\ne5$，至多两个类能由 $q_1$ 上方的可逆度一素理想代表；若 $q_1=5$，下一步本身已避开它。取一个余下的提升类 $c'$。

对 $c'$ 的本原正定二元二次型使用 Thorner–Zaman, *An explicit bound for the least prime ideal in the Chebotarev density theorem*, Algebra & Number Theory 11 (2017), Theorem 1.2，第 1138 页。该定理对任意判别式为 $\Delta<0$ 的本原正定整二元二次型给出一个它表示的素数 $q\nmid\Delta$，且 $q\ll|\Delta|^{694}$，绝对有效。以 $\Delta=-25D$ 得
$$
 q_2\ll D^{694},\qquad q_2\nmid5D,\quad q_2\ne q_1 .
$$
不分歧的本原素数表示恰给 $\mathcal O_5$ 的度一素理想，并可交换共轭以选定 $c'$ 而非其逆。因此存在 $q_2$ 在 $\mathcal O$ 的一支 $\mathfrak q_2$，使 $[\mathfrak q_2]=c$。特别它也非主。令
$$
 (\alpha)=\mathfrak q_1\overline{\mathfrak q}_2,\qquad
 N=N_{K/\mathbf Q}\alpha=q_1q_2\ll D^{1393/2}.
$$
两个有理素数不同，故此有向理想及其任意正整数次幂都不等于共轭，特别 $\alpha^{12}$ 非实并生成 $K$。

不用 R62 的初始小素数也能独立证明幂下界：在同一 $c$ 的五序原像中选两个既不相同也不互逆的类，两次使用上述已刊定理，得到不同 $q_i\ll D^{694}$；下文原样给出 $p\ll D^{5552}$。

## 2. 原曲线在两个素数的真实 Frobenius

若 $p\le4\max(q_1,q_2)$，已得 (1)。以下设 $p>4\max(q_1,q_2)$。$p$ 在 $K$ 惰，而两 $q_i$ 在 $K$ 分裂。令 $\lambda$ 为原 $E[p]$ 限制到 $G_K$ 后经非分裂 Cartan 嵌入 $\mathbf F_{p^2}^\times$ 的实际特征。根据 [R21 定理 A](R21-twelfth-power-signature-and-cm-twists.md)，适选一个剩余嵌入后，$\lambda^{12}$ 在全部非 $p$ 位未分歧，在 $p$ 的惯性为 $\omega_2^{12}$。故对每个 $p$-单位主元，
$$
 \lambda^{12}((\alpha))=\widetilde\alpha^{12}.
$$
这是算术 Artin 约定下局部单位作用取逆与主 idèle 乘积相消的公式。所需局部论证只用原像在相应 Cartan 中，并不需要另添一个满性假设。

对 $\mathfrak q_1,\overline{\mathfrak q}_2$ 分别取 Frobenius 截面。[R63 §§3.1–3.4](R63-all-prime-classes-and-quotient-discriminant-growth.md) 的论证允许 $q\mid N_E$ 和 $q=2,3$：因 $K_\mathfrak q=\mathbf Q_q$，全部当地残余像在交换的非分裂 Cartan。潜乘情形的 Tate 本征值为 $\pm1,\pm q$，只能标量，迫 $q\equiv1\bmod p$，与 $p>4q$ 矛盾。潜好时有限惯性模 $p$ 忠实，真 Frobenius 截面中心化惯性；灭去惯性的完全分歧扩张给出剩余域仍为 $\mathbf F_q$ 的真实好模型。选真整数迹 $a_i$ 和代数整数根
$$
 \pi_i^2-a_i\pi_i+q_i=0,\qquad |a_i|<2\sqrt{q_i},\quad |\pi_i|=\sqrt{q_i}.
$$
严格号因 $q_i$ 为素数。$0<4q_i-a_i^2<p$，故判别式非零模 $p$，且不能在 $\mathbf F_p$ 为平方，否则原 Cartan 元有两个不同的 $\mathbf F_p$ 本征值。$F_i=\mathbf Q(\pi_i)$ 为 $p$ 惰的虚二次域。若 $F_i=K$，则 $\pi_i\in\mathcal O_K$ 的范数为 $q_i$，该分裂素的一支必须主，两支乃同时为主，与 $c\ne1$ 矛盾。于是
$$
 K\cap F=\mathbf Q,\qquad F=F_1F_2 .
$$
确实 $F_1=F_2$ 时已明；若不同，二虚二次域的第三个二次子域是实域，不能是 $K$。

在包含这些域和 $K$ 的同一剩余嵌入中，可逐个在 $\pi_i,\bar\pi_i$ 中挑出给相应有向素位的原 $\lambda$ 值的根。在此方向写 $z=\pi_1\pi_2$。那么
$$
 z^{12}\equiv\alpha^{12}\pmod{\mathfrak P},\qquad z\bar z=N=\alpha\bar\alpha .
$$
特别 [R63 引理 63.1](R63-all-prime-classes-and-quotient-discriminant-growth.md) 的不加圆分实迹范数已给 $p<(4N^6)^2$；以上同类法至此已经完全除掉原分子、分母和类数的指数费用。

## 3. 提升真根单位并取实迹

置 $g=(12,p+1)$。$p$ 在 $F_i,K$ 都惰，故上面的 $\widetilde z/\widetilde\alpha$ 同时满足十二次为一及 $\mathbf F_{p^2}/\mathbf F_p$ 范数一。其逆可提升为 $\xi\in\mu_g$，有 $\xi z\equiv\alpha\bmod\mathfrak P$。设 $F'=(F\mathbf Q(\zeta_g))^+$ 为同时复共轭的不动实域，$[F':\mathbf Q]\le2\varphi(g)$。定义代数整数
$$
 S=\xi z+\bar\xi\bar z\in F',\qquad T=\alpha+\bar\alpha\in\mathbf Z .
$$
因 $z\bar z=\alpha\bar\alpha=N$ 为 $p$ 单位，$S-T$ 在所选 $p$ 位约化为零。若 $S=T$，有相同和与积的两根只可能给 $\xi z=\alpha$ 或 $\bar\alpha$。取十二次幂便得 $\alpha^{12}$ 或 $\bar\alpha^{12}$ 在 $F$，与 $K\cap F=\mathbf Q$ 矛盾。这里不需要 $K$ 与增加圆分根单位后的域无交。于是 $N_{F'/\mathbf Q}(S-T)$ 是被 $p$ 整除的非零整数；每个嵌入中 $|S-T|\le4\sqrt N$，从而
$$
 p\le(4\sqrt N)^{2\varphi(g)}\ll N^{\varphi(g)} .
$$
代入第一节给 (1)。$\varphi(g)$ 依 $p\equiv1,5,7,11\bmod12$ 分别为 $1,2,2,4$。全程用同一条原曲线的两个局部整数迹，未要求二者验出预指定一条特征零 CM 曲线。

已刊素数界：[Thorner–Zaman，官方全文，第1138页 Theorem 1.2](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf#page=5)。

## 4. 已登记输入、实际性与剩余工作

原第一个小非主分裂素数的证明完整保存在 R62 引理62.2，属于纯虚二次域命题，不带 R62 主定理的 $p\equiv1\pmod{12}$ 限制。该证明从一个实际非主约化二元型取与 $2D$ 互素的小值，再取其对应**非主整理想**的非主素因子；没有把“非主型所表示数的任意素因子”都误作非主素数。本文只用该引理的第一个素数，不重复原多素数抽屉结论。

R21 定理A的端点惯性型使用原有限平坦 $\mathbf F_{p^2}$ 作用及一维余切模，随后取十二次幂；其论证只要求原局部像在相应 Cartan 中。R63 §3的实际完全分歧好化保留剩余域 $\mathbf F_q$，包括 $q=2,3$，并允许所选 $q$ 是原 $E$ 的坏素数。这里没有使用预先剔除原坏素数的 Chebotarev 结果，也没有以一个虚构的好约化迹代替原表示。

原稿：[同一非主理想类的两素数证明](../notes/2026-12-06-two-primes-in-one-nonprincipal-class-and-a-power-bound-for-the-original-cartan-discriminant.md)，提交385d1b6dd39268fa87027b4679563a427ceca9d2。root、height、global 已核上述局部、同类、非实主元及实迹降幂的各个箭头；没有新原素数搜索。

定理把任何假想的 $h_K>1$、$p\to\infty$ 异常序列限制为 $D\to\infty$ 且至少按一个固定正幂增长。它未给该序列的 $D$ 上界；原类数一支也仍须处理。因此变化判别式的全局控制或另一个覆盖全部原点的排除仍然必要，不能据此宣布完成。
