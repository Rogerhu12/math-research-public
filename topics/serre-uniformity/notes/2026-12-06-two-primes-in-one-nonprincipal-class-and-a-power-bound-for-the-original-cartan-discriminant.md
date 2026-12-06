# 同一非主理想类的两枚小素数给出全部原商域的幂下界

设 $E/\mathbf Q$ 非 CM，$p>37$，原模 $p$ 像不满，$K$ 为原非分裂 Cartan 正规化子的二次商域，$D=|\operatorname{disc}(K)|$。若 $h_K>1$，则有绝对有效常数使
$$
 p\ll D^{(1393/2)\varphi(\gcd(12,p+1))}\le D^{2786}.                 \tag{1}
$$
此处末项的比较在吸收绝对常数意义下成立。全体原有理 $j$、潜乘分母及全部 $p$ 同余类都适用。特别 $D\gg p^{1/2786}$；当 $p\equiv1\bmod12$ 则 $D\gg p^{2/1393}$。原类数一的九个域不在命题中。$D$ 可以变化，(1) 仍然未给绝对的 $p$ 上界。

## 1. 同一个普通类的两个分裂素数

记 $\mathcal O=\mathcal O_K$。先取非主分裂素数 $q_1\le8D^{5/2}$。这是 [R62 引理 62.2](../results/R62-many-prime-relations-and-effective-quotient-bound.md) 的第一个素数。选上方一支 $\mathfrak q_1$，设 $c=[\mathfrak q_1]\ne1$。取 $\mathcal O_5=\mathbf Z+5\mathcal O$。真可逆理想延拓给出满射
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

若 $p\le4\max(q_1,q_2)$，已得 (1)。以下设 $p>4\max(q_1,q_2)$。$p$ 在 $K$ 惰，而两 $q_i$ 在 $K$ 分裂。令 $\lambda$ 为原 $E[p]$ 限制到 $G_K$ 后经非分裂 Cartan 嵌入 $\mathbf F_{p^2}^\times$ 的实际特征。根据 [R21 定理 A](../results/R21-twelfth-power-signature-and-cm-twists.md)，适选一个剩余嵌入后，$\lambda^{12}$ 在全部非 $p$ 位未分歧，在 $p$ 的惯性为 $\omega_2^{12}$。故对每个 $p$-单位主元，
$$
 \lambda^{12}((\alpha))=\widetilde\alpha^{12}.
$$
这是算术 Artin 约定下局部单位作用取逆与主 idèle 乘积相消的公式。所需局部论证只用原像在相应 Cartan 中，并不需要另添一个满性假设。

对 $\mathfrak q_1,\overline{\mathfrak q}_2$ 分别取 Frobenius 截面。[R63 §§3.1–3.4](../results/R63-all-prime-classes-and-quotient-discriminant-growth.md) 的论证允许 $q\mid N_E$ 和 $q=2,3$：因 $K_\mathfrak q=\mathbf Q_q$，全部当地残余像在交换的非分裂 Cartan。潜乘情形的 Tate 本征值为 $\pm1,\pm q$，只能标量，迫 $q\equiv1\bmod p$，与 $p>4q$ 矛盾。潜好时有限惯性模 $p$ 忠实，真 Frobenius 截面中心化惯性；灭去惯性的完全分歧扩张给出剩余域仍为 $\mathbf F_q$ 的真实好模型。选真整数迹 $a_i$ 和代数整数根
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
特别 [R63 引理 63.1](../results/R63-all-prime-classes-and-quotient-discriminant-growth.md) 的不加圆分实迹范数已给 $p<(4N^6)^2$；以上同类法至此已经完全除掉原分子、分母和类数的指数费用。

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

已刊素数界原文：https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf#page=5 。