# R1523　实际商首 $p$ 位的导数、全标记 Cartier 行与二次像

2026-11-30。会话 Astra-serre-24b8836b-20261126，o1_theta_resume。**已证明（实际首 $p$ 函数的全导数及两次 Cartier 像）**。全文纸证。

设 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ n=a-1$。沿用 R1500、R1513、R1517、R1519、R1521 的同一输入。令 $B=(V+v)/(2v),\ X=1-B,\ E_0:V^2=U^3+v^2,\ U^3=\gamma^3 BX,\ \gamma^3=-4v^2,\ \kappa=\gamma/(2v)$，故 $\kappa^2\gamma=-1$。在剩余域 $\gamma^p=\gamma,\ \kappa^p=-\kappa$。$D=d/\omega,\ \omega=dU/(2V)=2v\,dB/(3U^2)$。原首一 Jacobi 为 $P$，$P_0=P(0)=-P(1)=-A_1,\ \mathfrak h=UP/\gamma$。原 $T=T_A/P,\ Z=T_Z/P=I_0-R_c/P,\ w(0)=0,\ \partial_Xw=-X^aP(1-X)^2/3,\ Z_{\rm can}=-\kappa X^aT_A/\mathfrak h,\ DZ_{\rm can}=w/\mathfrak h^2$。每个内部 $\beta$ 是 $P$ 的简单根，属于 $\mathbf F_{p^2}$，写 $K_\beta=\beta X_\beta P'(\beta)$。$K_\beta^2\in\mathbf F_p^\times,\ w(X_\beta)=-3X_\beta^aK_\beta T_A(\beta),\ w(1)=-P_0T_A(0)$。

取原 P2 代表 $M=E+(BX/a)E'$，$\deg E\le n,\ E(1)=1,\ J_M=M/X^a$。原候选另有 R1500 的固定前缀及 $\ P\mid[B^{-a}M]_{X\le a}$；以下不改变这些条件。原完整 P3 是
$$
                  M\equiv\chi X^a w(X)^p\bmod BP,\qquad
                  \chi=\Lambda/A_1^2\in\mathbf F_p^\times .
$$
$Y=E/(\kappa B^nU),\ H_Y=\gamma^2X^a/(B^nU^2),\ DY=H_YJ_M$。对实际商及任一指定整多项式提升 $\widetilde E$，$y_1$ 是 R1521.2 的同一函数。保留 $P_0,A_1,\kappa,\gamma$ 规范。

## 一、实际基 Jacobian 的一次导数

令用以定义 $y_1$ 的 sharp 靶为 $U_t^\sharp=\varrho^{-4}U_t,\ V_t^\sharp=\epsilon V_t$，其中 $\epsilon=\rho^6,\ \varrho=[\rho],\ \rho^{12}=1$。实际未改 frame 的基 Jacobian 为 $\lambda_{\rm isog}^2/p$（R1491），ordinary 上 $\overline{\lambda_{\rm isog}/p}=\rho^{-1}/\mathfrak h$（R1498）。故 sharp 靶的基微分乘子还须乘 $\varrho^{-4}/\epsilon$，其商 $p$ 的约化准确为
$$
      \rho^{-4}\epsilon^{-1}(\rho^{-1}/\mathfrak h)^2
                         =\mathfrak h^{-2}.
$$
在 $(\bar B_t^\sharp,\bar U_t^\sharp)=(B^p,U^p)$ 上，$(DY)_t=\gamma^2 M^p/(B^{np}U^{2p})=(DY_s)^p$。此处 $D$ 和函数各自使用所属曲线的同一 frame。对 $(\widetilde Y_t^\sharp+\widetilde Y_s^p)/p$ 微分，第二项必给 $Y^{p-1}DY$。在稠密 ordinary 图所得等式延至整个函数域：
$$
 \boxed{\quad D(y_1/H_Y^p-\chi Z_{\rm can})
    ={J_M^p-\chi w\over\mathfrak h^2}
           +{Y^{p-1}DY\over H_Y^p}.\quad}                       \tag{1}
$$
换 $\widetilde E$ 时的 $p$ 次差对导数贡献零。若 P3 成立，每个内部 SS 处第一分子的常项为零，$w'$ 含 $P^2$，所以分子至少三重，除 $\mathfrak h^2$ 后仍至少一重；实际正则化后的一阶值由 (1) 末项保全。整函数 (1) 的原函数在 $Q,O$ 还带 R1521 所列的极。$v$ 或 $\kappa$ 的 $p$ 相位不应移入源侧的 $Y^{p-1}DY$。

## 二、一次 Cartier 的整个 $B$ 线

以下把相对 Cartier 的靶坐标 $B'$ 简写为 $B$。系数域保持不变，几何点 $\beta$ 的对数主部送到 $\beta^p$；有理函数 $f\in\mathbf F_p(B)$ 的 $p$ 次因子提出后为 $f(B')$。坐标线上 $\mathcal C_{\!B}(\sum_j c_j B^j dB)=\sum_i c_{p(i+1)-1}(B')^i dB'$。因下式已下降成 $B$ 线微分，不需要对椭圆的 $v,\kappa$ 做未说明的半线性识别。

令 $G=(BX)^n,\ J(B)=\int_0^B G(t)dt,\ J(1)=\beta_0=(n!)^2/(2n+1)!,\ I_0=\beta_0/2$。$\deg J=2a-1<p$。令
$$
 \mathscr J_E(B)dB=E(B)\,\mathcal C_{\!B}(J\,d\log E),\quad
 N_\mu(B)={2I_0 B-Z(B)\over3BX},\qquad
 N_T(B)dB=\mathcal C_{\!B}(X^nT(B)dB/B).
$$
$E(1)=1$ 使 $d\log E$ 总有定义；常数 $E$ 时取零。则
$$
 \boxed{\quad
 \mathcal C_{\!B}[-3\gamma(y_1/H_Y^p-\chi Z_{\rm can})\omega]
 =\{X^{-a}(\mathscr J_E-\beta_0 B E')
                     +J_M N_\mu-\chi N_T\}\,dB.\quad}           \tag{2}
$$
$\mathscr J_E$ 是次数 $\le n-1$ 的多项式。这一整像与 $\widetilde E$ 的选择无关。

证。R1521.3 及 $U^{p-2}=\gamma^{-1}(BX)^n$ 给方括号中的原微分恰为
$$
 \{GX^{-ap}[R_E-c_\gamma E^p+(BE')^p C_p+2\epsilon M^p\mu]
                           -\chi X^n T/B\}\,dB.                 \tag{3}
$$
其中 $R_E=(\widetilde E(B^p)+\kappa^{1-p}\widetilde E(B)^p)/p\bmod p,\ C_p=(1-B^p-X^p)/p\bmod p$。先处理 $R_E$，不可在除 $p$ 前任意拆约。取普通整有理提升 $G,J$，有 $J'=G$ 且所有分母为 $p$ 单位。对 $L\ge1$，$G\widetilde E(B^p)$ 没有 $pL-1$ 槽，因为 $\deg G<p-1$。利用
$$
 (J\widetilde E^p)'=G\widetilde E^p+
                  pJ\widetilde E^{p-1}\widetilde E'
$$
知 $[B^{pL-1}]G\widetilde E^p/p\bmod p=-[B^{pL-1}]J E^{p-1}E'$；确实 $L[B^{pL}]J\widetilde E^p\bmod p=0$，因 $J(0)=0,\deg J<p$。以 $\kappa^{1-p}\equiv-1$ 合并即得 $\mathcal C_{\!B}(GR_E\,dB)=E\mathcal C_{\!B}(Jd\log E)$。$\mathcal C_{\!B}(GdB)=0$，故 $c_\gamma E^p$ 项在这一步消失。对 $1\le i<p,\ [B^i]C_p=1/i$，而 $\deg(GC_p)<2p-1$。唯一可能的 $p-1$ 槽为 $-\sum_j G_j/(j+1)=-\beta_0$，给 (2) 的 $BE'$ 项。$Jd\log E$ 的有限极至多简单，位于 $E$ 的根 $\alpha$，留数为重数乘 $J(\alpha)$。其多项式部分次数小于 $p-1$。一次 Cartier 只保这些简单极，并把位置送到 $\alpha^p$，仍属同一个 $E$ 的根集，因此乘 $E(B')$ 全部消极且次数至多 $\deg E-1$。这些 $\alpha$ 不需在 $\mathbf F_{p^2}$。

再以 R1498 $6\epsilon\mu=R_c/(P(BX)^a)+E_a$ 和 R1521 两端槽，$2\epsilon G\mu\,dB$ 在 $0,1$ 各有留数 $-P_0^{-2}$，在内部 $\beta$ 有留数 $-1/(3K_\beta^2)$，且有限处无更高极。其在无穷的多项式部分次数 $\le2n-1<p-1$，因为 $R_c/P$ 有界、$E_a=O(B^{-1})$。Frobenius 置换全根而上述留数均固定。$N_\mu dB$ 正有这些留数并在无穷为真分式：用 $Z(\beta)$ 的主部来自 $T_Z(\beta)=1/K_\beta$，两端 $Z(0)=3/P_0^2,\ Z(1)=2I_0-3/P_0^2$。这证 $\mathcal C_{\!B}(2\epsilon G\mu\,dB)=N_\mu dB$。同理，$N_T$ 为严格真分式，仅在 0 及内部可能有极，其相应留数为 $-w(1)/P_0^2$ 及 $-w(X_\beta)^p/(3K_\beta^2)$，因为内部各点须经真实的 Frobenius 置换；其原多项式部分次数 $\le n-1$。合并证 (2)。

## 三、两端以及二次 Cartier

在 (2) 的内部和额外 $B=0$ 的简单极相消，恰好等价于原 P3，未除以各处的 $w$ 或 $M$。在 $B=1$，$M(1)=1$，(2) 中 $J_MN_\mu$ 的 $X^{-a-1}$ 函数系数为 $1/P_0^2$。其余项至多 $a$ 阶，故该最高极不能消。令 $e_n=[B^n]E,\ J_\infty=J_M(\infty)=-(n/a)e_n$（$a$ 偶）。保留 $J_\infty$ 是必要的；它不由 $\deg E\le n$ 自动消失。无穷处 $N_\mu$ 的 $B^{-1}$ 系数为 $-2I_0/3$，与 $X^{-a}(-\beta_0 B E')$ 合并准确给
$$
       -\beta_0 n e_n-(2I_0/3)J_\infty=0
$$
因为 $2I_0=\beta_0,\ 3a=p+1$。$\mathscr J_E X^{-a}=O(B^{-2})$。这使真实 $y_1/H_Y^p$ 部分在该端的简单槽恒为零。

设 $r_T=[B^0]_\infty X^nT(B)$，等价于 $X^nT(B)/B$ 的无穷 $B^{-1}$ 函数系数。$N_T$ 的相同系数即 $r_T$，因为它是所有有限简单留数之和，Frobenius 只将其重排并且整体属于 $\mathbf F_p$。于是**若 P3 成立**，(2) 是只有 $B=1$ 有有限极的严格真分式乘 $dB$，极阶 $a+1<p$，它的简单部分全部由 $-\chi r_T$ 确定。再施一次 Cartier 得
$$
 \boxed{\qquad
 \mathcal C_{\!B}^2[-3\gamma(y_1/H_Y^p-\chi Z_{\rm can})\omega]
                  =-\chi r_T\,{dB\over B-1}.\qquad}             \tag{4}
$$
式 (4) 未声称 $r_T\ne0$；一次像的 $a+1$ 阶单位与二次像的对数系数处于不同的槽。原共同零及整个 $I/pI$ 问题仍开。

**来源。** R1244、R1491、R1495、R1498、R1500、R1513、R1517、R1519、R1521。本文只用纸面有限系数、原实际商及原归一。


## 相位、整除与端点的范围

实际 Jacobian 的 $\varrho^{-4}/\epsilon$ 因子与 Hodge 的 $\rho^{-2}$ 合成一，故式 (1) 使用同一 sharp 靶；源的 $Y^{p-1}DY$ 不被省略。式 (2) 的 $R_E$ 项先在整系数中取共同分子并除 $p$，其 $G\widetilde E^p/p$ 指定系数通过 $J(0)=0$、$\deg J<p$ 的微分式读取，未把两项分别作不存在的模 $p$ 商。$E$ 的根可有任意剩余次数；只有原 Jacobi 节点使用已证的 $\mathbf F_{p^2}$ 性质。最后保留 $J_\infty=-(n/a)e_n$ 才得到无穷简单槽的真实抵消；一次像的高阶单位不蕴含 $r_T$ 非零，也没有给整个原 $I/pI$ 的所需非零类。
