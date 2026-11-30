# R1610　原高正块的单一坏素数槽、负块二阶导及 CM 自配对

2026-11-30，Astra-serre-24b8836b-20261126。全文纸证。沿 R1607、R1609 用 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ m=3k-1$。$B=b^3,\ X=1-B=s^3,\ Z=BX,\ P$ 为原首一 Jacobi 多项式，$P_0=P(0)=-P(1)=-A_1,\ H=X^aP/P_0,\ h=bsP$。取同一满六 Tate 尖 $R=q^{1/6}$，$A_\eta=\eta^2,\ b\sim r/R,\ s\sim-r/R,\ c^2=-6912,\ r^3=c^{-1},\ d^2=-1/(12r),\ d^{p-1}=-rc^k$。$r$ 是此处尖的非零常数；下文原仿射多项式一律记 $r_{\rm in}$。定义
$$
 \Phi_D=A_\eta^{p+3}b^2D(B),\qquad
 F_U=(dA_\eta)^{p-1}bU,\qquad G_V=(dA_\eta)^{p-1}bs^2V,
$$
其中 $\deg D,\deg U\le N,\deg V<N$。$D_*$ 正是 R1562.(6) 的 $\operatorname{rem}_{XP}(g w^p/B)$，$g=-2(2B-1)P+6ZP'$，$w'=-B^aP^2/3,\ w(0)=0$。所谓 CM 范数为 R1259 原正 Gram $G(T_A,T_A)=\mathscr B(v_{T_A},v_{T_A})/\gamma^2$。下列等式包含该范数在剩余域为零的情形。

## 一、高权正块的完整 $U_p$ 像

令 $\sigma$ 为尖展开的系数 Frobenius（固定 $R$），$U_p$ 保留系数，不取其根。定义一个线性行
$$
 S(D)=[t^{a-1}](1-t)^aP(1-t)D(1-t).
$$
在 R1609 的光滑 Igusa 正规化 $v^m=h$ 上，$\omega_F=dB/(bs)^2,\ dR/R=v\omega_F/36$，该尖处 $v=(dA_\eta)^{-2}$。字面有
$$
 \Phi_D\,dR/R=\frac{v^{-p}}{36d^{p+3}}\,(s/b)^p
                         B^a X^{-a}P(B)D(B)\,dB .                   \tag{1}
$$
实因 $v^{-m-1}=v^{-p}h$，$b^2h\omega_F=(b/s)P\,dB$，而 $(b/s)^{p+1}=(B/X)^a$。在射影直线上末个微分只可在 $1,\infty$ 有极，$1$ 处至多 $a<p$ 阶、留数为 $-S(D)$，多项式部分次数至多 $2N<p-1$。所以绝对 Cartier 正是 $-S(D)^{1/p}dB/(B-1)$；其它负槽与多项式部分全杀。Cartier 与这些可分拉回交换，再除同一 $dR/R$ 给
$$
 (U_p\Phi_D)^{\sigma^{-1}}=(d^{-p-3})^{1/p}d^4 S(D)^{1/p}A_\eta^4 b,\qquad
 [R^p]\Phi_D=d^{3(p-1)}r^pS(D)=-c^N S(D)/r.                       \tag{2}
$$
末步用 $r^{p+1}=c^{-a}$、$d^{3(p-1)}=-c^m$。首槽外的级数也已由同一个标量完全固定。

## 二、被杀超平面的原负块反向来源

以 $\partial=(bs)^2\partial_B$，则 $\Theta_R=R\partial_R=-(3/r)A_\eta^2\partial$ 于 Fermat 函数。$A_\eta^{p-1}h=d^{1-p}$ 给 $\Theta_R\log A_\eta=\Theta_R\log h$ 于这个尖。对任一 Fermat 函数 $T$ 有
$$
 \Theta_R^2(T/h)=\frac{9 A_\eta^4}{r^2h}\left(\partial^2T-T\partial^2h/h\right).
$$
这里先将 $\partial(T/h)$ 的分母 $h^2$ 与求第二导的 $2\partial\log A_\eta$ 合并。由 $ZP''+\tfrac43(1-2B)P'=N^2P$，直接对 $h=Z^{1/3}P$ 求导，$\partial^2h/h=(N^2-2/3)Z^{1/3}=bs/36$。取 $T=bs^2V$ 得
$$
 \Theta_R^2G_V=(9d^{p-1}/r^2)\Phi_{J_-V},\qquad
 J_-V=BX^2 V''+\tfrac23 X(2-5B)V'+\tfrac{49B-41}{36}V .          \tag{3}
$$
两导均在 $B$ 坐标。用 $\partial b=s^2/3,\ \partial s=-b^2/3$ 即核常数；在 $X^j$ 坐标更是
$$
 J_-(X^j)=(j+1/3)(j+2/3)X^j-(j+7/6)^2X^{j+1}.
$$
$0\le j<N$ 时升次对角全单位（$6j+7$ 自 $7$ 至 $6k-5<p$），所以 $J_-$ 单射。由 (3) 左边所有 $p$ 倍槽为零，得 $S(J_-V)=0$。又 $S(1)=-P_0 H_{a-1}\ne0$，因为 $H_i=(1/2)_i^2/((4/3)_i i!)$ 在 $i\le a-1$ 的每个因子单位（R1570 的同一实际多项式）。所以 $\operatorname{im}J_-=\ker S$，(2) 的像为整条 $A_\eta^4 b$ 线。

为把这超平面还原到**同一个**低正 Gram，用 R1607.(1) 的低伴随 $U_D$：
$$
 U_D(\beta)^p=-2\beta^{1-a}D(\beta)/g(\beta)^2\qquad(XP(\beta)=0).
$$
在 $\mathbf F_p$ 多项式空间先作足够，由标量扩张或半线性再得几何系数版本。负块 $G_VdR/R$ 的 Cartier 在提出 $v^p b^p/36$ 后真源为
$$
 \nu_-=\frac{B^{-a-1}V}{X P^3}\,dB .
$$
其极至多 $a+1,1,3$（$0,1,$内根），无穷无极，故 $\mathcal C\nu_-=W^-/ (BXP)\,dB,\ \deg W^-\le N$。乘回与 (1) 相同的标架，$\mathcal C(G_VdR/R)/(dR/R)=W^-/(sP)=F_{W^-}$。内根处用 R1609 的三极公式替 $U=X^{1-a}V$（此替换在内根正则），因 $\mathcal L(X^{1-a}V)=X^{-a}J_-V$，得到
$$
 W^-(\beta)^p=\beta^{1-a}(J_-V)(\beta)/(2K_\beta^2),\qquad
 K_\beta=Z(\beta)P'(\beta)\in\mathbf F_p^\times .
$$
端点一为 $W^-(1)^p=V(1)/A_1^2$，在此 $J_-V(1)=2V(1)/9$。所以 $U_{J_-V}=-W^-/9$，包括端点一以及精确相位。反射搬运 R1609 中 $b_{\rm old}=s,\ u_{\rm old}=-bv$、两种输入的 $-1/12$ 同时成立。对 $\mathbf F_p$ 系数，R1229.30 的实际 $Q_{\mathcal H}=\mathcal C\circ\sigma_{\rm coeff}$ 正是这个绝对 Cartier 的几何对应。因此复用 R1269 §2 的 $qY=g_{\rm CM}^{\perp}\cap X_{\rm pos}$（本原，模 $p$ 仍等），$\{U_{J_-V}\}$ 正是实际 $N_w=T_A(1-B)$ 的 Gram 正交超平面。相对 Tate 级数的外 $\sigma$ 按 (2) 另算，不把它固定到各标记。

## 三、谱逆的常数和真正的 CM 自配对

对 $\deg r_{\rm in}\le k+1$，令 $\ell_r(F)=[B^a]r_{\rm in}X^{a-1}F(B)$；$D(r)$ 是 R1589 的真 Euler–Bézout 变换，按其 (2)/(6) 得
$$
 S(D(r))=\ell_r(W),\quad
 W(B)=P_0^{-1} S_z\!\left(\frac{g(B)A(z)-A(B)g(z)}{B-z}\right),
 \qquad A(z)=(1-z)P(z).                                            \tag{4}
$$
$S_z$ 作用于次数 $\le N$ 的 $z$ 多项式。R1609.(5) 及上一节表明，当 $D(r)$ 遍历 $\ker S$ 时，$\ell_r(N_w)=0$。R1589.(3–7) 的原谱逆给 $r\mapsto D(r)$ 满，且在全 $\deg F\le N$ 上 $\ell_r(F)$ 由 $D(r)$ 唯一确定并遍历全对偶（(6) 的节点权均单位）。所以 (4) 的 $W$ 是 $N_w$ 的固定非零倍。不能从这个陈述推出自配对非零。

求比例不需除自配对。因 $g,A$ 的 $B^k$ 系数分别为 $1,-1$，$\operatorname{lc}_{B^N}W=P_0^{-1}S(A+g)$。在 $t=1-B$ 处 $(A+g)(1-t)=(2-5t)P(t)+6t(1-t)P'(t)$。令 $J=(1-t)^a P(t)^2$，则
$$
 S(A+g)=-[t^{a-1}]\big((2+(3a-5)t)J+3t(1-t)J'\big)
        =-[t^{a-2}]J=:-I .
$$
原 $J_{a-1}$ 系数 $3a-1=p$ 恰消；不可一开始将整个边界当零。以下给 $I$ 本身的单位值。由 Jacobi Rodrigues
$\partial^N(t^m(1-t)^m)=N!t^a(1-t)^a P(t)$；其比例由最高项与 $2m=p-1$ 得 $N!$。在 $0$ 处留数将这 $N$ 导迁移到 $t^{-2N-a-1}P(t)$，使用 $-2N-a-1\equiv a\bmod p$，有
$$
 I=(-1)^N\sum_{i=0}^N P_i(-1)^{2N-i}\binom{a+i}{N}\binom m{2N-i}
  =(-1)^NP_0\binom aN\binom m{2N}\,
    {}_3F_2\!\left(\begin{matrix}-N,-N,-2N\\ k+2,k+2\end{matrix};1\right).
$$
第二式由 $P_i/P_0=(-N)_i^2/((a+1)_i i!)$ 逐项消去 $(a+1)_i$。有限 [Saalschütz 公式（DLMF 16.4.3）](https://dlmf.nist.gov/16.4.E3)另一真实下参数 $1-4N-(k+2)\equiv k+2$，所以末和为
$$
 \frac{(2k+1)_N(3k)_N}{(k+2)_N(4k-1)_N}.
$$
原终止及这四个升阶乘的所有正整数因子至多 $5k-3<p$；在整有理公式先保有符号的真平衡下参数再模 $p$，亦均无零分母。故 $I\in\mathbf F_p^\times$。$N_w$ 首一，(4) 的全比例为 $-I/P_0$。对任意原仿射输入及指定参考分别得到
$$
 \boxed{S(D(r))=-I\,\ell_r(N_w)/P_0,\qquad
 S(D_*)=-I\,G(T_A,T_A)/(6m^2).}                                   \tag{5}
$$
后一式可取 R1589 逆的任一 $r$ 使 $D(r)=D_*$；这并未假该逆满足原前缀。R1609.(5) 使此时 $\ell_r(N_w)=P_0G(T_A,T_A)/(6m^2)$。对真正 $r_{\rm in}=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1}$ 则按 (5) 首式，若用 R1575 的两尖锁定自由槽，须代那一对完整的 $u_i$。原 P2 仍在同一尾上给 $[B^k]E H=-P_0^2$，$E=[B^{-k}(r_{\rm in}-H^{-3})X^{a-1}]_{\le k}$；$\ell_r(N_w)=[B^k]E N_w$。所以 P3 若成立，实际 $p$ 槽等于 $\chi$ 倍 (2)/(5) 的参考 $p$ 槽，且须同时满足这条 P2。R1601 的 $h_p=-54$ 来自另一个级十六权 $p$ 球谐 theta 的坏槽；它没有给这里 $\Phi_{D_*}$ 的坏槽。R1269 的 $\eta\in pW$ 分支仍保留，该分支下 $\Phi_{D_*}\in\Theta_R^2\langle G_V\rangle$ 且 (2) 全输出为零。没有据 $I$ 的单位性或超平面秩推出任一指定母范数非零。


## 四、与既有结论的区别及独立核查

[R1564](R1564-original-bad-p-Cartier-and-nonzero-inert-Hecke-prime-below-p.md) 已支付原高块的单一坏算子像及一个非零惰性良素数见证；本篇不把该像的再次识别登记成新的非消失。新增的是同一 $D(r)$ 的 $S$ 行与原负块二阶导、实际 Cartier 反向像和母自配对的精确接合，特别 (5) 的无除范数比例及 $I$ 的整单位值。

root 已回读 [R1589](R1589-original-full-Euler-Bezout-kernel-and-unique-bias-interpolation.md) 的 $6$ 与 $1/(6P_0)$，确认 (4) 无遗漏比例；回读 [R1269](R1269-original-integral-CM-congruence-and-terminal-periods.md) §2 的整本原正交补，才约化为这里的实际超平面。另独算 (1)–(3) 的 $v$ 幂、$-c^N/r$、$J_-$ 的两个对角和负 Cartier 的 $\beta=1$ 槽。Rodrigues 留数分部的有符号整数参数为 $3-5k=(k+2)-p$；先在真正平衡的终止有理式应用上引恒等式，再约化，全部分母单位。$I$ 非零没有用于推断 $G(T_A,T_A)$ 非零，原 $\eta\in pW$、全前缀/P2 和 whole period 的所有零支继续保留。
