# 用同一组全域残差封住真实出口二形的第一原材料导数

在 J12 四次肩上，桥的 Codazzi 初端用到 $m_u$。出口的位置六项已有[独立原材料登记](R938-registering-an-entire-true-material-rim-from-one-mirror-meridian-and-the-two-periodic-mass-fields.md)，其中真实位置的两阶导数由其真实标架和二形读出。下面的估计另外控制二形的第一原材料导数。它只取同一有限参考的角导与已证全时残差，不对已得的误差上界求导。

## 在两套坐标间传送残差

令 $x$ 表示归一化质量角，$u$ 是从长镜轴起算的原材料弧长，$t$ 是原子午弧长。真解及参考分别有 $C=(r+s)/2$, $Y=p^2q(r-s)/2$, $J=\langle C\rangle_x$, $u_x=C/J$, $u(t,0)=0$。取 $q=\sqrt{p''/p}$、$B=p'p''$、$D=(\log(p^2q))_t$。本稿使用 $p=1+t^4/64$，在 $t>0$ 上 $B,q,D\ge0$。光滑真解直到腰的存在由[四次肩定理](R938-an-exact-full-J12-waist-shoulder-with-a-quantified-three-tenths-normal-strip.md)给出。真假场在腰都有光滑的角导极限。

记 $S_0=B C^2-p'Y^2/p^3$，$h_x=-S_0+\langle S_0\rangle_x$，取镜像奇原函数 $h$。横线表示由有限场自身定义的每一个相应量。其两条有符号质量角残差为 $E_r,E_s$，取左侧减右侧的符号；平均 $E_C=(E_r+E_s)/2$。在未变原 $x$ 时有
$$
 E_C=\bar C_t+\bar h\bar C_x+\bar J\bar Y_x/p^2-\bar S_0\bar C,\qquad
 \langle E_C\rangle=\bar J_t-\langle\bar S_0\rangle\bar J .
$$
第二式来自分部积分。定义 $d_0=\bar u_t+\bar h\bar C/\bar J+\bar Y/p^2$，它在各镜轴为零。对上式的角变元求导并用 $\partial_u=(\bar J/\bar C)\partial_x$ 得
$$
 (d_0)_u=E_C/\bar C-\langle E_C\rangle/\bar J.
$$
在固定**原标签**下参考两行的残差正好是
$$
 e_r=E_r-d_0\bar r_u,\qquad e_s=E_s-d_0\bar s_u .
$$
事实上真实原标签的两条输运速度分别是 $qs,-qr$；参考速度改回质量角时是 $\bar h\pm q\bar J-d_0\bar J/\bar C$。于是本式使用同一格中的全部误差，包含登记漂移。

下列各上界均对整个当前时间格及全角成立。令 $c>0$ 为真假 $C$ 的共同下界、$j,J_1$ 为 $\bar J$ 的正下界和上界，$M$ 盖住真假 $|r|,|s|$，$G$ 盖住 $|\bar r_x|,|\bar s_x|$，$E_0$ 是登记定理得到的原材料同位零阶差。令 $k$ 为参考 $r,s$ 在 $x$ 上的最高角频率（本例 $k=384$）。三次残差的最高频率为 $3k$，包括首格的可去因子。设 $e$ 盖住 $|E_r|,|E_s|$，$e_c$ 盖住 $|E_C|$，$e_d$ 盖住 $|\langle E_C\rangle|/\bar J$。下列量分别盖住 $|\bar r_u|,|\bar s_u|$，它们的原 $u$ 二导，以及物理残差和它们的原 $u$ 一导：
$$
 g=J_1 G/c,\quad h_2=(J_1/c)^2(kG+G^2/c),\quad
 d_1=e_c/c+e_d,\quad d_*=\pi d_1/4,
$$
$$
 f_0=e+d_*g,\qquad f_1=(J_1/c)3ke+d_1g+d_*h_2 .
$$
这里 $d_*$ 用每个象限的两个零点和原长度 $\pi/2$，$\bar C_x$ 受 $G$ 控制，角上一、二导采用周期三角多项式的 Bernstein 界。取 $M=\max(|\bar r|,|\bar s|)+E_0$ 即可。

## 两个加权原标导的抵消

令 $S=r+s,P=S r_u,Q=S s_u$，取 $D_r=\partial_t+qs\partial_u,D_s=\partial_t-qr\partial_u$。物理方程为
$$
 D_r r=-D(r-s)/2+B r^2s,\qquad D_s s=D(r-s)/2+B rs^2 .
$$
故 $D_r S=BrsS+qS s_u$，$D_s S=BrsS-qS r_u$。后两式的交叉项与对两速度求导产生的项逐个抵消：
$$
 D_r P=(3Brs-D/2)P+(D/2+B r^2)Q,\qquad
 D_s Q=(3Brs-D/2)Q+(D/2+B s^2)P .
$$
参考的两相应等式另有右端 $(e_r+e_s)\bar r_u+\bar S(e_r)_u$ 和 $(e_r+e_s)\bar s_u+\bar S(e_s)_u$。同标参考还有简式
$$
 \bar P=2\bar J\bar r_x,\quad \bar Q=2\bar J\bar s_x,\quad
 \max(|\bar P_u|,|\bar Q_u|)\le 2J_1^2 kG/c .
$$
令 $z=\max(\|P-\bar P\|_\infty,\|Q-\bar Q\|_\infty)$，$H_0=2J_1G$, $H_1=2J_1^2kG/c$。沿取得最大值的一条真特征线作上 Dini 比较，因 $D\ge0$，两个 $D/2$ 对有符号最大差的贡献合起来不正。由 $|rs-\bar r\bar s|\le2ME_0$、$|r^2-\bar r^2|\le2ME_0$ 得
$$
 z'\le 4BM^2 z+8BME_0 H_0+qE_0 H_1+2g f_0+2M f_1. \tag{1}
$$
第一项只含物理材料和场值；真场的角梯度以及奇异 $1/t$ 均不在增幅系数中。在 $[\delta,T]$ 上合法求导，最后令 $\delta\downarrow0$，用腰处连续极限。若 $a,b$ 是格上 (1) 的系数和强迫上界，长度为 $h$ 的一格可取 $z_+=(z_-+hb)e^{ha}$。不需要额外的右端采样。

真 J12 入口 $C_0=\rho,\bar C_0=\bar\rho$ 的常数系数均精确为1，$Y_0=\bar Y_0=0$。令 $d_i$ 是 $C_0-\bar C_0$ 在 $2i$ 次复谐波的精确有理系数，$b_i$ 是对应的有限参考系数。两条弧长原函数之差至多 $\sum_{i\ge1}|d_i|/i$；以 $c_0=\min(\rho,\bar\rho)>0$ 下界除之得初始质量角差 $x_0$。从 $P_0=Q_0=2\rho_x$ 得
$$
 z(0)\le 2\left(2\sum_{i\ge1}2i|d_i|+x_0\,2\sum_{i\ge1}(2i)^2|b_i|\right).
$$
这说明同一无失真的入口究竟使用哪些有理数，避免把两个稍有舍入差的 Fourier 多项式置为同一函数。

## 出口及联立桥所需的数据

同标 $z_1= z/(2c)+H_0E_0/(2c^2)$ 盖住 $|r_u-\bar r_u|, |s_u-\bar s_u|$。对真实物理二形
$$
 \ell=(p C)^{-1},\qquad m=q(r-s)/(r+s),\qquad n=-2p''rs/(r+s)
$$
作逐点原材料求导。两组 $r,s$ 均为正，且 $r+s,\bar r+\bar s\ge2c$。对 $m/q$，梯度各项绝对和至多 $1/c$，Hessian 的四项绝对和至多 $2/c^2$；对 $-n/p''$ 的两个界分别为 $2$ 和 $2/c$。计算得
$$
 |\ell_u-\bar\ell_u|\le {z_1\over p c^2}+{2gE_0\over p c^3},\quad
 |m_u-\bar m_u|\le q(z_1/c+2gE_0/c^2),\quad
 |n_u-\bar n_u|\le 2p''(z_1+gE_0/c).
$$
这是供真实桥使用的整圈初端导数，数值宽度须按实际归档的每一时间格核实。例如 $(p\ell)_t=m_u+p'n$ 中，原 $m_u$ 不能由两个 $C^0$ 误差直接相减求出。本式不借用另一条宽腰的有向证书，不假设下游正曲率盘能匹配，也不需要重算一次物理场。

## 保持真实非轴初迹时的第二角导

若桥的自由函数直接包含 $\chi(t)n_0(u)$，第一条积分所得 $m$ 含 $n_{0,u}$，第二条积分所得 $\ell$ 还含 $n_{0,uu}$。这一个额外导数也能用同一已存残差核实。置 $\mathcal D=S\partial_u$。对任意光滑标量，
$$
 [D_r,\mathcal D]=[D_s,\mathcal D]=B rs\mathcal D .
$$
这是因为上述 $D_rS-qS s_u=D_sS+qS r_u=B rsS$。令 $W=\mathcal D^2r$, $Z_2=\mathcal D^2s$，得
$$
 D_rW=(4Brs-D/2)W+(D/2+Br^2)Z_2+B(3sP^2+5rPQ).
$$
另一式把 $r,s$ 与 $P,Q$、$W,Z_2$ 成对交换即可。对有限参考令 $\epsilon=(e_r+e_s)/\bar S$，其交换子另加 $\epsilon\bar{\mathcal D}$。有限 $\bar W$ 方程的附加项是
$$
 2\epsilon\bar W+(\bar{\mathcal D}\epsilon)\bar P+\bar{\mathcal D}^2e_r .
$$
在转角 $x$ 下，$\bar{\mathcal D}=2\bar J\partial_x$。以下用 $e$、$e_c$、$e_d$ 的同一已证空间上界，$k$ 仍表示参考本身的角频率，$\omega=3k$。参考的 $\bar r_u,\bar s_u$ 及它们的一、二 $x$ 导由
$$
 a_0=J_1G/c,\quad a_1=J_1(kG/c+G^2/c^2),\quad
 a_2=J_1(k^2G/c+3kG^2/c^2+2G^3/c^3)
$$
盖住。由 $(d_0)_x=(E_C-\bar C\langle E_C\rangle/\bar J)/\bar J$，可取 $d_x=(e_c+C_1e_d)/j$、$d_{xx}=(\omega e_c+G e_d)/j$，此处 $C_1$ 盖住 $\bar C$。于是
$$
 F_0=e+d_*a_0,\qquad F_1=\omega e+d_x a_0+d_*a_1,\qquad
 F_2=\omega^2e+d_{xx}a_0+2d_xa_1+d_*a_2
$$
盖住两条原标物理残差及其一、二 $x$ 导。取 $K_1=2J_1G$, $K_2=4J_1^2kG$, $K_3=4J_1^3k^2G/c$，分别控制参考一阶加权场、二阶加权场和二阶加权场的一次原材料导数。参考附加项绝对值由
$$
 R_2=2F_0K_2/c+2J_1(F_1/c+F_0G/c^2)K_1+4J_1^2 F_2
$$
盖住。记 $z$ 为 (1) 在当前整格上的一阶加权误差上界，$H=K_1+z$。对 $w=\max(\|W-\bar W\|_\infty,\|Z_2-\bar Z_2\|_\infty)$，有
$$
 w'\le 5BM^2w+10BME_0K_2 +8B(E_0H^2+2MH z)+qE_0K_3+R_2.\tag{2}
$$
例如 $|sP^2-\bar s\bar P^2|\le E_0 H^2+2MH z$，$rPQ$ 同界，速度差由 $qE_0$ 控制。仍在 $[\delta,T]$ 估计后过腰；奇漂移 $D/2$ 不放大最大差。初端 $W_0=Z_{2,0}=4\rho_{xx}$，因此 $w(0)\le4(e_2+A_3x_0)$，其中 $e_2=2\sum(2i)^2|d_i|$、$A_3=2\sum(2i)^3|b_i|$，和都取 $i\ge1$。这两个新误差界只作标量步进。

在指定的原 $u$ 或一整角区间，依次包住 $r,s$、$P,Q$、$W,Z_2$（参考同标读数分别扩张 $E_0,z,w$）。以已证物理正下界保持 $S\ge2c$，由
$$
 r_u=P/S,\quad r_{uu}=W/S^2-P(P+Q)/S^3
$$
及 $s$ 对称式，精确得到
$$
 n_{uu}=-p''\left({2(s^2r_{uu}+r^2s_{uu})\over S^2}
                   -{4(s r_u-r s_u)^2\over S^3}\right).
$$
三次残差的频率界放大在这里是显式的。能否把其产生的误差用于目标帽的闭合，只由具体有向区间宽度及下游可达余量决定。

若要整格的真 $n_{uu}$ 与参考表达之差，可不逐标签扩区间。由 $S\ge2c$ 得原标 $r_{uu},s_{uu}$ 的共同误差
$$
 z_2={w\over4c^2}+{K_2 E_0\over2c^3}
     +{H z\over2c^3}+{3K_1^2E_0\over4c^4}.
$$
对 $f=2rs/(r+s)$，$\nabla^2 f=-4(s,-r)\otimes(s,-r)/S^3$，故 Hessian 的各项绝对和为 $4/S$。再微分此式，将两分子导数与两分母导数各自相加，得到 $\|\nabla^3 f\|_{\ell^1}\le 40/S^2\le10/c^2$。因此整圈同标
$$
 |n_{uu}-\bar n_{uu}|\le p''\left[2z_2+2E_0 h_2/c+2(2g+z_1)z_1/c+10E_0g^2/c^2\right].
$$
每个量只需第 (1)、(2) 式的格上有向读数及同一有限参考。$\bar n_{uu}$ 指该场定义的物理二形函数的一次再求导，与数值二阶差分相互独立。
