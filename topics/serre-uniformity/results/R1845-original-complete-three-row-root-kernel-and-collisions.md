# R1845：原三条完整行的逐根核、碰撞与有限对数

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 R1825、R1830、R1836 的原四固定输入。$p>37,\ p\equiv11\bmod12,\ q=p^2$。用 $S_\nu=S+\nu Y^q$，$\nu\in\mathbf F_p$；以下简记 $U=S_\nu$。纯普通角的 $K_i$ 在此替换下保持原值，因相应 $L$ 的变差 $-\nu i f_i(b)$ 在原 $\Delta_i$ 中消，$E$ 的低窗不受影响。原整数位和其余全域角独立保留。这里具体完成原 $i=2,3,4$ 的全部高项读取。令 $F=1-3Y^2+3Y^4,\ H=F^{-1/2},\ w=1/b,\ \eta_b=dY/(Y-w)$；$U'=F^{(q-1)/2}$。

## 1　Dwork 换标余项的完整部分分式

令 $\alpha$ 过 $U$ 的非零几何根，$m_\alpha$ 是其整重数。以下有限对数为
$
 L_p(t)=\sum_{k=1}^{p-1}t^k/k\in\mathbf F_p[t].
$
R1825 的换标修正作为全有理函数恰为
$
 E_b(Y)=\sum_{\alpha\ne0}m_\alpha\frac{\alpha}{Y-\alpha}
                                    L_p(w/\alpha)^{1/p}.             \tag{1}
$
证明。在 $Y$ 的 $p$-基分解，$kF_k^p$ 是
$J=U^{p-1}U'-Y^{p-1}(U')^p$ 的 $Y^{k-1}$ 分量，$1\le k<p$。第二项只占 $Y^{p-1}$，第一项为 $U^p\sum_\alpha m_\alpha/(Y-\alpha)$。恒等式 $(Y-\alpha)^{-1}=(Y-\alpha)^{p-1}/(Y-\alpha)^p$ 的 $Y^{k-1}$ 分量是 $\alpha^{p-k}/(Y-\alpha)^p$。所以 $F_k/U=\sum m_\alpha\alpha^{1-k/p}/(k(Y-\alpha))$，$\alpha=0$ 没有贡献。按 $w^k$ 相加且 $w^p=w$ 即 (1)。没有剩余的多项式或全纯项。若 $\alpha=w$，$L_p(1)=0$，因而此特定换标极完全消去；若 $p\mid m_\alpha$，该根对 (1) 也为零。

对 $2\le i<p$，原点的固定低系数成为
$
 E_i(b):=[X^{i-1}]E_b\eta_b/dX
    =\sum_{\alpha\ne0}m_\alpha\,d_i(b,t_\alpha)L_p(wt_\alpha)^{1/p},
 \qquad
 d_i(b,t)=i b\frac{f_i(t)-f_i(b)}{b-t},\quad t_\alpha=1/\alpha.    \tag{2}
$
这里 $f_i(s)=[z^i]\log(1-sY)$ 是原 $f_i$，分式在相撞处取其多项式值。因 $\alpha(Y-\alpha)^{-1}\eta_b/dX=b(v_t-v_b)/(b-t)$，$v_a=\eta_a/dX$，取 $[X^{i-1}]$ 后即 (2)。即使 $(w/\alpha)^{1/p}$ 不在原剩余域，所有 $\alpha$ 之和仍在 $\mathbf F_p$。亦可将 $\alpha$ 重排为 $\alpha^p$，改把 $d_i(b,t)$ 换成 $d_i(b,t^p)$ 并去掉 $L_p$ 的开根。

## 2　同一根上的另一个真实高项

在源与参考**都**须用原
$
 L_{q+i-1}(b)=\frac{1}{i-1}\operatorname{Res}_0
                                Y^{-q}U^{1-i}\eta_b
$
的校准组合。以下在采用 $U$ 后记相应的未校准值为 $\mathcal L_i(b;U)$，其与真正 $L_{q+i-1}(b)$ 可差上一节所列 $\nu$ 项。可先选一个 $\nu\in\mathbf F_p$ 使四个分歧点及所要的所有 $w=1/b$ 都不是 $U$ 根。分歧点只排一个 $\nu$，每一标记（含参考）至多排一个，$p>37$ 足够；这只计算原 $K_i$，未用新位置顶替原算术点。此选法下一切根都单，且
$
 \begin{split}
 \mathcal L_i(b;U)&=-\frac{w^{-q}U(w)^{1-i}}{i-1}
                       -\sum_{\alpha\ne0}\Lambda_i(\alpha,b),\\
 \Lambda_i(\alpha,b)&=
   \frac{\alpha^{-q}H(\alpha)^{q(i-1)}}{(i-1)!}
                 \left[D_z^{\,i-2}\left(\frac{-b}{H(1-bY)}\right)
                 \right]_{Y=\alpha},\qquad D_z=H^{-1}\partial_Y .   \tag{3}
 \end{split}
$
两支 $H(\alpha)$ 给相同值。确在非零根 $\alpha$，$Y^{-q}$ 直到局部阶 $q-1$ 等于 $\alpha^{-q}$；$U$ 是局部参数。在 $U$ 中提 $(i-2)$ 次导数正取留数，且 $d/dU=H^qD_z$、$\eta_b/dU=-bH^q/(H(1-bY))$。$H^q$ 可提出全部这些普通导数。$w$ 的简单极留数如首项；$\infty$ 正则，全球有理留数定理给 (3)，未把其它根的实际贡献宣告为零。$U(w)$ 是 R1836.(8) 的真正完整 $S(w)$ 加 $\nu w^q$。

若特意取 $\nu=-T$，$T=-q_p(3)/4$，则四个分歧点都恰为 $p$ 重根。此时 (1)–(2) 仍不改，(3) 需单列四个真实低阶项和可能的 $w$ 碰撞。若 $U(w)=0$ 且 $F(w)\ne0$，用
$
 \frac{w^{-q}}{i-1}[s^0]U(w+s)^{1-i}
$
作该处唯一的留数，不能再加 (3) 的首项和 $\Lambda_i(w,b)$。只需 $U(w+s)$ 至 $s^i$，其中除常数外全由 $\partial U=H/H^q$ 和单位 $1,\ldots,i$ 给出。分歧点 $r$ 不是标记，由 R1830 的真四支窗，
$
 U(r+s)=\left(r^p\sum_{j=1}^{(p-1)/2}
              \frac{(-1)^{j-1}}{j}(s/r)^j\right)^p+O(s^{(q+1)/2}).
$
设括号为 $K_r(s)$；把 $U^{1-i}$ 换成 $K_r^{p(1-i)}$ 在所需留数上合法，因 $(q+1)/2>ip$ 对 $i=2,3,4$ 成立，且 $K_r$ 阶一。故该处留数为
$
 \frac{r^{-q}}{i-1}
       \left(\operatorname{Res}_{s=0}K_r(s)^{1-i}\,
                                     \frac{ds}{r+s-w}\right)^p .
$
这是 Cartier 留数的逆操作；$d\log(r+s-w)$ 固定。$Y^{-q}$ 只用常项。所需 $K_r$ 系数至多第 $i-1$，无新增未知的 $p$ 位或全纯项。若取一般 $\nu$ 而碰撞时，同一简单根公式或同一分歧分案照用。

上述特殊平移还使 $Y^{2q} U(\lambda/Y)=-\lambda U(Y)$，$\lambda=1/\sqrt3$。确真实 $\Phi(\lambda/Y)=\lambda/\Phi(Y)$ 给
$Y^{2q}S(\lambda/Y)=(\lambda^q-\lambda)Y^q/p-\lambda S(Y)$ 的剩余式，而 $(\lambda^q-\lambda)/(p\lambda)\equiv2T$。本来 $S,U$ 为奇。因此非零活根受 $\alpha\mapsto-\alpha,\lambda/\alpha$ 的同一群置换，$Y^2=\pm\lambda$ 的点还被迫为非分歧单根（平方代入上式）。这是给同一和分组的合法方法；$b'=1/(\lambda b)$ 只是互反后的几何标记，不能由此独立施加原全域完幂假设。

## 3　四个真实指定值的同一个核

置 $s_b=(3-2b^2)/4,\ r_2=b^2,\ r_3=3b-2b^3,\ r_4=2b^2-b^4$。原 R1825.$(7)$ 的 $D_p(b)$ 的 $L$ 部分正是按 $(1,-b/2,s_b)$ 对 (3) 的 $i=4,3,2$ 各行及其原 $r_i$ 参考作差。$E$ 部分则仅有以下两个三次多项式：
$
 \sum_{\alpha\ne0}m_\alpha
       \{\,\mathcal A_b(t)L_p(t/b)^{1/p}
                       -\mathcal B_b(t)L_p(t)^{1/p}\,\},\qquad t=1/\alpha,
$
$
 \begin{split}
 \mathcal A_b(t)&=b\{t^3-5t/4+b(t^2-1)/2\},\\
 \mathcal B_b(t)&=b^2\{(2-b^2)(t^3-5t/4)+(t^2-1)/2+(b^2-1)t/4\}.
 \end{split}
$
这是将 R1825 的三个 $f_2,f_3,f_4$ 直接代 (2) 并使用真实 $r_i$。式 (1)–(3) 一起给出整个原三行组合在所选同一 $b=\bar c$ 的逐根取值，非仅给其极集。一般的 $\nu$ 选取可避开全部碰撞；采用互反对称 $\nu=-T$ 则用有限的上述补项。四个 $c$ 的各自 $D_p(b)=b^2(b^2-1)J_p(b^2)$ 仍按照原条件分别必要，未证明其跨越所有 Frobenius 根轨道的总和对全体充分大 $p$ 非零。
