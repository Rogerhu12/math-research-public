# R1404　同指标单位扭全部循环商在所有 p 位的末 p−2 次提升及准确共同深度

2026-11-29。**已证明。** 取 R1366、R1381、R1387 与 [R1400](R1400-original-adjacent-primitive-prime-slopes-on-cyclic-Fermat-quotients.md) 的同一四个 $d$、充分大同指标 $p\equiv5\bmod6$、$p$ 在 $\mathbf Q(\sqrt{-d})$ 惰性、原 $B_p=Z^p>1$ 及实际标量 $c=1$。令 $H=\mathbf Q(A_d[2])$，$E_0:Y^2=X^3+1$，$Q$ 为原三同源标记，$\alpha=\lambda(-Q),\ \beta=1-\alpha$，$\lambda=(1+Y)/2$。写
$$
               s=v_p\big(\log_{E_0}([p+1]Q)\big)-1\ge1 .
$$
R1387 §1 证明 $s$ 有限、与三个标记及 $H$ 的 $p$ 位无关，亦可用原 $M_d$ 上的 $[p+1]G_d$ 取同一深度。令 $C$ 遍历原带标记 Fermat 曲线全部 $p-2$ 个正属三尖循环商，$J=\operatorname{Jac}(C)$，$D=[P_C-B_C]\in J(H)$。对**每个** $w\mid p$、每个 $C$，该点在 $H_w$ 可先除 $[p]^{s-1}$ 后再通过标准 $[p]$ 分解的末 $p-2$ 个箭头。对所有商和所有这些位，最大的共同整 $p$ 幂除数恰为 $p^{s-1}$。特别全体 $D$ 在各 $H_w$ 都可被 $p$ 除，当且仅当原 $\log_{M_d}([p+1]G_d)$ 深度至少三。下文给出全部商在同一真实光滑局部坐标上的微分估计。

## 1　有单位导数的原局部图

对非尖斜率 $\Lambda$ 取 $(a,b)\in(\mathbf F_p^\times)^2$ 张成其正交线，$a+b\ne0$，取 $1\le a,b\le p-1$ 的整数代表。R1400 的上层有 $\alpha u^p+\beta v^p=1$，$B=(1,1),\,P=(U,V)$。在商上取
$$
      x=\alpha u^p,\qquad t=u^a v^b,\qquad
      t^p=f(x),\quad f(x)=(x/\alpha)^a((1-x)/\beta)^b .
$$
几何函数域即此域，因为 $t$ 检测对偶非零角色且 $x$ 是三尖直线参数。$B_C=(\alpha,1)$，$P_C=(x_1,t_1)$，$x_1=\lambda([p]Q),\ t_1=U^aV^b$。各 $H_w/\mathbf Q_p$ 未分歧且剩余域 $k=\mathbf F_{p^2}$。固定 $\alpha$ 的六个 $S_3$ 共轭对应六个交比且互异：原 $A_d$ 的 $j$ 不为 $0,1728$，R1366 §1 的二挠标记确定其交比。因此排固定有限多个共轭差的素因子后，任一 $w\mid p$ 之 Frobenius 换位都不固定 $\bar\alpha$，即 $\bar\alpha\notin\mathbf F_p$。$\alpha,\beta$ 为全单位。于是同时对所有这些 $(a,b)$，
$$
             f'(\alpha)=\frac{a-(a+b)\alpha}{\alpha\beta}
                     \in\mathcal O_{H_w}^\times .                     \tag{CL.1}
$$

$p$ 点的 Frobenius 平方为 $[-p]$，故 $x_1\equiv\alpha,\ U,V\equiv1\bmod p$。在 $-Q$ 用不变微分 $dX/(2Y)$，$\lambda$ 的对数导数在此指 $d\lambda/(dX/(2Y))=3X(Q)^2/2$；它是单位（排固定坏位）。$[p]Q=-Q+[p+1]Q$，因此 $v_p(x_1-\alpha)=s+1$。由 $U^p=x_1/\alpha,\ V^p=(1-x_1)/\beta$，在未分歧主单位群取对数，
$$
    p\log t_1=a\log(x_1/\alpha)+b\log((1-x_1)/\beta).
$$
右边的首项是 $(x_1-\alpha)f'(\alpha)$，其余第 $j\ge2$ 项估值至少 $j(s+1)-v_p(j)>s+1$。所以 $v_p(t_1-1)=s$。这份精确估计对所有商使用同一个 $s$。

取整仿射方程 $t^p=f(x)$ 局部化于 $x(1-x)f'(x)t\ne0$ 的相应整开集 $\mathcal U$。因对 $x$ 的偏导为单位，这是底上光滑的模型，含 $B_C,P_C$ 的截面。两点模 $p^s$ 相同。其在 $\bar B_C$ 的完成环以 $h=t-1$ 为形式参数，$x=x(h)$ 是唯一满足 $x(0)=\alpha$ 的整隐函数。过 $W=H_w(\zeta_p)$，$\delta:t\mapsto\zeta_p t$ 固定 $x$、保持该开集及同一剩余点。写 $\pi=\zeta_p-1$，则 $\delta^*h=h+\pi(1+h)$。

## 2　潜在好整格上的严格正深

$C\to\mathbf P^1$ 的三个分歧指数全为 $p$，属 $g=(p-1)/2$。因为商的 Jacobian 为零，$1+\delta+\cdots+\delta^{p-1}=0$ 在 $J$ 上，且 $2g=p-1$；$\mathbf Q(\zeta_p)\hookrightarrow\operatorname{End}^0_W J$ 给出满维复乘（即由 $\delta$ 生成的那一个实际作用）。Serre–Tate，*Good reduction of abelian varieties*，Ann. of Math. 88 (1968)，§5 Theorem 6(a)，印刷 p.503，给 $J$ 潜在好约化。[原文](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf#page=12)。取有限 Galois 扩域 $L/W$ 使 $J$ 具有好模型 $\mathcal J/\mathcal O_L$，允许 $p$ 整除 $[L:W]$。写 $e_L$ 为绝对分歧指数，始终用 $v_p(p)=1$。

真正 Abel 映射 $i:C\to J,\ R\mapsto[R-B_C]$ 在 $\mathcal U_L$ 上由好模型的 Néron 映射性质唯一延拓。其特殊纤维恒定：在剩余域的代数闭包记 $x=z^p$，则 $t$ 是 $z$ 的有理函数。$f$ 不是 $p$ 次幂（例如 $x=0$ 的次数 $a$ 不被 $p$ 除），故 $[\bar k(x,t):\bar k(x)]=p$，恰有 $\bar k(x,t)=\bar k(z)$。此约化不可约，且所选开集光滑。到好 Abel 簇特殊纤维的映射从有理曲线的开集延到光滑射影模型 $\mathbf P^1$，必为常值。这最后一步在正特征同样成立，可由 $\operatorname{Jac}(\mathbf P^1)=0$。所以对好 Néron 格的**任意**整不变微分 $\nu$，
$$
              i^*\nu=g_\nu(h)\,dh,\qquad
              g_\nu\in\mathfrak m_L\mathcal O_L[[h]] .                \tag{CL.2}
$$
严格正深作用于每个系数，因为整映射拉回的微分在整个光滑特殊开集上模 $\mathfrak m_L$ 为零，而非只在 $\bar B_C$ 的切向为零。

令 $\ell=\delta-1$。由于 $i\delta$ 与 $\delta i$ 只差固定平移，$\ell^*$ 拉回后即 $\delta^*-1$。在上述完整图内替换 $h\mapsto h+\pi(1+h),\ dh\mapsto(1+\pi)dh$，任一整微分与其像之差系数都被 $\pi$ 整除，因该代换模 $\pi$ 恒等。含常数 $\pi$ 的代换在 $(\mathfrak m_L,h)$-进完成中有定义。迭代 $k$ 次得
$$
       i^*(\ell^*)^k\nu \in \pi^k\mathfrak m_L\mathcal O_L[[h]]\,dh .
$$
此处没有将好模型的整微分格按复乘特征值分裂。

$D=i(P_C)$ 由 $\mathcal U_L$ 的延拓在 $\mathcal J$ 原点形式群的深度至少 $s$，因为 $P_C\equiv B_C\bmod p^s$ 且 $i(B_C)=0$。对数在此单射。把上述微分从 $h=0$ 积分到 $t_1-1$，即得 $\langle\log D,(\ell^*)^k\nu\rangle$：形式 Abel 映射拉回的对数与这个原点归零的原函数微分相同；有理系数幂级数可在这两端收敛取值。第 $j$ 次积分单项产生的估值下界为 $v_p(\pi^k)+1/e_L+js-v_p(j)$，$j\ge1$ 时末两项 $js-v_p(j)\ge s$。故
$$
        v_p\langle\ell^k\log D,\nu\rangle
                    \ge s+\frac{k}{p-1}+\frac1{e_L}.                 \tag{CL.3}
$$

## 3　真实同源复合、野扩域下降与共同最大幂

令 $A_j=J/J[\ell^j]$。圆分 Galois 共轭只将 $\ell$ 乘单位，故 $A_j$ 与由 $[p]$ 诱导的 $\phi_m:A_{p-1-m}\to J$ 在 $H$ 定义，$0\le m\le p-1$。此为 $[p]$ 的末 $m$ 条箭头。过 $W$，取 $\ell^{p-1-m}$ 给 $A_{p-1-m}\simeq J$，则 $\phi_m$ 变为 $u\ell^m$，其中 $u=p/\ell^{p-1}\in\mathbf Z[\zeta_p]^\times$。该单位及其逆在好 Néron 模型上为整自同构。对 $\phi_m$ 后接 $[p]^{s-1}$ 的复合同源，在 $\operatorname{Lie}$ 中的逆像对数可写为
$$
              \frac{\ell^{p-1-m}}{p^s}\log D .
$$
(CL.3) 给它在好整格的每个坐标至少深 $\frac{p-1-m}{p-1}+\frac1{e_L}$。当 $m\le p-2$ 这严格大于 $1/(p-1)$，包括临界 $m=p-2$。深形式群的指数给唯一同对数的深点，其经复合的像与 $D$ 同在深球且同对数，故确实给出群点提升。深度阈值是光滑交换形式群整参数的标准对数/指数收敛界；也可对每个 Lie 向量以该方向的整左不变导子展开指数，第 $j$ 项分母至多 $j!$，而 $v_p(j!)\le(j-1)/(p-1)$。

$\operatorname{Gal}(L/W)$ 通过唯一的好 Néron 模型运输保持整格和上述绝对深球，$\ell,D$ 在 $W$ 定义；唯一深指数点因此为 $W$ 有理。这一步不以素于 $p$ 的次数下传野扩域。复合同源在 $H_w$ 已定义，其 $p$ 幂阶核的连接类限制到 $W$ 为零，而 $[W:H_w]=p-1$，限制–核限制迫连接已在 $H_w$ 为零。对单个 $[p]$ 的末 $m\le p-2$ 级，在 $H_w$ 没有先前提升的歧义：尖差 $[(x=0)-(x=\infty)]$ 生成 $J[\ell]$，其 $p$ 倍是 $\operatorname{div}(x)$，阶非一因为曲线正属。它在 $H_w$ 定义。$J[p]$ 为秩一圆分格模 $p$，同 R1402 §3；各末级核从右数的角色为 $\omega^j$，$1\le j\le m$（用 $\sigma(\ell)/\ell\equiv\omega(\sigma)\bmod\ell$）。未分歧的 $H_w$ 上圆分惯性取满，故这些核都无 $H_w$ 不变量。对 $s>1$ 仅需存在一条完整的复合提升，没有将较高 $[p]$ 除点都说成唯一。

反向取 R1387 §1 末的实际双曲商 $\Lambda=\ker(i+j)$、原三次域剩余次数二的位 $T_v=H_w$。该文已由真正 Frobenius 差点和全部未分歧 $p$ 幂挠的计算证明 $Z=2[P_C-B_C]$ 在此不被 $p^s$ 除；在这里的去扭识别确将它送至 $2D$。因此这组商及位的共同 $p$ 整除次数至多 $s-1$，而上面的构造处处达到之。$s\ge2$ 等价于原椭圆第三位消失，给出开头的全组等价条件。本篇不逐一判定各非双曲商在临界第 $s$ 个整幂是否分裂，亦没有从全部当地提升推出全局提升。全文纸面，无数学程序。