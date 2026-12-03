# R1857：浅三次的原具名输入、整 whole 基与两个完整裸参考的指定值

2026-12-04，Astra-serre-c6b3cebf-20261204。假设同 R1849：
充分大 $p=6k-1\equiv11\pmod {12}$、满活跃 $r_M=n,d_+=2$，
R1811 的唯一正低域落在非主 CM 的非极大三次支，
$y_0\in\mathbf F_p^\times$ 为全部原 whole 共同首根。
保原 $I=i\mathcal O$、$A=x/z$、$z/i$ 为单位以及
$\mathfrak i=-d_\zeta\iota$。记 $f=\overline{\mathcal J_{\widehat y}}$，
$\widehat y=[y_0]$。所求局部完整条件是 R1787 的
$$
              U_+(\delta)-A U_-(\delta)\in p^2\mathcal O,        \tag{0}
$$
其中同一 $\delta\in\mathbf F_p$ 供其它因子和全部返回共用。
下面的实际首层读数先不假 (0) 成立。

## 1. 归一化整基与原周期的单位差

R1814、R1829 给
$$
 B=W[M]/H=W+\pi^2\mathcal O,\quad
 v_K(M)=v_K(\Gamma_-)=2,\quad v_K(p)=3.
$$
三个共轭等阶及基本对称式的整数赋值给
$$
 H(M)=M^3+puM^2+p^2vM+p^2c,\qquad c\in W^\times.
$$
令
$$
 \omega_0=M^2/p,\qquad Q_0=M^3/p^2=-c-u\omega_0-vM.
$$
$\omega_0$ 为统一元，$1,\omega_0,M$ 的赋值为 $0,1,2$，
不同模三。其线性组合整恰当三个 $W$ 系数整，所以它们构成
$\mathcal O$ 的整基。乘法为
$$
       M^2=p\omega_0,\quad \omega_0M=pQ_0,\quad
                  \omega_0^2\equiv-cM\pmod {p\mathcal O}.
$$
写 $A=A_0+A_1\omega_0+A_2M$，由 $B+BA=\mathcal O$ 得
$A_1\in W^\times$。用同一个负阶的标准代表
$$
 z=z_0+z_1M+z_2M^2,\qquad x=x_0+x_1M+x_2M^2.
$$
由于 $i\mathcal O\subset B$，$v_K(i)\ge2$，所以 $x_0,z_0\in pW$。
原完整点的具名周期为
$b_0=\mathscr B(g,v_H)$、$b_1=\mathscr B(w,v_H)$；
R1269、R1672、R1718 给
$x_0\equiv b_0,z_0\equiv b_1\pmod {p^2}$。
置 $B_0=\overline{b_0/p},B_1=\overline{b_1/p}$。

先取 $v_K(z)=2$，等价于 $\bar z_1\ne0$，亦即实际 $ML_-\ne0$。
用 $x=Az$ 及 $M^3/p=-pc-uM^2-pvM$ 取标准常项，再除 $p$，得到
$$
              B_0-\bar A_0B_1=-\bar c\,\bar A_1\bar z_1\ne0.    \tag{1}
$$
所以两个未重标的实际周期至少一个恰为 $p$ 阶。这里 $x_0$ 只记当前标准代表常项，不改原完整点。

## 2. 同一个 Abel 标度的 fixed-$P$ 障碍

写 $\Gamma_\pm=\sum_{j=0}^2g_{\pm,j}M^j$；两常数都在 $pW$，
且 $l_-:=\bar g_{-,1}\ne0$。首根给
$\bar g_{+,1}=\bar A_0l_-$，原周期给
$\bar x_1=\bar A_0\bar z_1$。令
$$
 s_0=l_-/\bar z_1,\qquad
 \lambda=s_0+\lambda_1M,\qquad
 \bar z\,\lambda=\gamma_- \quad\text{于 }B/pB.
$$
$\lambda_1$ 唯一，添 $M^2$ 不改与 $\bar x,\bar z$ 的乘积。
于是有唯一 $\Delta\in\kappa$ 使
$$
 \gamma_+-\lambda\bar x=\Delta M^2,\quad
 \Delta=\bar g_{+,2}-\bar A_0\bar g_{-,2}
             -s_0(\bar x_2-\bar A_0\bar z_2).                   \tag{2}
$$
$\Delta=0$ 恰是 R1796.(14) 的原 fixed-$P$ 加 CM 行在本处可升；
不推出其它处同时可升。其物理乘子是 $\bar\upsilon\lambda$。

这不是一个无尺度的抽象余类。R1829 的原
$J_\infty=qv_{T_\infty}$ 在负 CM 的 $qBe'$ 坐标有单位系数
$d_\infty$，因 $\mathscr G(w_*,J_\infty)=-6m^2$。
$e_\chi qJ_\infty=\Phi(d_\infty,0)$ 的真实读数差为
$\bar\vartheta(\bar\upsilon d_\infty\Delta M^2)$，恰是已定单位乘
$\Delta$。同样 $e_\chi MJ_\infty$ 检测比例
$\bar\upsilon(0)s_0$。若用 P3，可用同一个原 $J_2$ 代替。

## 3. 两个裸输入各自的完整首位

沿 R1787，取
$$
 U_\pm=\Gamma_\pm-p\widetilde K_\diamond^{-1}
                      (\widetilde G_\pm+[\delta]\widetilde D_\pm)
                      \pmod {p^2},
$$
并写其标准常数除 $p$ 的剩余
$$
 t_\pm=\overline{g_{\pm,0}/p}
          -\bar K_\diamond^{-1}(G_{\pm,0}+\delta D_{\pm,0}).
$$
按 R1718 的真配对，这些是实际标准参考
$\mathfrak i g,\mathfrak i w$ 的完整裸读数除以公共单位
$\bar K_\diamond\bar d_\zeta\bar\upsilon(0)$。两输入模 $p$ 可从
whole 读出，但模 $p^2$ 都不能不带补项直接当作 whole。

若 (0) 成立，将
$U_\pm=p\widetilde t_\pm+\widetilde l_\pm M+p\widetilde d_\pm\omega_0$
在 $1,\omega_0,M$ 中相乘，常数及 $\omega_0$ 槽先整除 $p$，得到
$$
 \begin{aligned}
 t_+&=\bar A_0t_--\bar c\bar A_1l_-,\\
 \bar d_+-\bar A_0\bar d_-
       &=\bar A_1t_-+(\bar A_2-\bar u\bar A_1)l_- .
 \end{aligned}
$$
$x=Az$ 对常数与 $\omega_0$ 给同样的式子。用其 $s_0$ 倍相减及
(2)，即得
$$
       t_-=s_0B_1+\Delta/\bar A_1,\qquad
       t_+=s_0B_0+\bar A_0\Delta/\bar A_1,                        \tag{3}
$$
因而
$$
                   B_0t_--B_1t_+=-\bar c\,\bar z_1\Delta.        \tag{4}
$$
若原 fixed-$P$ 在本处可升，则两裸完整值被指定为
$s_0B_1,s_0B_0$，至少一个非零；若不可升，(4) 为实际非零行列式。
无论哪支，(1)、(3) 排除 $t_+=t_-=0$。R1849 的强制补项现在准确为
$k_{\rm corr}=\bar d_\zeta\bar\upsilon(0)s_0(B_0-\bar A_0B_1)$。

尚有第三个真实槽，不能从 (3) 中省略：
$$
 \overline{(\widetilde l_+-A_0\widetilde l_-)/p}
   =\bar A_2t_--\bar v\bar A_1l_--\bar c\bar A_1\bar d_- .
$$
它与前两槽一起才对本处 (0) 充要；其它整因子仍需同一个
$\delta$。所有 $G_\pm$ 保 R1807 的 GH 两整括号、临界与同号上尾；
R1809.(9a),(13) 保真前驱、相位及完整正 $p$ 补。

## 4. $ML_-=0$ 时余下两种实际周期

原 $z$ 在整个 $\mathcal R$ 为 $W$ 本原；R1814 本支用尽实际
$Y$，其它处的 $z\in pI_{\mathfrak l}\subset p\mathcal R_{\mathfrak l}$。
所以 $\bar z_1=0$ 时必须 $\bar z_2\ne0$。由
$\pi^5\mathcal O\subset pB$，余下恰 $v_K(z)=3,4$。

若 $v_K(z)=3$，则 $B_1$ 为单位、$B_0=\bar A_0B_1$，且
$x=Az$ 的 $\omega_0$ 槽给
$\bar x_2-\bar A_0\bar z_2=\bar A_1B_1\ne0$。不需先假其它障碍，
完整通过的常数槽已迫
$$
                  B_0t_--B_1t_+
                   =\bar c\bar A_1l_-B_1\ne0.                  \tag{5}
$$
令 $s'=l_-/\bar z_2$，则
$M\gamma_-=s'\bar z$，
$M\gamma_+-s'\bar x=\Delta'M^2$，
$\Delta'=-s'\bar A_1B_1\ne0$。所以 (5) 也等于
$-\bar c\bar z_2\Delta'$，同一个实际 $e_\chi qJ_\infty$ 检出该值。

此支可取真实整对
$(x^\sharp,z^\sharp)=(M/p)(x,z)\in B^2$；
其 $z^\sharp$ 恰二阶，与原对定义同一饱和图。乘表给
$$
 B_0^\sharp=-\bar c\,\bar x_2,\quad
 B_1^\sharp=-\bar c\,\bar z_2,\quad
                  \bar z_1^\sharp=B_1.
$$
若 $v_K(z)=4$，则 $B_0=B_1=0$，不能宣称 (4) 非零。这时取
$(x^\sharp,z^\sharp)=(x/M,z/M)\in\pi^2\mathcal O\subset B$；
其 $z^\sharp$ 也恰二阶。由
$p^2/M=-(M^2+puM+p^2v)/c$ 得
$$
 B_0^\sharp=\overline{x_1/p},\quad
 B_1^\sharp=\overline{z_1/p},\quad \bar z_1^\sharp=\bar z_2.
$$
两种 $\sharp$ 对都保同一 $A,U_\pm,t_\pm$ 和三个完整槽。
它们的 $\Delta^\sharp$ 是这个真整对的剩余关系，不冒称为未除回的原 fixed-$P$ 障碍。

## 5. 原 $H_v$、四个物理源和一个完整局部 whole 基

按 R1672/1674，$v_H=xe+qze$，
$$
 H_v=L\jmath v_H=qs_xe-\widetilde z e,\qquad
 \widetilde z-b_1=Ms_z,\quad x-b_0=Ms_x.
$$
两次整除均在原完整 even 环。标准常数的差在 $p^2W$，
所以
$\bar s_x=\bar x_1+\bar x_2M\bmod M^2$、
$\bar s_z=\bar z_1+\bar z_2M\bmod M^2$。
$b_1\in pW$ 使 $\bar H_v$ 的局部图坐标为
$\Phi(-\bar s_z,\bar s_x)$。其它处 $\bar z=0$、$M$ 可逆且
$\gamma_-=0$，对 $f$ 不贡献。乘积
$-\gamma_+\bar s_z+\gamma_-\bar s_x$ 的 $M$ 槽由首根相消，只留
socle。

令 $\beta=\eta/p^2$。原
$$
 r_h=(\beta/c)(M^2+puM+p^2v),\qquad \bar\vartheta(r_h)=1
$$
给 $\bar\vartheta(M^2)=\bar c/\bar\beta$。于是无须先假 (0)，已经有原指定第三输入的实值
$$
 \boxed{\quad
 \bar\beta f(\mathfrak iH_v)
  =\bar d_\zeta\bar\upsilon(0)\bar c
    \{\bar z_1(\bar g_{+,2}-\bar A_0\bar g_{-,2})
             -l_-(\bar x_2-\bar A_0\bar z_2)\}.
 \quad}                                                         \tag{6}
$$
$v_K(z)=2$ 时为
$\bar d_\zeta\bar\upsilon(0)\bar c\bar z_1\Delta$；
$v_K(z)=3$ 时为 $B_1k_{\rm corr}\ne0$；
$v_K(z)=4$ 时恰零。
前两支 $l=1$，原实际
$j_C=p^{-1}\Phi\mu(r_h)$ 的完整行因此准确为
$$
 (N_{y_0}+\delta D)(\overline{\mathfrak i j_C})
  =\bar K_\diamond\bar d_\zeta\bar\upsilon(0)(B_1t_+-B_0t_-)
                      -\bar K_\diamond\bar\beta f(\mathfrak iH_v).
$$
最后这一原第三向量正是只用裸两端会漏掉的首 $p$ 项。

继续取 R1674 的具名向量
$$
 g_2=L^2g,\quad w_2=L^3g,\quad
 c_h=\mathscr B(w,w),\quad Mr_2=r_h-c_h.
$$
完整标准 even 提升的 CM 值给 $c_h\equiv0\pmod {p^2}$，
故 $\bar r_2=(\bar\beta/\bar c)M\bmod M^2$；
其它分量 $r_h,r_2\in p^2\mathcal R_{\mathfrak l}$。
在指定根，两个实际原物理源的值准确为
$$
 f(\mathfrak iw_2)=-\bar d_\zeta\bar\upsilon(0)l_-\ne0,\qquad
 f(\mathfrak ig_2)=\bar A_0 f(\mathfrak iw_2).                    \tag{7}
$$
R1674.(5) 通过同一个 $\Pi_\infty,\mathcal W,S_e$ 给这些确定源；
若用 P3，始终是同一 $D(r),\chi$。原
$b_2=\mathscr B(g_2,v_H),b_3=\mathscr B(w_2,v_H)$ 还满足
$b_2\equiv x_1,b_3\equiv z_1\pmod {p^2}$。
$v_K(z)=2$ 时，原 R1674 的分离子式现已严格确定为单位：
$$
 B_0\bar b_3-B_1\bar b_2
       =-\bar c\bar A_1\bar z_1^2\ne0.
$$

令 $j_0=\Phi\mu(1)$、$j_C=p^{-l}\Phi\mu(r_h)$、
$j_2=\Phi\mu(r_2)$。在 $v_K(z)=2,3,4$ 三支，分别取
$(l,\epsilon)=(1,0),(1,1),(2,1)$。则
$$
                   \mathfrak i e_\chi(j_0,j_C,j_2/p^\epsilon)
$$
是整个实际局部 whole 的一个 $W$ 基。其第一参数分别为
$z,p^{-l}r_hz,p^{-\epsilon}r_2z$，赋值恰为 $2,3,4$ 的一次排列，
因而张满 R1849 的参数格 $\pi^2\mathcal O$。
$\epsilon=1$ 时，该除法在完整原输入也整：本处两臂均在
$\pi^5\mathcal O\subset pB$，其余分量已有 $p^2$，
再用 whole 饱和性。第三完整槽由这组原已命名的真基支付，
不允许省去。

## 6. 只用原前八个读数指定两条完整裸行

统一记
$$
 F_j=f(\mathfrak iL^jg),\qquad b_j=\mathscr B(L^jg,v_H),
                  \qquad0\le j\le7.
$$
$L$ 严格取 R1674 的规范逆；$F_0=F_1=0$ 只指首层未除值。
由 (7)，
$$
                         \alpha=F_2/F_3=\bar A_0,\qquad F_3\ne0.
$$
令 $g_4=L^4g,w_4=L^5g$，
$c_2=\mathscr B(g,L^4g)=\chi(\widetilde r_2)$，$Mr_4=r_2-c_2$。
$c_2\in pW$，$\bar r_4(0)=\bar\beta/\bar c$，且其它分量
$\bar r_4=0$。因为
$g_4=\Phi(r_4,0)+c_2e,w_4=\Phi(0,r_4)$，首根在 socle 给
$$
 F_4-\alpha F_5
       =-\bar d_\zeta\bar\upsilon(0)
                       (\bar g_{+,2}-\alpha\bar g_{-,2}).       \tag{8}
$$
该组合不含漏掉的一阶 Gram 项；$F_4,F_5$ 可在同一
R1674.(4) 物理中心继续两次读取。

规范逆的整恒等
$qL(j)=j-\mathscr B(g,j)e,\ \ell(Lj)=0$ 与自伴性给
$$
 \begin{aligned}
 x&=b_0+b_2M+b_4M^2+b_6M^3+M^4u_x,\\
 z&=b_1+b_3M+b_5M^2+b_7M^3+M^4u_z,\qquad u_x,u_z\in B.
 \end{aligned}
$$
特别 $\bar b_4=\bar x_2,\bar b_5=\bar z_2$，而 (6) 化为完全具名式
$$
 \boxed{\quad
 \bar\beta f(\mathfrak iH_v)
    =\bar c\{F_3(\bar b_4-\alpha\bar b_5)
                   -\bar b_3(F_4-\alpha F_5)\}.
 \quad}                                                         \tag{9}
$$
$v_K(z)=3$ 迫 $\bar b_4F_3-\bar b_5F_2\ne0$；
$v_K(z)=4$ 的同一个指定子式恰零。

在三支依次取
$(x',z')=(x,z),(M/p)(x,z),(x/M,z/M)$，定义
$$
 Z=\bar z'_1,\quad U=\bar x'_2-\alpha\bar z'_2,\quad
 C_0=\overline{x'_0/p},\quad C_1=\overline{z'_0/p}.
$$
$Z$ 和 $C_0-\alpha C_1$ 都为单位。下表全部取剩余，所有分母在对应分支逐个整：

| $v_K(z)$ | $Z$ | $U$ | $C_0$ | $C_1$ |
|---|---|---|---|---|
| $2$ | $b_3$ | $b_4-\alpha b_5$ | $b_0/p$ | $b_1/p$ |
| $3$ | $b_1/p$ | $(b_2-\alpha b_3)/p-u(b_4-\alpha b_5)$ | $-cb_4$ | $-cb_5$ |
| $4$ | $b_5$ | $b_6-\alpha b_7-(b_0-\alpha b_1)/(cp^2)$ | $b_2/p$ | $b_3/p$ |

末行必须保留
$b_0/M=-(b_0/(p^2c))(M^2+puM+p^2v)$ 及 $b_1$ 的同式。
分子中 $\alpha$ 可用任一 $W$ 提升，因为与其相乘的 $b_j$
在该分支已具有所需的 $p$ 整除。

记 $H_*=F_3U-Z(F_4-\alpha F_5)$，此符号只在本条使用。
两实际标准裸行定义为
$$
 \mathcal T_g^\circ
    =-\bar K_\diamond J_g^\circ+
       G_\star(\mathscr S\overline{\mathfrak ig})
                     +\delta D(\overline{\mathfrak ig}),
$$
$\mathcal T_w^\circ$ 同式。由 (2)、(3)、(7)、(8) 和
$C_0-\alpha C_1=-\bar c\bar A_1Z$，完整通过必有
$$
 \boxed{\begin{aligned}
 \mathcal T_w^\circ/\bar K_\diamond
     &=-F_3C_1/Z-\frac{\bar c\,H_*}{C_0-\alpha C_1},\\
 \mathcal T_g^\circ/\bar K_\diamond
     &=-F_3C_0/Z-\frac{\alpha\bar c\,H_*}{C_0-\alpha C_1}.
 \end{aligned}}                                                \tag{10}
$$
两个共同物理尺度已经由实际 $F_3,F_4-\alpha F_5$ 支付。
右边只读原点与同一原 $L$ 链，不含自由 $\Delta$ 或任取的统一元系数。
左边必须取 R1693/1699 的真模 $p^2$ theta、ray、全部 GH 与同一个
$\delta$，不能由首层 $F_0=F_1=0$ 删除其首 $p$ 值。
§3 的第三槽和其它实际局部因子仍须验证。

(7)、(9) 已给真正指定源的单位或零值；(10) 将全部三种浅三次周期分支的两个完整裸行锁到具名目标。尚未证明这些目标与左边实际值必有不合。后继直接计算第三真 whole 与原良/惰返回的全部读数，不把未补 pure 的非零当作 whole 矛盾。

来源：[R1269](R1269-original-integral-CM-congruence-and-terminal-periods.md)、
[R1672](R1672-original-saturated-CM-test-affine-mother-and-nonzero-Abel-polynomial.md) (1–4),(10)、
[R1674](R1674-original-second-whole-test-normalized-Cartier-inverse-and-four-physical-sources.md) (1–5),(7–8)、
[R1718](R1718-original-period-Smith-lengths-and-exact-whole-CM-socles.md)、
[R1787](R1787-original-full-even-Abel-multipliers-and-seven-isogeny-separation.md)、
[R1796](R1796-original-third-kind-lift-and-complete-period-Bockstein-at-the-common-root.md) (13–14)、
[R1814](R1814-original-low-Hecke-eigenfield-integral-splitting-and-gluing.md)、
[R1829](R1829-original-CM-monogenic-low-field-exclusion-and-calibrated-Abel-tests.md)、
[R1849](R1849-original-shallow-cubic-CM-forced-supplement-and-complete-row.md)。
