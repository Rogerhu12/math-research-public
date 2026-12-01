# R1776　高度二 Honda 首退的 Dwork 根式与六角满导子两个系数的联合检验

沿 R1775，$J/L$ 是在原指定整标记上取的首退反 Cartan 扩张。在六角坏素 $p>37,\ p\equiv2\bmod3,\ v_pD=1$ 且 $p\nmid g_D$ 时，本篇也证明 $s\le\nu$（$\nu<\infty$）。因此 Gaussian 和六角的全部好坏惰素具有同一个结论：若 $p\nmid g_D$，原全局标记的最高整层恰为 $s=\min_{v_\ell j(F)<0}v_p(-v_\ell j(F))$，空集取无穷；整数 $j(F)$ 时 $F\sim_{\mathbf Q}A_D$。固定 $D$ 下任一这些事件失败的不同 $p$ 的乘积整除 R1769 同一有理整内容，仍是 Gaussian 的 $O(|D|^{3/2}\log(2|D|))$ 和六角的 $O(D_1^{4/3}D_2^{5/3}\log(2D_1D_2))$。坏素 $p$ 不再贡献额外 $\operatorname{rad}|D|$。$p\mid g_D$ 本身仍为必要条件。

## 1　两次 Dwork 分裂给真点域的全部乘法根式

用 R1775 §3 的同一整点模型、同一个有限局部比较域 $B$，$q=p^2,e=q-1$，$K_0$ 为其未歧常数域，$v(p)=1,v_B=e v$。可再作有限未歧扩域。选择 $x^{e}=p$，$\pi$、$b_0=\beta/p^\nu$、$\delta=v(\pi b_0)$ 如 R1775.(3–7)。固定一个精确根 $y^q-py=p b_0\pi^{1-t}x^p$，置 $Y=y/x$。于是有真正的等式
$$ Y^q-Y=R_x,\qquad R_x=b_0\pi^{1-t}x^{p-1},
 \qquad v_B(R_x)=-b,\qquad b=q-e\delta-p .                           \tag{1}
$$
$B(Y)=JB$ 为全歧初等 $p^2$ 扩张，$v_B(Y)=-b/q$。在 $B$ 中取 $\lambda^{p-1}=-p$，可以取 $\lambda=[c]x^{p+1}$，$[c]$ 是未歧 Teich 单位。定义
$$ {\cal D}(T)=\exp(\lambda(T-T^p))\quad\hbox{作为形式幂级数}.          \tag{2}
$$
为给出所需的超收敛评价，令
$$ E_p(Z)=\exp\left(\sum_{i\ge0} Z^{p^i}/p^i\right)
        =\prod_{p\nmid n}(1-Z^n)^{-\mu(n)/n}\in1+Z\mathbf Z_p[[Z]]. $$
乘积式由形式对数逐项 Möbius 反演；各指数在 $\mathbf Z_p$ 中，故系数整。因 $\lambda^p=-p\lambda$，(2) 等于
$$ E_p(\lambda T)\cdot
       \exp\left(-\sum_{i\ge2}(\lambda T)^{p^i}/p^i\right).            \tag{3}
$$
当 $v(T)>-(p-1)/p^2$ 时，$v(\lambda T)>1/(p-1)-(p-1)/p^2>0$，$p^2v(\lambda T)-2>1/(p-1)$（在该开界的端点准确相等）；更高 $i$ 的 $p^iv(\lambda T)-i$ 逐增并趋于无穷。故 (3) 给所属完备域中的非零值。同一开圆盘内也有
$$              {\cal D}(T)^p=\exp(p\lambda(T-T^p)).                  \tag{4}
$$
右端真收敛，因为 $p\,v(T)>-1$；两端幂级数在此域收敛，且特征零形式幂级数恒等。式 (2) 本身的裸指数无需在该点收敛。

在 (1) 里 $b/e=1-\delta-(p-1)/e<(p-1)/p$。所以 $Y$ 及 $Y^p$ 皆在 (3–4) 的开圆盘。对每个 $\alpha\in\mu_e$，$\alpha^q=\alpha$，将 (4) 先后用于 $\alpha Y$、$(\alpha Y)^p$，中间项字面抵消，得到
$$ \left({\cal D}(\alpha Y){\cal D}(\alpha^pY^p)\right)^p
       =\exp(-p\lambda\alpha R_x)=:U_\alpha\in B^\times .             \tag{5}
$$
这是原 $JB$ 中的乘法 $p$ 次根。右端的指数具有 $B$ 整深度
$$                       j_H=e\delta+2p<e,\qquad p\nmid j_H,          \tag{6}
$$
亦严格大于 $p+1$，故通常指数收敛。取 $\alpha_1,\alpha_2$ 的剩余为 $\mathbf F_{p^2}/\mathbf F_p$ 的一组向量空间基。对非零 $(n_1,n_2)\in\mathbf F_p^2$ 取整代表，以 $n_1\alpha_1+n_2\alpha_2$ 代替 (5) 指数中的 $\alpha$ 后仍有准确深度 $j_H$；因 $p\nmid j_H<e$，不可能是 $B$ 中 $p$ 次幂（对主单位写 $(1+T)^p$；低于 $e$ 的首项次数须为 $p$ 倍）。因此这两根式类独立。$JB/B$ 已知次数 $p^2$ 且包含这两个根，由 Kummer 理论，其**全部** radical 正是这两个实际指数单位类的 $\mathbf F_p$ 张成。

## 2　未歧系数与另一真实槽

在固定 $B$ 中，令 $\varpi=T(P_0)$ 是 R1772.(5–10) 的实际好辅助椭圆 CM $p$ 点的整 Teich 参数。良好 CM 惯性在 $\varpi$ 上按基本二级 Teich 角色作用，且 $v_B\varpi=1$。因 $x^e=p$，惯性在 $x$ 上也按根单位作用；二者商是单位，惯性在剩余域上恒等，故这两个根单位的剩余相同，Teich 单射使它们本身相同。因此 $\varpi/x$ 属未歧常数域。同理，$\pi/x^{e/t}$ 为未歧单位（$\pi^t/p$ 为固定未歧单位），$\lambda/x^{p+1}$ 亦然。R1743 的实际 Volkov 基给
$$       b_0=\alpha_0\pi^m,\qquad \alpha_0\in\mathbf Z_p^\times ,
                 \qquad (m+1)/t=\delta .                              \tag{7}
$$
这里逐字使用 R1743.(8) 及 §6 的同一实际整标架；在本篇待排的 $r=1,t=6$ 支，原 $v_pj\equiv1\bmod3$ 选择 $m=1$，所以 $b_0=(\alpha/p^\nu)\pi_6$ 且 $\alpha/p^\nu\in\mathbf Z_p^\times$，并非仅由赋值猜这个单项。其中可能的基的共同未歧单位伸缩对下式无影响。故 (5) 的 $-p\lambda R_x$ **恰为** $u_0\varpi^{j_H}$，$u_0$ 为未歧单位。只从它的赋值等于 $j_H$ 不能得此结论，(7) 是必要的输入。于是前一节所有根式均可用
$$                   \exp(c\,\varpi^{j_H}),\qquad
                         c\in\mathcal O_{K_0}                           \tag{8}
$$
作代表；这里实际 $c$ 属由 $u_0\alpha_1,u_0\alpha_2$ 生成的两维剩余子空间的相应整提升，并未宣称所有 $c$ 都出现。

现只需六角 $r=1$。设仍有 $s>\nu$。由 R1775 §1 原全局单位 $E_\chi\eta^{\delta_0-1}$（$\delta_0$ 为 R1772 的群元素，区别于本篇数值 $\delta$）的非零类属于 $JB/B$ 的 radical。记同一单位类为 $U$。在 R1772 的实际未歧系数整幂级数中，$\delta=1/3$，
$$ j_H=a'=e/3+2p,\quad a=2e/3+2,\qquad
 U\equiv 1+c_{a'}\varpi^{a'}+c_a\varpi^a
                         \pmod{\varpi^{a+1}},\quad
 c_{a'},c_a\in\mathcal O_{K_0},\quad \bar c_a\ne0 .                  \tag{9}
$$
理由是对数只在 $a,a'\bmod e$ 有项，$2a'>a$；所以这两次在整乘积中与对数一致，亦无中间乘积槽。满射线范数 (1772.8–10) 与 $p\nmid g_D$ 锁定 $c_a$ 的非零剩余，即使较小槽 $a'$ 已经非零也一样。完整整幂等元的局部代表可取主单位连续二项幂；同全局模 $p$ 类相容。这里未使用 $U$ 可由任意给定期望首系代表。

式 (8) 也满足 $\exp(c\varpi^{a'})\equiv1+c\varpi^{a'}\pmod{\varpi^{a+1}}$：$2a'>a$，而通常指数的第 $n\ge2$ 项之整估值 $n a'-e v_p(n!)$ 在该窗之外（$2\le n<p$ 直接，$n\ge p$ 用 $v_p(n!)\le n/(p-1)$）。若 (9) 的类属于 (8)，两者之比即为 $B$ 的 $p$ 次幂。若 $\overline{c_{a'}-c}\ne0$，其首位为 $a'$，非 $p$ 倍且低于 $e$，矛盾。否则 $c_{a'}-c\in p\mathcal O_{K_0}$，该项直接移至深度至少 $a'+e>a$。余下首项便准确是 $c_a\varpi^a$，因 $p\nmid a<e$，亦不可能是 $p$ 次幂。两种均矛盾。这里发挥作用的是未歧系数及**两个实际槽合用**；两扩张在较浅槽非零时的唯一上跳本会相同。

故六角 $r=1$ 也不允许 $s>\nu$。其它情形、整数 $j$ 到同源及原全部事件的积界由 R1775、R1772、R1771、R1769 合并得到。证明中没有增加局部根域来改变原全局单位，也没有假设任何未证的类数非整除。