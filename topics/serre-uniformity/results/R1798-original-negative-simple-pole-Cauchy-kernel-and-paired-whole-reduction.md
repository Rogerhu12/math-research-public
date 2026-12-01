# R1798　真实负单极的二次高度源、原 Hodge 卷积消去与 whole 上的成对读数

可信度：已证明（以下明确前提内）。主问题尚未解决。

2026-12-01，Astra-serre-24b8836b-20261126。保持 R1546、1559、1611、1660、1673、1681、1794、1796 的同一物理图。写 $p=6k-1\equiv11\bmod12,\ a=2k,\ m=3k-1,\ n=k-1,\ B=b^3,\ r=1-B,\ A=bP(B),\ h=r^kA,\ E=\overline{\mathscr D\mathcal A/p},\ M=b^2A-rA'$。设 $T=b^2R(B),\deg R\le n-1,\ S=\mathscr DT$ 为真实负源；$\mathscr D=r\partial_b^2-4b^2\partial_b-9b/4$。除标 $\partial_B$ 处外所有导数都以 $b$ 为变量。本篇先在每个实际 $A(s)=0$ 消去 SP.14 的全低 Hodge 卷积，再分开一个唯一使用内 SS 的 $\partial_B\mathcal V_p$ 的对角行；对任意两个实际输入，此对角项在相应交叉乘积中严格消失。最后把反射消元施于原整 whole 的同一 $N_y$。

## 1　每个节点上的完整第 $p$ 槽

令 $v=\mathcal V_p(b^3),\ V=r^{k(p-1)}v$，分别为 R1611.(11) 的 good 与 $b$ 短框二次高度系数。沿用 R1660.SP.8–15 的 $\mathcal B_s(t),B_1,\vartheta,W,\tau,L(t),K_s=m/\tau$。设
$$
 d=A'(s),\quad h'_s=r_s^kd,\quad c_s=h'_sB_1,\quad
 \upsilon=c_s^{p+1}=V(s)=-r_s^{k(p-1)},\qquad C_0=-H_{0,s}.
$$
原 $\vartheta^{p+1}=1$。$r_s\ne0$；在 good 图 $z^3=r_s$ 的实际 $z\in\mathbf F_{p^2}$，故 $\upsilon=-z^{(p^2-1)/2}=\pm1$。在 $s=0$ 也有 $\upsilon=-1$。

这里还可付掉全部 $C_0^{p^2}-C_0$，而不设 $C_0=0$。R1559.(1) 在每个非零内根给有理 good 标记以及 $\mathrm{Fr}_{p^2}=[-p]$。$s=0$ 时 $y^2=x^3+1$ 在 $\mathbf F_p$ 的迹同样为零。$b$ 短框经 $\rho^2=z$ 变换，若 $\rho\notin\mathbf F_{p^2}$，平方算术 Frobenius 的二次扭因子只是 $[-1]$，故 $b$ 曲线上的 $\mathrm{Fr}_{p^2}=[\pm p]$ 总是中心。R1681 §1 在 standard Honda 的闭残纤维逐式证 $\mathrm{Fr}_{p^2}=[p]$。对这里所选的实际闭标记 $\iota$，Frobenius 自然性并取消有限忠实平坦的 $[p]$ 后给 $\iota^{\sigma^2}=\pm\iota$。物理 $b$ 短族在 $b-[s]$ 的完备盘定义于 $W(\mathbf F_{p^2})$，判别式在这里可逆；实际有向层需时沿其 étale 提升运输。忘 prime-to-$p$ 标记后的这同一实际通用 $p$-可除群分类映射，在换成 $-\iota$ 时通过该族自身的 $[-1]$ 给相同基映射。并不要求 $[-1]$ 逐点固定有向六基。standard 通用族定义于 $\mathbf Z_p[[t]]$，故实际分类映射及其复合逆 $\mathcal B_s(t)$ 的系数被 $\sigma^2$ 固定（切向 $B_1$ 单位）。因此 $\mathcal B_s(0)\in W(\mathbf F_{p^2})$，R1511.(22) 的 $C_0=-\overline{H(\mathcal B_s(0))/p}\in\mathbf F_{p^2}$。这只用于下面的标量，不对任何外测试系数作 Frobenius。

负源有 $\deg(r^kS)<p-1$，故有整低次数多项式 $J_T$ 满足 $J_T'=r^k S$。实际 $\eta_S/h=u^{-p}dJ_T$，其绝对 Cartier 为零。R1660.SP.8–12 的 $W^{m-2}dW$ 槽唯一来自 $t=\vartheta W^m$ 处 $\widetilde E_{p-1,s}$（$\widetilde E=E_s(t)L^{p-1}$），故
$$
 \widetilde E_{p-1,s}=0,\qquad
 E_{p-1,s}=-r_s T(s)/(d B_1^2).                                      \tag{1}
$$
后式由 R1546.(30)、R1673.(4)，两种 $E_{p-1}$ 必须分清。由
$u=\tau WL^{-2},\ \tau^{p-1}=(c_s\vartheta)^2,\ h=c_st L^{1-p}$ 逐项比较 $W^{-2}dW$：
$$
 \widetilde E_s(t)=c_s^{-1}L^{2p}\partial_tJ_T(\mathcal B_s(t)),\qquad
 E_s(t)=c_s^{-1}L^{p+1}\partial_tJ_T(\mathcal B_s(t)).
$$
这些等式用到 $p$ 槽，均在原 raw 精度内。设 $L$ 也表示以 $\mathcal B_s$ 反解后的同一局部单位，则
$$
 E_{p,s}=c_s^p\,\operatorname{Res}_s
             L^{p+2}\,r^kS\,db/h^{p+1}.                               \tag{2}
$$
确实 $t=c_s^{-1}hL^{p-1}$，换元本给 $L^{p+2-p^2}$，其 $L^{-p^2}=1+O((b-s)^{p^2})$ 不进留数。

令
$$
 \mathfrak R_s(T)=\operatorname{Res}_s V^2r^kS\,db/h^{p+1}
   =\operatorname{Res}_s (r^k/A)^p\,v^2 S\,db/(r^a A).
$$
R1511.(21–23) 在 $b-s$ 的 $p$ 窗中严格给
$$
 L=V/\upsilon+\ell h+d_0 h^p+O((b-s)^{p+1}),
 \qquad \ell=C_0^p/\upsilon,\quad d_0=-C_0/\upsilon .
$$
用 $L^p=1+(L'_s)^p(b-s)^p+\cdots$ 和 $L'_s=V'_s/\upsilon+\ell h'_s$ 展开 (2)。平方中的 $\ell^2h^2$ 无贡献，因为 $C_b^{\rm lin}(r^aAS\,db)=0$ 由 R1611.(5) 的全域 exact。交叉 $\ell hV$ 所需留数为
$$
 \operatorname{Res}_s V r^kS\,db/h^p
   =\mathcal W_2(S)(s^p)/A'(s^p)
   =-r_s^{a+1}d\,T(s).
$$
最后一步用 R1611.(27)、R1673.(4)；$A$ 的那条余线在节点取值为零。其余简单项的共同留数为 $\operatorname{Res}_s r^kS\,db/h=S(s)/d$。

R1660.SP.15 给 $a_{-1,s}=dB_1 E_{p,s}+2r_s(kr'_s/r_s+L'_s)T(s)-H_{0,s}S(s)/h'_s$，这里 $L'_s=L_{1,s}/B_1$。用 $dB_1c_s^p=\upsilon/r_s^k$，平方的 $\ell hV$ 项恰抵 $2r_s\ell h'_s T(s)$。简单项中 $2\upsilon d_0+\upsilon\ell^p-H_{0,s}=\upsilon^{1-p}C_0^{p^2}-C_0=0$。又 $kr'_s/r_s+V'_s/\upsilon=-v'_s$，因为 $v(s)=-1$。得
$$
 \boxed{\quad a_{-1,s}(S)=
  \frac{\mathfrak R_s(T)}{\upsilon r_s^k}
  -2r_s v'_s T(s)
  +\frac{S(s)}{h'_s}\left(\frac{V'_s}{h'_s}\right)^p .\quad}          \tag{3}
$$
(3) 对任意外系数线性，$p$ 次幂只在给定的几何标量上。这消去了整个 SP.14 的低 Hodge 卷积与实际 $H_{0,s}$，没有对 $F=\nu(\Omega)$ 的物理首位做 Teich 替换。

## 2　能从原 Hasse 系数重构的 Wronskian

取 $u_0=r^aA$（不同于 Igusa 根 $u$）。因 $a=1/3$ 于 $\kappa$，$L^\dagger=r\partial_b^2-2b^2\partial_b-b/4$ 满足 $L^\dagger(r^aT)=r^a\mathscr DT$。置
$$
 \mathcal W=r A v'+Mv .
$$
由 $M'=-bA/4,\ rA'+M=b^2A,\ r'=-3b^2$ 直接有
$$
 \mathcal W'=A L^\dagger v=
 -A^p\bigl(r^a A E+(b/4)r^a A^2+r^{a-1}M^2\bigr).                    \tag{4}
$$
在 $A(s)=0$，$\mathcal W(s)=r_s A'_s$。各 $s\in\mathbf F_{p^2}$，所以
$$
 C=\operatorname{rem}_{A}\bigl((rA')^p\bigr),\qquad
 \mathcal W=C^p+A^p J .                                                 \tag{5}
$$
确实右边的 $C(s)^p=r_s A'_s$，且 (4) 令 $\mathcal W-\mathcal W(s)$ 的前 $1,\ldots,p-1$ 项逐个为零。所有根简单，故整除 $A^p$；无须对外系数作幂。$rA'$ 的三次角色为零，$C$ 同角色。由 $\deg_b v\le (p^2-1)/2,\ \deg A=m-1$ 得 $\deg\mathcal W\le p(m+1)$，故 $\deg J\le2p$。$J$ 的三次角色为一，导数是 (4) 括号的负值。因此 $J$ 的全部系数从次数不超过 $2p$ 的输入确定，除 $c b^{2p}$ 外没有积分歧义。该系数用
$$
               J(1)=\frac{-A_1-C(1)^p}{A_1^p}                          \tag{6}
$$
固定。此处 $M(1)=A_1$，$v(1)=-1$：good Fermat 端 $b=1,z=0$ 的真短式为 $y^2=x^3-1$，$\mathrm{Fr}_{p^2}=[-p]$，Hasse 为零，故原参数内 $[p]$ 的 $p^2$ 首槽为 $-1$，即 strict 高度二系数。亦由 R1611.(11) 的反射 $v(1)=v(0)$。用 (4) 对已存在的 $J$ 读系数，禁槽自动为零。计算 (5) 只须在 $\kappa[b]/A$ 中作 Frobenius，无须先形成二次数的 $v$。

## 3　全部不在对角上的 Cauchy 系数

定义
$$
 K(T)=\frac{T\,db}{r^{a+1}A^3},\quad
 \kappa_T\,db=C_b^{\rm lin}K(T),\quad
 R_s(T)=a_{-1,s}(S)+E(s)T(s)/d .
$$
到 $\mathbb P^1_b$ 的无穷，$K(T)$ 正则。全部有限极阶至多 $\max(3,a+1)<p$，故相对 Cartier 后仅有简单极，没有无穷的多项式补。写 $k_v(T)=\operatorname{Res}_v K(T)$。对 $s\in\Sigma=\{A=0\}$ 有
$$
             k_s(T)=\frac{\mathscr DT(s)}{2r_s^{a+2}d^3}.              \tag{7}
$$
确实设 $g=T/r^{a+1}$，三极留数乘 $d^3$ 为
$g''/2-(3A''/(2d))g'+(3(A'')^2/(2d^2)-A'''/(2d))g$。代 $r_sA''=4s^2d,\ r_s A'''=7s^2 A''+(41/4)s d$，得到 (7)。该逐式恒等也适用于一般多项式 $T$，下面会用 $JT$。在 $c^3=1$，因 $T=b^2 R(B)$ 有字面下降
$$
 K(T)=\frac{R(B)\,dB}{3B(1-B)^{a+1}P(B)^3},
 \qquad k_c(T)=-\tfrac13[X^a]\frac{R(1-X)}{(1-X)P(1-X)^3}.
$$
三点处 $dB=3b^2db$，各取一次。于是完全确定了
$$
  \kappa_T(b)=\sum_{v\in\Sigma\ \cup\ \{c:c^3=1\}}
                  \frac{k_v(T)}{b-v^p},\qquad
 [\kappa_T]_{0,s^p}=\sum_{v\ne s}\frac{k_v(T)}{s^p-v^p}.             \tag{8}
$$
$v=0$ 是 $\Sigma$ 的一个点。这里的 $v$ 作求和下标，与二次高度多项式区别。

用 (3) 先二次分部。因 $\mathscr D^\dagger=L^\dagger$，留数消 exact，而且 $(r^k/A)^p$ 的导数为零，可以把 $\mathscr D$ 从 $T$ 移到 $v^2/u_0$。一般平方求导以及 $L^\dagger u_0=0$ 给
$$
 L^\dagger(v^2/u_0)=(2v/u_0)L^\dagger v
                  +2r(u_0v'-v u_0')^2/u_0^3,\qquad
 u_0v'-v u_0'=r^{a-1}\mathcal W .
$$
第一项用 R1611.(24)。乘 $(r^k/A)^p T$ 后除正则项外等于
$$
          -2r^{kp}v E T/A-2r^{kp-1}v M^2 T/A^2 .
$$
第二项等于 $2(r^k/A)^p\mathcal W^2 T/(r^{a+1}A^3)$。把第一项的全留数除 $\upsilon r_s^k=-r_s^{kp}$，单极给 $-2E_sT/d$，双极给 $2r_s v'_s T-2r_sT'+2s^2T$：分别使用 $M_s=-r_s d,M'_s=0,r'_s+r_sA''_s/d=s^2$。代回 (3)，$v'_s T$ 正好抵消。

将 (5) 平方代入第二项。含 $A^{2p}$ 的部分在 $s$ 正则。中间项先除 $\upsilon r_s^k$ 后给 $-4r_s d\,k_s(JT)$。由 (4) 得
$$
 J'_s=-r_s^{a+1}d^2,\qquad
 r_s J''_s-4s^2J'_s=-r_s^{a+1}d E_s+2s^2r_s^{a+1}d^2 .
$$
代入 (7) 和 $\mathscr D(JT)=J S+2rJ'T'+(rJ''-4b^2J')T$。两项相加并按 $R_s$ 补入 $E_sT/d$，剩下
$2r_sT'+(E_s/d-2s^2)T-2J_s S/(r_s^{a+1}d^2)$。

最后含 $C^{2p}$ 的项按相对 Cartier 提出，得
$$
 \frac{2}{\upsilon r_s^k}\operatorname{Res}_{s^p}
         \frac{r^k C^2}{A}\,\kappa_T(b)\,db .
$$
记 $g_{0,s^p}=[r^k C^2/A]_{0,s^p}$ 为该有理函数的 Laurent 常数。其简单极系数是 $r_s^{kp}(r_sd)^2/d^p$。合 (7–8)，完全式为
$$
 \boxed{\begin{aligned}
 R_s(T)={}&2r_s T'(s)+(E_s/d-2s^2)T(s)
       +D_s\,S(s)-\frac{2r_s^2 d^2}{d^p}[\kappa_T]_{0,s^p},\\
 D_s={}&\frac1{h'_s}\left(\frac{V'_s}{h'_s}\right)^p
       -\frac{2J(s)}{r_s^{a+1}d^2}
       +\frac{g_{0,s^p}}{\upsilon r_s^{k+a+2}d^3}.
 \end{aligned}}                                                        \tag{9}
$$
在 $s=0$ 上 $T=T'=0,\ D_0=0,\ [\kappa_T]_{0,0}=0$，与 $Z^\circ=P b^2 J_-$ 的实际端点相符；例如 $g_{0,0}=0$ 由 $r^kC^2/A$ 的三次角色可见。对两个负输入 $T,U$，把 (9) 乘 $S_U(s)$ 再减去交换二者的式，唯一高对角项完全抵掉。这包括一个或两个 $S(s)=0$ 的情形，无需求比。非零节点以 R1796.(6) 的同尺度 $R_s(T)=sJ_{-,T}(s^3)$ 直接回到真实 canonical pure 输入。式 (8–9) 不是将 GH 低展开跨过共振；它由同一物理 $E_{p,s}$、全 residue 和两端推出。

## 4　镜像消元对原负 whole 输入的作用

节点取 $\mathcal N=\{\beta:P(\beta)=0\}\cup\{1\}$，记 $L_\beta(B)$ 为这些节点的次数 $\le n$ 插值基。R1611.(11) 和 R1511.(16) 是该同一实际高度多项式的反射
$\mathcal V_p(1-B)=\mathcal V_p(B)$；源靶短框的 $r^{k(p-1)}$ 仍如 (3),(9) 所写。对 $s\ne0$、$\beta=s^3\in\mathcal N\setminus\{1\}$，在 (9) 中以
$\big(r^{k(p-1)}\big)'_s v(s)$ 代 $V'_s$，再除 $s$，所得节点值记 $J^{\mathrm{lo}}_T(\beta)$。它与 $J_{-,T}(\beta)$ 之差是
$$
    A_\beta S(\beta)\,\xi_\beta,\quad
    A_\beta=\frac{1}{s h'_s}
           \left(\frac{3s^2r_s^{k(p-1)}}{h'_s}\right)^p,\qquad
    \xi_\beta=(\partial_B\mathcal V_p(\beta))^p.                       \tag{10}
$$
这里 $S=S(b)\in\kappa[B]$ 在 (10) 写作 $S(\beta)$。$A_\beta\ne0$，换 $s\mapsto\zeta s$ 的幂是 $2p-1\equiv0\bmod3$，故不丢选择的三相位。给 $J^{\mathrm{lo}}_T(1)$ 指定真实 $J_{-,T}(1)$（R1796.(7)，三 CM 共用的同一端）。反射 $P(1-B)=-P(B)$ 配成 $(n-1)/2$ 个二元组与一个固定点 $1/2$。在固定点 (10) 正好为零，故 (7–9) 直接给该实际中心的全 regularized 单极，不必算任何内节点的 $\mathcal V'_p$。在每对中任选一端，记 $\beta'=1-\beta$，则完整多项式为
$$
 J_{-,T}=J_T^{\mathrm{lo}}+
    \sum_{\{\beta,\beta'\}}\xi_\beta
        \{ A_\beta S(\beta)L_\beta-A_{\beta'}S(\beta')L_{\beta'}\}.      \tag{11}
$$
幂只作用于几何系数，$\xi_{\beta'}=-\xi_\beta$。这独立于选择哪一端。(4–9) 中求 $J^{\mathrm{lo}}_T$ 时只用 $A,E$、节点及不超过 $2p$ 次的原函数，(5) 中 Frobenius 可在有限剩余代数内取；CM 极端仍用它自身的实际源。

现在施于 R1796 §4 的真格分支。取原非零有理根 $y_0$，全活跃 $\operatorname{Ann}_{\mathcal R}I=0$ 且每个整局部 $I_j=d_j R_j$ 主。保 $X_j=x_{0,j}/d_j,Y_j=y_{P,j}/d_j$、真偶 order、实际 $\vartheta,\upsilon_{\mathcal R},\gamma_\pm$。以下的权是固定于该盘和原 periods 的已定线性行。具体地，取 R1268.(11),(17–19) 中 $n$ 个真实奇 $\mathsf T_N/q$ 构成 $\mathcal R$ 的 $W$-基的指标。原有限行整张成，故可由若干独立的约化列选出，Nakayama 及自由同秩给整基。R1796.(16) 在这 $n$ 槽的矩阵为单位，规定其整逆 $\mathfrak P$（包括 $\chi_N\zeta_6^{-j_0\epsilon_N}$ 以及实际物理配对的因子）。$\mathfrak P$ 也可以作用于任意这 $n$ 个系数的表，不意味该表本身是一条 pure 输入。

若以 $D(B)\in\kappa[B]_{\le n},D(1)=0$ 改动 canonical 插值 $J_{-,T}$，置 $Z_D=b^2P D$。R1796.(12) 与 R1630.(4) 在同一 good 框中给对应的 $\Theta_{\rm phys}$ 数组变化除 $p$ 后为
$$
       12\{r Z_D'-b^2 Z_D\}.                                           \tag{12}
$$
所取 $a_N$ 均先按真实 $2p+2$ 权与原 Tate 尖标度运输；这是在一个原物理输入的显式公式中分离 $D$ 的线性系数，不假设还有一个以 $D$ 任意作 canonical 数据的实际 lift。记 $d(D)$ 为将 (12) 的 $n$ 槽给约化 $\overline{\mathfrak P}$ 的结果。则以 $J_{-,T}^{\mathrm{lo}}$ 代实际 $J_{-,T}$ 定义 $s^{\mathrm{lo}}$ 的有限数组逆后，$s^\circ=s^{\mathrm{lo}}+p d(J_{-,T}-J_{-,T}^{\mathrm{lo}})$ 模 $p^2$。两者约化相同，故首个 formal 数组在 R1796.(17) 的各因子按原式作除 $p$ 也有定义；并未单独给它主格点的地位。

写 $f(r,s)=\bar\vartheta(\bar\upsilon_{\mathcal R}(\gamma_+r+\gamma_-s))$ 为 R1796.(13) 的物理首行。对上述 $D$，在 $X_j$ 可逆的因子置 $(a_j(D),b_j(D))=(-\overline{Y_j/X_j}\,d_j(D),0)$；其余因子置 $(0,-d_j(D))$。这里 $d_j(D)$ 指 $d(D)$ 的 $j$ 分量，区别于 period 理想的生成元 $d_j$。取
$$
       \ell_y(D)=\mathcal A_\star(Z_D)(y_0)+f(a(D),b(D)).               \tag{13}
$$
这行含原 $\mathcal A_\star$ 的全部 $i=1,\ldots,k$，另有真实局部图的第一位修正；即使 $d_j$ 非单位也保原 $Y_j/X_j$ 的全部所需精度。在 (13) 的变化量只需其约化，因为 $s^\circ$ 的这里所列变化已有因子 $p$。对基准的 $s^{\mathrm{lo}}$ 仍须用 R1796.(17) 的整比值，不能只以约化计算基准项。

令 $N_y^{\mathrm{lo}}(T)$ 为把 $J^{\mathrm{lo}}_T,s^{\mathrm{lo}}$ 代入同一 (17) 的总行：CM 的 $Z(1)$、$\overline{\tau_\star(\mathscr D\widetilde T)/p}$、$-\mathcal B_\star(T)$ 以及原 $G_\star(S)$ 全部保留。对满足 $\bar\Omega\in\bar{\mathcal M}$ 的真实纯负剩余输入，上述各差及 (11) 给
$$
 \boxed{\quad N_y(\bar\Omega)=N_y^{\mathrm{lo}}(T)-\bar K_\diamond
      \sum_{\{\beta,\beta'\}}\xi_\beta
       \left\{ A_\beta S(\beta)\,\ell_y(L_\beta)
             - A_{\beta'}S(\beta')\,\ell_y(L_{\beta'})\right\}. \quad}   \tag{14}
$$
所有内 $L_\beta(1)=0$，故 (13) 在各项确有定义。只在同一实际饱和格内解释 (14) 最终的除 $p$；$N^{\mathrm{lo}}$ 是研究这一个完整行的显式数组，非另一个可自由拟合的 whole 点。原 $\mathfrak J(\widehat y)=C_\star+pD_{\rm SS}$，必须保 $\widehat y=[y_0]$、fixed $\Theta$ 的 $12$ 与全 odd return；若使用 flat 归一，则所有输入和 $G_\star$ 同乘原单位。

特别在 R1794 的 $r_M=n,d_+=2$ 分支，$K=\ker(L_-,\mathfrak A(y_0))$ 正是原 whole 的所有纯负剩余输入，$\dim K=n-2$。再取原 $D=0$ 的导数核后，维数至少 $n-3$。对每一镜像对，加 (14) 花括号为零的**一条**方程（并非要求两个节点值逐个为零）。于是经几何剩余扩标，在 $K\cap\ker D$ 内有维数至少
$$
                 n-3-(n-1)/2=(n-5)/2                                \tag{15}
$$
的真实 whole 测试子空间，整个 $N_y$ 在其上准确是 $N_y^{\mathrm{lo}}$，所有内 SS 的 $\partial_B\mathcal V_p$、$H_0$ 与低 Hodge 卷积都不再出现。几何测试是原饱和格约化的标量扩张；若能在其上证某个值不零，就足以反驳原有理公共 $\delta D$。原 beta=1 及源盘的 $G_\star$ 仍在，其物理高度信息未由内部反射删除。这里没有从 (15) 的维数推出 $N_y^{\mathrm{lo}}\ne0$，亦没有把 R1794 固定长度带的 $U_y\ne0$ 推到新加的约 $(n-1)/2$ 条方程内。指定共同根尚开。