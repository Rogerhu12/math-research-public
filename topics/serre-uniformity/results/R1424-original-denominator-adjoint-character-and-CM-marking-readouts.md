# R1424　原分母反圆分角色的两个 CM 标记读数与根基下界

2026-11-29。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume / root。**已证明以下必要条件；Serre 绝对一致性仍开放。** 在 [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 的原四条已标记同指标分支，令 $d=19,43,67,163$，$K=\mathbf Q(\sqrt{-d})$，$J=[\sqrt{-d}]$，$A=A_d$。保留原 $M_d,G_d,F=F_p$ 及完整同构 $i:F[p]\to A[p]$。$p$ 充分大，在 $K$ 惰性，原 $B_p(G_d)=Z^p>1$，记 $N=\operatorname{rad} Z$。实际剩余 $p\equiv-1\bmod 12$。前四节只需上述 CM、好约化、Tate 与高度输入。

在 $K$ 上有一个由同一 $i$ 给出的满加法角色 $\chi:G_K\to\mathbf F_p$。它在共轭下取负，导子恰为 $N\mathcal O_K$。在每个原分母，它的惯性读原有向尖的 $N_A(v)$；在 [R1417](R1417-original-adjacent-CM-marking-orbits-and-scalar-prime-dispersion.md) 的标量邻素数，它的 Frobenius 读同一次 CM 标记的双陪集。两处的尺度分别见 (AC.2)、(AC.5)。对所有四域各有
$$
 \liminf_{p\to\infty}
 \frac{\log N\,\log\log p}{(\log p)^2}\ \ge 2.                     \tag{AC.1}
$$
即每个固定 $\epsilon>0$ 对所有充分大实际候选给相应的 $2-\epsilon$ 下界。结论同样加强旧 Gaussian 首差情形的**最小** Tate 支撑，见 §4。这里的 $N$ 是原 $B_p$ 的根基；邻项只为同一个角色提供额外实际取值。

[R157](R157-first-adjoint-character-and-cubic-denominator-support.md) 已在 $K=\mathbf Q(i)$ 的不同曲线证明首次伴随反循环角色、超奇异整同构及小 Gaussian 主理想在核。[R158](R158-small-gaussian-products-and-superpolynomial-support.md) 已以小素元乘积得到常数一。下文沿用其局部比较和射线类机制，加入四个奇判别式域、原六标记给出的每位相位、邻项双陪集读数及常数二。R161、R163、R168 对 Gaussian 支的严格伴随对偶及其局部单位不移植到四域。

## 1　固定模二阶比较

把 $i$ 任意提升成两个自由 $\mathbf Z_p$-模的同构，以此在同一格写 $\rho_F,\rho_A$，定义
$$
 C(g)=\big(\rho_F(g)\rho_A(g)^{-1}-1\big)/p\bmod p,\qquad
 \chi(g)=\operatorname{Tr}(J C(g))\quad(g\in G_K).
$$
同一分圆行列式给 $\operatorname{Tr}C=0$，矩阵乘法给 $C$ 在 $\operatorname{ad}^0 A[p]$ 中的余循环律。$gJg^{-1}=\epsilon_d(g)J$，$\epsilon_d$ 为 $K/\mathbf Q$ 的符号，故 $\operatorname{Tr}(JC)$ 在整个 $G_{\mathbf Q}$ 是 $\mathbf F_p(\epsilon_d)$ 值余循环，在 $G_K$ 是角色且在复共轭下取负。改变格提升加一个余边界，其上述限制投影为零。本文以迹本身规范化；若取 $J$ 分量的坐标，须再乘 $-1/(2d)$。下节给出非零惯性，故其核在 $K$ 上给循环 $p$ 次扩张，在 $\mathbf Q$ 上给二面体 $2p$ 次扩张。

[R1336 §2](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) 给 $F,A$ 在 $2,3$ 及 $q\nmid dpZ$ 的真好约化，$F$ 在 $q\mid Z$ 真乘法，且 $6d$ 与 $Z$ 互素。$p\nmid Z$，见 [R1411 §3](R1411-original-full-level-Runge-cover-and-two-CM-cusp-orbits.md)，故两曲线在 $p$ 好。$A[p]$ 惯性为两条二级基本特征，$F[p]\simeq A[p]$ 排普通，两者好超奇异而 $a_p=0$。为清楚说明同一标记的提升，反变 $D_{\rm cris}^*(V_p)$ 满足 $\varphi^2=-p$，$\operatorname{Fil}^1$ 为直线。取该线上 $v\ne0$，则 $v,\varphi v$ 成基；两曲线的这种基之间的映射给同一过滤晶体。晶体全忠实性给局部有理 Tate 同构。惯性的两个本征线被 Frobenius 交换，故剩余表示绝对不可约。将另一个稳定格缩放到本格且模 $p$ 像非零，模 $p$ 满射及 Nakayama 给其与本格相等。所得整局部同构模 $p$ 与 $i$ 之比为 $\mathbf F_p^\times$ 标量，提升此单位可准确对齐 $i$。于是 $C$ 在 $G_{\mathbf Q_p}$ 是余边界，$\chi$ 在 $G_{K_p}$ 全为零。此步复用 R157 §§2.1–2.3。参见 Maja Volkov，*Les représentations $\ell$-adiques associées aux courbes elliptiques sur $\mathbf Q_p$*（2001），[§2.2.1、Proposition 2.7](https://arxiv.org/pdf/math/0007208#page=13)；Laurent Berger，*Local constancy for the reduction mod $p$ of 2-dimensional crystalline representations*，[导言 pp.1–2，$D_{2,0}$ 与 $\operatorname{ind}(\omega_2)$](https://arxiv.org/pdf/0907.0221#page=2)。

在 $d$，$\epsilon_d$ 于惯性非平凡，$\omega_p$ 在 $d\ne p$ 未分歧。故 $\mathbf F_p(\epsilon_d)$ 和其 Tate 对偶都无局部不变量；异于 $p$ 的局部 Euler 特征公式及局部对偶给 $H^1(\mathbf Q_d,\mathbf F_p(\epsilon_d))=0$。特别实际 $\chi$ 限到 $G_{K_d}$ 全为零。在其余 $q\nmid p d Z$，好约化给未分歧。

## 2　原尖的实际惯性尺度与小范数

固定相容 $\zeta_{p^j}$，以 $\zeta_p$ 写交替 Weil 指数。两条曲线上同时采用在 Tate 有序基 $(P,Q)=(\zeta_p,q_T^{1/p})$ 上 $[P,Q]_F=1$ 的约定；若原 Weil 配对符号相反同时取逆。记 $\mu\in\mathbf F_p^\times$ 为 $[iX,iY]_A=\mu[X,Y]_F$ 的真实乘子。取 R1414 的 CM 基生成元 $e_0$，$a_0=N_A(e_0)$，故 $N_A(z e_0)=a_0 z z^p$。在 $q\mid Z$ 的同一几何位取 $v=i(P)$；Tate 的未分歧二次扭或更换模型同构只可能同时给两基向量变号，$N_A(v)$ 不变。以局部一致化元的 $p^j$ 次根定义 $t_\zeta$，即惯性 $g$ 在该根上所乘根单位的指数。局部单位的素于 $q$ 次根可在未分歧扩张中取。真最小判别式为 $v_q(q_T)=-v_qj(F)=6p\,v_q Z$，因此
$$
 \boxed{\displaystyle
 \chi(g)=6\,v_q Z\ t_\zeta(g)\,
 \frac{[e_0,J e_0]_A}{\mu\,a_0}\ N_A(v)\quad (g\in I_q).}        \tag{AC.2}
$$
确切地，在模 $p^2$ Tate 基外部惯性是上幺幂，右上角 $6p\,v_qZ\,t_\zeta(g)$，$A$ 好约化故没有对应项。除 $p$ 后秩一算子把 $iQ$ 送到 $v$、把 $v$ 送到零；乘 $J$ 取迹给 $[v,Jv]_A/[v,iQ]_A$。乘 $z$ 的行列式 $zz^p$ 给显示常数。$[e_0,Je_0]_A\ne0$ 由 $p$ 惰性；$v\ne0$ 是物理 Tate 连通标记，不用任意可调向量替换。[R1411 §3](R1411-original-full-level-Runge-cover-and-two-CM-cusp-orbits.md) 从真实 $B_p=Z^p$ 给 $\log Z\le p\widehat h(G)+O_d(p^{-1})$，原 $q\ge2p-1$，所以对每个 $q\mid Z$ 有 $0<v_qZ<p$，一致于全部分母。$t_\zeta$ 满，(AC.2) 在每个这样的素位非零；$K$ 在这些 $q$ 未分歧，因此其惯性群相同。非零的驯 $p$ 角色导子指数为一，证明导子恰为 $N\mathcal O_K$。

任取 $0<N_{K/\mathbf Q}\mathfrak a<p^2/16$ 的整理想。它与 $N$ 互素。事实上分裂的分母 $q$ 处 $\pi_A\in\mathcal O_K$ 的模 $p$ 像同时在 Cartan，且真乘法的 Frobenius 有 $\mathbf F_p$ 本征值，故模 $p$ 标量。写 $\pi_A=(a+b\sqrt{-d})/2$，其中 $0\ne b\equiv0\bmod p$（普通分裂好约化的非实范数 $q$ Frobenius），就有 $q\ge d p^2/4$。此 CM 来源见 [R1416 §5](R1416-original-adjacent-Mordell-mass-and-scalar-CM-Frobenius.md)。惰性分母的素理想范数是 $q^2\ge(2p-1)^2$。

对此范围的分裂素理想 $\mathfrak l\mid\ell$，两条曲线好且 $4\sqrt\ell<p$，故模 $p$ 同余的整数 Hasse 迹准确相等。令 $\pi_A=a+bJ$，$a,b\in\frac12\mathbf Z$，$b\ne0$ 且 $|2b|<p$。对两个模 $p^2$ Frobenius 作迹再除 $p$ 给 $0=\operatorname{Tr}(C\pi_A)=b\,\chi(\operatorname{Frob}_{\mathfrak l})$，故该 Artin 值零。惰性及分歧素理想在未分歧角色中被共轭固定，值也为零，$p$ 处已单独证明。遂得**所有**上述小范数整理想的 Artin 值为零。
四域原六标记还把这项小范数结论准确扩为
$$
       \operatorname{Norm}\mathfrak a<9p^2/4
       \quad\Longrightarrow\quad
       (\mathfrak a,N)=1,\qquad \chi(\operatorname{Art}\mathfrak a)=0 .
                                                                    \tag{AC.2a}
$$
对分裂的好 $\ell\nmid6p$，原 $F[6]\simeq A[6]$ 和 $i$ 使整迹之差被 $6p$ 整除。当 $\ell<9p^2/4$ 有 $4\sqrt\ell<6p$，故两迹准确相等。在上文 $\pi_A=a+bJ$ 中 $0<|2b|<3p/\sqrt d<p$，先前投影仍迫 Artin 值零。分裂分母 $\ge dp^2/4>9p^2/4$，惰性分母的素理想范数 $\ge(2p-1)^2>9p^2/4$；所以没有把坏处分支用作好迹。$2,3$ 已在原 $p$-Hasse 范围单付，不在残余特征等于水平因子的位使用模六 Frobenius。$d$ 及 $p$ 沿用各自局部证明，任何其它未分歧惰性素理想的共轭固定论证不变。§4 仍取 $Y=p^2/32$，以同时适用于 R157 的不同 Gaussian 来源。

## 3　同一射线商上的原始理想计数

四个 $K$ 类数一，单位为 $\{\pm1\}$。由反圆分性，模 $N$ 的射线角色杀有理标量类，故满射
$$
 J_N=(\mathcal O_K/N)^\times/(\mathbf Z/N)^\times
       \longrightarrow \mathbf F_p,\qquad
 |J_N|=\prod_{q\mid N}(q-\epsilon_d(q)).
$$
这里用类域论的主理想互反，局部商在分裂处分解为两乘法群除以对角群，在惰性处为 $\mathbf F_{q^2}^\times/\mathbf F_q^\times$。逆 Artin 约定将角色整体反号，核不变。$\omega(N)\ll_d p/\log p$ 且 $q\ge2p-1$ 给 $|J_N|\le2N$ 于大 $p$。证明 (AC.1) 时其实仅需在假定 $\log N\ll(\log p)^2$ 的反证子列上使用该容量；在那里由 $q\gg p$ 已同样给 $|J_N|\le2N$。

称整理想原始，若无任何 $(n)$，$n>1$ 有理整数，整除该理想。固定绝对常数 $C_0=10$，置 $x=N/C_0$。范数 $\le x$、与 $N$ 互素的全部原始主理想在 $J_N$ 的对应类各异：若 $(\alpha),(\beta)$ 同类，则模 $N\mathcal O_K$ 有 $\alpha\equiv t\beta$，$t$ 为有理标量单位。因而 $\alpha\bar\beta-\bar\alpha\beta\in N\mathcal O_K$。其复绝对值 $\le2x<N$；$\mathcal O_K$ 的非零元素因其整数范数，绝对值至少一。故差为零，$\alpha/\beta\in\mathbf Q^\times$，原始性迫两理想相等。在单位大于 $\{\pm1\}$ 的类数一域，应在射线商中除全局单位；若同类先以该单位乘 $\beta$，同一证明仍给**理想**相等。

对固定 $K$ 和全部实 $r\ge1$，范数 $\le r$ 的原始整理想数 $\ge c_d r$，全部整理想数 $\le C_d r$。举证：取 $\mathcal O_K$ 的固定整基，半径 $\sqrt r$ 圆内的格点数 $=c_Kr+O_d(\sqrt r+1)$，用基本平行四边形的边界计数即可。原始元即两整数坐标互素；在格点数（去零）上用 Möbius 反演到 $n\ll_d\sqrt r$，得到主项 $c_Kr/\zeta(2)$ 和 $O_d(\sqrt r\log(2r))$ 误差，再除固定单位数。小 $r$ 由单位理想补足。

## 4　按乘积自适应停止给常数二

取 $Y=p^2/32$，小范数核覆盖范数 $\le Y$ 的全部整理想。先在任何可能违背 (AC.1) 的序列取 $\log N\le 3(\log p)^2/\log\log p$，所以 $x\to\infty$。若 $x\le Y$，§3 给至少 $c_d x$ 个互异核类，与 $\#\ker\le2N/p$ 矛盾。下设 $u=\log x/\log Y>1$，
$$
 \delta=1/\log(u+3),\qquad T=\lceil u/(1-\delta)\rceil+1.
$$
令 $\mathcal L$ 是 $Y^{1-\delta}<\ell\le Y$ 中在 $K$ 分裂的有理素数，各固定一侧 $\mathfrak l_\ell$。它们均不除 $N$。固定模数算术级数素数定理给
$$
 M_Y=\sum_{\ell\in\mathcal L}\ell^{-1}\ \ge c_d'\delta .
$$
具体地，$\delta\log Y\to\infty$，$Y^{1-\delta}\to\infty$，故有 $\gg\delta\log Y$ 个整个包含在所取区间中的二倍段 $[z,2z]$。每段有 $\gg_d z/\log z$ 个分裂素数，各贡献 $\gg_d1/\log Y$。这里只有固定二次判别式的既有素数定理；例如 [Bennett–Martin–O'Bryant–Rechnitzer，*Explicit bounds for primes in arithmetic progressions*（2018），§1](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf)。无需随 $p$ 改变模数或把有界 $X$ 误当素数定理范围。

从空序列开始，每步以 $\ell^{-1}/M_Y$ 的概率选一个 $\ell\in\mathcal L$，允许重复，乘入它和所选的 $\mathfrak l_\ell$。令 $D$ 表示有理素数的乘积，**在首次 $D\ge x/Y$ 时停止**。这里 $x>Y$，停止前 $D<x/Y$，所以下一步得到的最后乘积满足 $x/Y\le D\le x$。每步增因子 $>Y^{1-\delta}$，总步数 $t\le T$。所有有限停止序列的概率之和一，因而
$$
 \sum_{\text{停止序列}}\frac1D
   =\sum_{\text{停止序列}}\Pr(\text{序列}) M_Y^t
   \ \ge\ \min(1,M_Y)^T.                                          \tag{AC.3}
$$
这只是有限加权计数，不作随机性假设，也不需要预先挑到指定个数的互异素数。

对每一停止序列，$r=x/D$ 在 $[1,Y]$。把其素理想乘积再乘一个原始整理想 $\mathfrak b$，$\operatorname{Norm}\mathfrak b\le r$；排除被已选各 $\bar{\mathfrak l}_\ell$ 整除的 $\mathfrak b$。每个排除集合至多 $C_d r/\ell$，若 $r<\ell$ 则空，因除该素理想后为范数 $\le r/\ell$ 的整理想。反证范围内 $T=O(\log p)$，所以 $T/Y^{1-\delta}=o(1)$；对每个序列至少剩 $c_dr/2$ 个尾理想。成品原始、范数 $\le x$、与 $N$ 互素，全部因子均属于小范数核。固定一个成品，范数 $>Y^{1-\delta}$ 的素因子出现总数（含重数）最多 $T$。其有序初段的取法因而至多 $\sum_{j=0}^T T!/(T-j)!\le e T!$，尾理想随之唯一。结合实际射线类注入和 (AC.3)，得到
$$
 \frac{2N}{p}\ \ge\ \frac{c_d x\,\min(1,M_Y)^T}{2e\,T!}.
                                                                        \tag{AC.4}
$$
这保留了所有首段长度及末个因子的大小；只用一个固定窄二倍区间并把每个素数都计一次 $\log Y$ 损失时无法得到同样的常数。

若 $u$ 有界，(AC.4) 已矛盾。若 $u\to\infty$，$T=(1+o(1))u$，而 $\log(1/\min(1,M_Y))=O_d(1+\log\log(u+3))$。取对数给 $\log p\le(1+o(1))u\log u$。若 $\log N\le(2-\epsilon)(\log p)^2/\log\log p$，则由 $\log Y=2\log p-\log32$ 得 $u\le(1-\epsilon/3)\log p/\log\log p$ 于充分大 $p$，与该不等式矛盾。由取子列论证也覆盖 $u$ 不具极限。这证明 (AC.1)。

同一节把 [R158 (158.2)](R158-small-gaussian-products-and-superpolynomial-support.md) 旧 Gaussian 解的 $\liminf$ 常数从一提升至二：此时 $N$ 换成 R157 的最小 Tate 支撑 $R$，其全小范数核见 R157 §5，局部因子 $q\ge4p-1$。§3 的类群容量除去全局单位后只会减小；原始**理想**已按这同一单位群识别。反证子列的 $|J_R|\le2R$ 按 §3 仅用 $\log R=O((\log p)^2)$ 得出，不向旧 Gaussian 分支移用四域的 $\log Z=O(p)$。
## 5　同一角色在标量 CM 邻素数的读数

设 $q$ 为 [R1416 §5](R1416-original-adjacent-Mordell-mass-and-scalar-CM-Frobenius.md)、R1417 的一个真实标量邻素数；更一般可取任一异于固定坏位和 $p$ 的分裂好素数，满足 $\bar F\simeq\bar A$ 几何同构、$j_0=j(A)\not\equiv0,1728\bmod q$，且 $A[p]$ 的算术 Frobenius 为 $\lambda I$，$\lambda\ne0$。$q\nmid N$。固定 $K$ 上一位 $\mathfrak q$，用这一位给出的实际 CM Frobenius，不把其号改成方便的生成元。写
$$
  \pi_{\mathfrak q}=a+p bJ,\qquad a,b\in\mathbf Z_p,\qquad
  a\bmod p=\lambda .
$$
在分裂好素数，其实 $a$ 及 $pb$ 均为半整数。取几何同构 $\phi:\bar F\to\bar A$；两曲线在 $\mathbf F_q$ 定义，Frobenius 只能把 $\phi$ 变为 $\pm\phi$。与原 $i$ 合成并在同一位专化的模 $p$ 算子是 $T=\phi\circ i^{-1}$。若是负号则 $T(\lambda I)T^{-1}=-\lambda I$，因 $p$ 奇而矛盾，故 $\phi$ 在 $\mathbf F_q$ 定义。取与原 $i$ 对齐的整模提升，利用好约化的素于 $q$ 挠专化得 $\widetilde T$。在相同的原 $A$ 格上，$\rho_F(\operatorname{Frob}_{\mathfrak q})=\widetilde T^{-1}\pi_{\mathfrak q}\widetilde T$。标量首项使 $\bmod p^2$ 的差只需真正的 $T\bmod p$。

按原 $A[p]=\mathbf F_{p^2} e_0$，把 $T$ 唯一写为 $x\mapsto h x+k x^p$。置 $D_T=h h^p-k k^p\ne0$，它是 $\mathbf F_p$-行列式。则实际读数为
$$
 \boxed{\displaystyle
 \chi(\operatorname{Frob}_{\mathfrak q})
   =-\frac{4 d\,b}{\lambda}\frac{k k^p}{h h^p-k k^p}
       \quad\text{于 }\mathbf F_p .}                               \tag{AC.5}
$$
确实 $C=(b/\lambda)(T^{-1}JT-J)$。以 $j=\sqrt{-d}\in\mathbf F_{p^2}$ 表示 $J$ 的乘法，$j^p=-j$；$T^{-1}(x)=(h^p x-kx^p)/D_T$。于是 $T^{-1}JT$ 的 $\mathbf F_{p^2}$-线性部分是 $j(h h^p+k k^p)/D_T$；反线性部分乘 $J$ 后作为 $\mathbf F_p$ 矩阵的迹仍为零（$x\mapsto m x^p$ 的矩阵迹为零）。取迹便得 (AC.5)。改变 $\phi$ 的共同号或左右乘 Cartan 不改变该比值。

当 $b\bmod p\ne0$，(AC.5) 读出完整的 Cartan 双陪集。确切地，令 $x_T=N(k)/N(h)\in\mathbf P^1(\mathbf F_p)-\{1\}$，包括 $h=0$ 的无穷点及 $k=0$ 的零点；显示的最后分数为 $x_T/(1-x_T)$（无穷点值为 $-1$）。左右乘 Cartan 不改此比，且它决定双陪集：两项都非零时左右乘后的 $k/h$ 比值可乘任意范数一元素 $z^{p-1}$，再用左乘配准 $h$；一项为零时直接配准。故除已知 $\pi_{\mathfrak q}$ 的实际标量外，$\chi$ 在这一个 $K$ 位的值与这一个标记轨参数互相确定。若换到另一 $K$ 位，应同时运输 Frobenius、$\phi$ 和原定向；此处没有把 $K$ 点当作 $\mathbf Q$ 点，也不多算 R1417 的两位质量。

还可以把 (AC.2) 与 (AC.5) 写成同一个有限域等式。选 $\pi^*\in\mathcal O_K$ 使 $(\pi^*)=\mathfrak q$；若所取实际 CM Frobenius $\pi_{\mathfrak q}$ 生成共轭素理想，则取 $\pi^*=\bar\pi_{\mathfrak q}$。这不改变 (AC.5) 中 $b$ 的定义。对每个 $\mathfrak l\mid N$，置 $Q_{\mathfrak l}=\operatorname{Norm}\mathfrak l$ 并选同一几何嵌入运输 $\zeta_p$ 及原 $v_{\mathfrak l}$。有 $p\mid Q_{\mathfrak l}-1$：分裂分母给 $q\equiv1\bmod p$；惰性分母用 $Q_{\mathfrak l}=q^2$ 及原 $q\equiv\pm1\bmod p$。故局部含 $\mu_p$。用 $\log_{\bar\zeta}$ 表示有限域 $\mu_p$ 到 $\mathbf F_p$ 的离散指数，约定局部互反把一致化元送到算术 Frobenius。则
$$
 -\frac{4d\,b}{\lambda}\frac{N(k)}{N(h)-N(k)}
 =
 \frac{6[e_0,Je_0]_A}{\mu a_0}
 \sum_{\mathfrak l\mid N}
   v_\ell Z\ N_A(v_{\mathfrak l})\,
   \log_{\bar\zeta}\!\left(
      (\pi^*\bmod\mathfrak l)^{(Q_{\mathfrak l}-1)/p}\right)
   \quad\text{于 }\mathbf F_p,\qquad \mathfrak l\mid\ell .
                                                                    \tag{AC.6}
$$
求和按每个 $K$ 素理想一次，不作绝对高度的半权归一。为核号，对局部单位 $u$ 定义 $(a,b)=\operatorname{rec}(b)(\sqrt[p]a)/\sqrt[p]a$。一致化元 $\varpi_{\mathfrak l}$ 的算术 Frobenius 在单位的未分歧 $p$ 次根上给 $(u,\varpi_{\mathfrak l})=\bar u^{(Q_{\mathfrak l}-1)/p}$，右侧按 Teichmüller 提升看作 $\mu_p$。此符号双乘且交替：$p$ 奇时 $\sqrt[p]a$ 的范数为 $a$（平凡扩张直接成立），故 $(a,a)=1$，于是 $(\varpi_{\mathfrak l},u)=(u,\varpi_{\mathfrak l})^{-1}$。由此
$t_\zeta(\operatorname{rec}_{\mathfrak l}u)=-\log_{\bar\zeta}(\bar u^{(Q_{\mathfrak l}-1)/p})$。
对 $\pi^*$ 作全局主互反，$\mathfrak q$ 的未分歧贡献为 $\chi(\operatorname{Frob}_{\mathfrak q})$，其余非分母单位贡献零，复无穷位也为零。将局部和移到另一边给 (AC.6) 的正号。$\pi^*$ 的单位选择 $\pm1$ 对奇 $p$ 无影响。

整体把 $\zeta$ 换成 $\zeta^r$ 时，Weil 指数及有限域离散指数各乘 $r^{-1}$，$N_A(i(P))$ 乘 $r^2$，真实 $\mu$ 不变。若只改变同一个 $K$ 位的几何延拓，比较元在 $G_K$，设其作用于 $A[p]$ 为乘 $a$、而 $n=N(a)$ 为分圆乘子。以新嵌入等于旧嵌入复合该元的记号，原标签变为 $a^{-1}n v$，因新局部 $\zeta$ 是原局部 $\zeta^n$。标签范数乘 $n$ 而离散指数乘 $n^{-1}$；故逐项不依赖该延拓。此式把原全部分母的同一物理惯性读数同一个原邻标记相等，不断言右边对于不同邻素数独立。

若 $p\mid b$，则 $\pi_{\mathfrak q}$ 在 $A[p^2]$ 上仍为标量，(AC.5) 给零，对该位的标记轨没有区分。因 $\pi_{\mathfrak q}=(A_1+B_1\sqrt{-d})/2$，$0\ne B_1\in p^2\mathbf Z$，该分支必有 $q\ge d p^4/4$。本文没有证明这批素数在实际邻项中的质量为小量。R1417 的许多标记轨和 (AC.1) 的原分母根基约束现由同一反圆分角色相连；仍缺迫其射线取值与实际轨不容的上界或非消失定理。全篇为纸证。


## 原来源及 root 核验

root 亲读 R1336 §2 的全部坏位及真实 \(-v_qj(F)=6p\,v_qZ\)，R1411 §3 的 \(p\nmid Z\) 与原高度界，R157/158 的完整 Gaussian 旧证明，以及 R1417 的同一 CM 标记轨。外部来源亲读 Volkov §2.2.1 的 \(D_c^*(1;0)\)、Proposition 2.7，Berger 导言的 \(D_{2,0}\) 与 \(\operatorname{ind}(\omega_2)\)，BMOR Theorem 1.3 的固定模数全误差界；没有以摘要代正文。

局部原标记整提升、\(d\) 处双不变量为零、AC.2 秩一迹的真实 Weil 乘子和非零性、模六阈值中的全部坏位均独立纸核。根基计数保留 \(x\le Y\)、有界 \(u\)、增长 \(u\) 三种范围；每个停止序列的尾理想下界及同一成品至多 \(eT!\) 次的计数逐项核。AC.5 使用 \(\widetilde T^{-1}\pi\widetilde T\) 的真实方向，AC.6 以算术 Frobenius 的局部互反核对正号，两个 \(K\) 位、所有原标签与根单位运输均保留。未执行数学程序；没有把根基下界或 \(p^2\) 标量素数下界冒作全局排除。
