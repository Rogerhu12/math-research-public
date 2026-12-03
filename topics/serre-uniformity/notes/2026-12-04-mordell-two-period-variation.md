# 两个准周期标量在原三行组合中的最高变动系数

**形式变化的范围。** R1834 已证明实际 $\alpha=-\beta/3,\gamma=\beta/2$；本文保留固定之前的形式敏感性计算，所替换的 $S_\theta$ 不具有原同源身份，不能用它选择真实标量或推出四原点非零。

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 R1825–R1826 的 $F=1-3Y^2+3Y^4,\ H=F^{-1/2}$，$S$ 为原实际平方 Frobenius 的第二位，$p>37,\ p\equiv11\bmod12,\ q=p^2$。记 $M_p' = F^{(p-1)/2}$，$M_p(0)=[Y^p]M_p=0$。设 $A_<(Y)$ 是 $M_p$ 的 $Y^{<p}$ 截断，$w=1/b$，$s=(3-2b^2)/4$。本篇将 R1826 的形式参数变化与实际的原指定值列清；替代的 $S$ 不当作真实同源。

在 R1825 的单个纯组合
$$
 D_p(b)=K_4(b)-bK_3(b)/2+sK_2(b)
$$
中，将式子里的 $S$ 替作 $S_\theta=S+\theta K^p,\;\theta\in\mathbf F_p$。取 $K=[z]_{<p}$、$K=[YH]_{<p}$ 分别对应 R1826 中改变 $\alpha$、$\gamma$，其它参数固定。$\beta=-1/\bar h_{p-3}$ 不动。$S_\theta$ 的浅部与 $S$ 相同，$r_2=b^2,\ r_3=3b-2b^3,\ r_4=2b^2-b^4$ 保持原值。对 $\theta$ 的数值函数均取 $\deg\le p-1$ 的唯一代表。两种变化的第 $\theta^{p-1}$ 个系数都是零。对第 $\theta^{p-2}$ 项，分别记两种结果为 $C_\alpha,C_\gamma$。精确有
$$
 \begin{split}
 C_\alpha&=s b^2\{bM_p(w)-M_p(1)\},\\
 C_\gamma-C_\alpha&=b^2(1-b^2)-2s b\{A_<(w)-bA_<(1)\}.             \tag{1}
 \end{split}
$$
特别当 $p\equiv23\bmod24$ 时，必有 $\mathbf F_p^\times$ 标记 $b^2=3/2$，其 $h^2=b^4-3b^2+3=3/4$ 也是非零平方；这里 $C_\alpha=0,\ C_\gamma=-3/4$。故 (1) 的原三行组合，作为 $\alpha,\gamma$ 的数值多项式，不能在**整个实支**统一删去两个标量。这个特设标记不代换四个原 $c$，也不对 $\theta=0$ 的原值作非零推断。

证明。R1825 的换标项只读 $J(S_\theta)=S_\theta^{p-1}S'-Y^{p-1}(S')^p$ 至次数 $5p-2$。其中 $\theta^k$ 项阶至少 $(p-1)(k+1)$；开 $p$ 次根时 $\theta$ 是 $\mathbf F_p$ 的原标量。$E_b$ 的低阶分母只须 $S/Y$ 到次数四，故该部分的 $\theta$ 次数至多四。$L_i$ 的变差从
$$
 \sum_{n\ge0}
 \frac{\binom{1-i}{n}}{i-1}\theta^n
        \operatorname{Res}_0 Y^{-q}S^{1-i-n}K^{pn}\eta_b
$$
直接取得。所读窗 $n\le p+1$，折回的 $\theta^p,\theta^{p+1}$ 只添至 $\theta,\theta^2$。在 $n=p-1$ 处模 $p$ 只有 $i=2$ 非零，再作一次 Cartier 得 $\operatorname{Res}_0 Y^{-p}S^{-1}K^{p-1}\eta_b=-b^2$（两个奇参数之单位部分均偶）。原 $\Delta_2$ 恰消。

在 $n=p-2$ 处只有 $i=2,3$。写 $Y^{-p}S^{-1}K^{p-2}=Y^{-3}(1+\delta Y^2+O(Y^4))$，标作 $\alpha$、$\gamma$ 的两种 $K$ 给 $\delta=-3/2,-7/2$，来自 $S=Y+Y^3/2+\cdots$。$i=3$ 的未校准系数是
$$
 \tfrac12\operatorname{Res}_0 Y^{-3}(1+\delta Y^2+O(Y^4))\eta_b
                           =-\tfrac12(b^3+\delta b).
$$
$i=2$ 给 $-\operatorname{Res}_0 Y^{-3}(1+\delta Y^2+O(Y^4))\mathcal C(S\eta_b)$。由 R1826，所需窗内 $S=M_pH^p+V^p$，$V=\nu Y+O(Y^3)$ 为共同奇级数；可能的 $Y^q$ 项离该窗更远。$\deg M_p\le2p-1$，$[Y^p]M_p=M_p(0)=0$。按 $p$-基 $Y$ 分解并在 $w$ 取各权，有
$$
 \mathcal C(M_p\eta_b)=(a_w+d_wY)\eta_b,\quad
 a_w=A_<(w),\quad a_w+w d_w=M_p(w).
$$
因此 $\mathcal C(S\eta_b)/\eta_b=a_w+(d_w+\nu)Y+
(3/2)a_w Y^2+O(Y^3)$。代入，$i=2$ 未校准值为
$$
        b^3M_p(w)+b(\delta+3/2)A_<(w)+b^2\nu .
$$
真实 $\Delta_2$ 消去 $\nu$。将这两行分别乘 R1825 的 $s,-b/2$ 并减原参考，先取 $\delta=-3/2$，再取 $-7/2$ 后作差，即 (1)。

也可用一个低于 $p$ 次的同一原函数写两处测试：若取 $\lambda=1/\sqrt3\in\mathbf F_p$，$F(\lambda/Y)=F(Y)/(3Y^4)$ 给系数关系
$$
              M_p(Y)=A_<(Y)-\lambda^{-1}Y^{2p}A_<(\lambda/Y).
$$
确两端低于 $p$ 的项相同，且若 $1\le j<p$，$[Y^{2p-j}]M_p=-3^{(p-1)/2}\lambda^{j-1}[Y^j]M_p$，这里 $3^{(p-1)/2}=1$。高项全由这式给尽。R1825 的 $Y^q$ 平移在每个原校准行单独消；(1) 的两个最高系数则精确描述另一种变化。对原四个 $c$，它们是否都消取决于各自固定 $1/c$ 处的这两个明确有限积分值。当某个形式变动系数非零时，也还须计算原 $\theta=0$ 的规定值。
