# R1871：浅三次第三完整 whole 行的真实 Fourier 商与全部三支目标

2026-12-04，Astra-serre-c6b3cebf-20261204。执行环境恢复后依 R1674、R1857 及此前已核推导新誊。取 R1849、R1857 的全部条件、原共同首根 $y_0$、原 $\widehat y=[y_0]$，保同一 $\delta\in\mathbf F_p$。沿用 $\mathfrak i=-d_\zeta\iota,\ J=\mathcal J_{\widehat y},\ f=\bar J,\ K_\diamond$，$F_j=f(\mathfrak i L^j g),\ b_j=\mathscr B(L^jg,v_H)$。实际 $\alpha=F_2/F_3=\bar A_0,\ F_3\ne0$。令 $a\in W$ 为 $\alpha$ 的固定提升。

## 1　同一惰性好算子的真四阶列

工作模 $p^2$。令 $H=\mathsf H_{\ell_0}=q s(M)$ 为 R1689/99 的惰性好素，$s=s_0+s_1M+\cdots,\ s_0\in W^\times$。这里 $s_0$ 为该真 Hecke 系数，与 R1857 §2 的归一乘子分开。$g_2=L^2g,\ w=Lg,\ w_2=L^3g$。R1674(1) 及 $\eta,c_h\in p^2W$ 给 $qg=0,\ qw=g,\ qg_2=w,\ qw_2=g_2$。故 $Hg=0,\ Hw=s_0g,\ Hg_2=s_0 w,\ Hw_2=s_0g_2+s_1g$。以 $a_j(u)$ 记 $\Theta_{\rm phys}(\mathfrak i u)$ 的实际宽六奇 Fourier 槽。定义
$
 \lambda_+=a_1(g_2)/a_1(g),\quad \lambda_-=a_{\ell_0}(w_2)/a_{\ell_0}(w),\quad
 G=g_2-\lambda_+g,\quad V=w_2-\lambda_-w.
$
分母均为原已付单位。$a_1(G)=a_{\ell_0}(V)=0,\ HG=s_0w$。R1630 的真 Fourier 公式给 $a_1(HV)$ 为固定单位乘 $a_{\ell_0}(V)=0$。而 $HV-s_0G=(s_1+s_0(\lambda_+-\lambda_-))g$；取首槽得 $\lambda_-=\lambda_++s_1/s_0$，故 $HV=s_0G$。迭代 $H^2G=s_0^2g,\ H^3V=s_0^3g$。同一好算子的 Fourier 递推使 $a_{\ell_0^2}(G),a_{\ell_0^3}(V)$ 均为单位：两次、三次的附加较低槽分别是 $a_1(G),a_{\ell_0}(V)$，已消。换图与真实返回常数皆为单位。置
$
 r=J(\mathfrak iG)/J(\mathfrak iV)\pmod{p^2},\quad
 \overline{J(\mathfrak iV)}=F_3,\qquad \bar r=\alpha .          \tag{1}
$
两标准 pure 参考的 $J$ 按定义取，R1802(11) 的 Fourier 替换则须在下述 whole 约化合计上作。

## 2　三个坐标的首位

$H(M)=M^3+puM^2+p^2vM+p^2c,\ \beta=\eta/p^2,\ \gamma=\beta/c$ 如 R1857。令
$
 P_1=M+pu,\quad P_2=M^2+puM+p^2v,\qquad
 r_h=\gamma P_2,\quad r_2=\gamma P_1+\lambda P_2,\quad
 r_4=\gamma+\lambda P_1+\mu P_2.                                \tag{2}
$
由 $Mr_2=r_h-c_h,\ MP_2=-p^2c$ 得 $\lambda=(c_h/p^2-\gamma v)/c$；由 $Mr_4=r_2-c_2,\ c_2=\mathscr B(g,L^4g)$ 得 $c_2=p\gamma u+p^2(\lambda v+\mu c)$。$r_4\in B$，$1,P_1,P_2$ 为整基，故 $\mu\in W$。又 $\mathscr B(g,L^6g)=\chi(\widetilde r_4)\equiv\gamma\bmod p$，因 R1718 对标准常项的误差为 $p^2$ 倍。于是 $\bar u=\overline{(c_2/p)/\mathscr B(g,L^6g)}$。

按 $v_K(z)=2,3,4$ 取 $(x',z')=(x,z),(M/p)(x,z),(x/M,z/M)$。$v_K(z')=2,\ x'=Az'$，故 $\Omega'=\mathfrak i e_\chi\Phi(z',-x')$ 为同一饱和图的整 whole。任取 $y'=x',z'$，将其标准代表记 $y'_0+y'_1M+y'_2M^2$，$C_y=\overline{y'_0/p}$，唯一写 $y'=Y_0r_h+Y_2r_2+Y_4r_4$。按 (2) 比系数得
$
 Y_4\in pW,\quad \overline{Y_4/p}=(C_y-\bar u\bar y'_1)/\bar\gamma,\quad
 \bar Y_2=\bar y'_1/\bar\gamma,\qquad
 \bar Y_0=(\bar y'_2-\bar\lambda\bar y'_1/\bar\gamma)/\bar\gamma. \tag{3}
$
对 $x',z'$ 的系数分别记 $X_i,Z_i$。如 R1857 表，置 $Z=\bar z'_1,\ Z'=\bar z'_2,\ U=\bar x'_2-\alpha Z',\ C_0=\overline{x'_0/p},\ C_1=\overline{z'_0/p}$，再置 $\Delta=C_0-\alpha C_1,\ E=\overline{(x'_1-a z'_1)/p}$。此篇 $\Delta$ 为具名单位，与 R1857(2) 的 socle 系数分开。$Z,\Delta$ 都是单位，$\bar x'_1=\alpha Z$，并有
$
 \overline{(X_2-aZ_2)/p}=(E-\bar u U-\bar\lambda\Delta/\bar\gamma)/\bar\gamma. \tag{4}
$
三支所新增的两列如下，均先在原整格中作差、除法再约化。

| $v_K(z)$ | $E$ | $Z'$ |
|---|---|---|
| 2 | $(b_2-a b_3)/p$ | $b_5$ |
| 3 | $(b_0-a b_1)/p^2-c(b_6-\alpha b_7)-v(b_4-\alpha b_5)$ | $b_3/p-u b_5$ |
| 4 | $(b_4-a b_5)/p-u(b_0-a b_1)/(c p^2)$ | $b_7-b_1/(c p^2)$ |

由 R1857 的 $x=\sum_{i=0}^3 b_{2i}M^i+M^4u_x,\ z=\sum_{i=0}^3 b_{2i+1}M^i+M^4u_z$。在 3 支，将标准 $y$ 乘 $M/p$ 后一次项是 $y_0/p-pv y_2$，二次项 $y_1/p-u y_2$；标准常项除 $p^2$ 时须读 $M^3$ 的 $-p^2c$ 项。$M^4 B$ 的标准常、一次、二次系数分别在 $p^3,p^2,p^2$ 中。在 4 支直接以 $p^2/M=-P_2/c$ 除 $M$；未展开尾部为 $M^3u_y$，其一次项模 $p^2$ 及二次项模 $p$ 均无贡献。2 支直接由标准系数得表。涉及整除时统一用 $a$ 作 $\alpha$ 的提升。

## 3　合并完整行

令 $P_0=\mathcal T_g^\circ/\bar K_\diamond,\ Q_0=\mathcal T_w^\circ/\bar K_\diamond,\ H_*=F_3 U-Z(F_4-\alpha F_5)$。若 R1857(10) 两必要行通过，则
$
 P_0=-F_3C_0/Z-\alpha\bar cH_*/\Delta,\quad
 Q_0=-F_3C_1/Z-\bar cH_*/\Delta,\quad
 P_0-\alpha Q_0=-F_3\Delta/Z.
$
写 ${\cal B}(j)=\{G_\star(\mathscr S\overline{\mathfrak i j})+\delta D(\overline{\mathfrak i j})\}/\bar K_\diamond$。$G_\star$ 始终保 R1807 两个 GH 整括号、临界及全部同号上尾。原整图展开给
$
 \Omega'\equiv\mathfrak i
 [Z_0g-X_0w+Z_2g_2-X_2w_2+Z_4 L^4g-X_4 L^5g]\pmod {p^2}.
$
这里 $\eta,c_h\in p^2W,\ c_2\in pW,\ X_4,Z_4\in pW$，正臂的 $\eta Z_0e,c_h Z_2e,c_2 Z_4e$ 皆消；其它 Fitting 分量以 R1857 的 $r_h,r_2\in p^2,\ r_4\in p$ 同消。反过来约化此式，$\bar Z_2$ 单位、裸 $g,w$ 的约化皆 whole 可达，因此 $\overline{\mathfrak i(G-aV)}\in\bar{\mathcal M}$。R1802(11) 在这一合计上读整 $J(\mathfrak iG)-aJ(\mathfrak iV)$ 的首位。分别对非 whole 的 $G,V$ 作该替换无此依据。$Z_4,X_4$ 的首位乘 $F_4,F_5$ 均保留。

在这个实际输入上，完整 vanishing 等价于
$
\begin{split}
 F_3\overline{(r-a)/p}={}&{\cal B}(G-aV)+\bar\lambda_+P_0-\alpha\bar\lambda_-Q_0\\
 &+(\bar Z_0P_0-\bar X_0Q_0)/\bar Z_2
 +F_3\,\overline{(X_2-aZ_2)/p}/\bar Z_2\\
 &-\{\overline{Z_4/p}\,F_4-\overline{X_4/p}\,F_5\}/\bar Z_2 .
\end{split}                                                       \tag{5}
$
将 (3–4) 及 $P_0-\alpha Q_0=-F_3\Delta/Z$ 代入；$\lambda$ 的两项为 $-\bar\lambda(P_0-\alpha Q_0)/\bar\gamma-F_3\bar\lambda\Delta/(Z\bar\gamma)=0$，$\mu$ 因 $Y_4\in pW$ 不出现。得
$
 \boxed{\displaystyle
 F_3\overline{(r-a)/p}={\cal B}(G-aV)+\bar\lambda_+P_0-\alpha\bar\lambda_-Q_0+
 \frac{F_3E+\Delta(F_5-F_3Z'/Z)
        +H_*(C_1/Z+\bar c\,U/\Delta-\bar u)}{Z}.}                 \tag{6}
$
上述真图参数 $z'$ 恰为二阶；它同取三、四阶参数的两个真输入构成导子 $\pi^2\mathcal O$ 的整基（不同的赋值模三，见 R1857 §5）。提升 $a$ 的变化同时进入左边与 $E$，(6) 不变。其它局部因子和所有返回仍须同一 $\delta$；R1809(9a),(13) 的整 $p$ 返回、完整 $q$ 前像与正 $p$ 补都不可由一个裸 Fourier 槽代替。此处已确定第三真 whole 行的指定必要值，两端是否相等仍待。
