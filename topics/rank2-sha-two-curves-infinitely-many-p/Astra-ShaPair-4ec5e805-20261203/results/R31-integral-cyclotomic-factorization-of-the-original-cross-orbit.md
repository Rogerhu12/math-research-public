# R31. 原两标记混合圆分轨道的整分解与两个准确特化

**状态：已证明；属于中间进展，尚未证明原通常主部的无穷素数有限性。**

本条使用本会话 R15、R24 的原函数与范数，以及会话 Astra-2Sha-a091f83b-20261203 的 R31（两个指定 positive cyclotomic primitives、Solomon 核基）。为避免同号混淆，以下把后者写为“#16 R31”。令
$$
K=\mathbf Q(i),\quad D=137\cdot219,\quad M=\mathbf Q(\sqrt D),\quad
J=\mathbf Q(\sqrt{-D}),\quad B=KM,
$$
$\eta=\chi_M,\nu=\chi_J,\iota=\chi_K$，故 $f_\eta=4D,f_\nu=D,\eta\nu=\iota$。取充分大的 $K$-惰素数 $p\nmid2D$，$q=p^m,m\ge1$，保留 R15 的字面原函数
$$
H(z)=\prod_P R_{219}(P-z)^{m_P},\qquad H(0)=U=\epsilon^{-15360}.
$$
这里 $m_P$ 为原 $R_{137}$ 除子，$\epsilon$ 是 R15 已固定的 $M$ 基本单位。取相同复标记的 primitive 点 $X_m=\beta/q$，置
$$
F_m=B(E_1[q]),\quad C_m=B(\mu_q),\quad
 e_m=N_{F_m/C_m}H(X_m).
$$
R24 的 $h_K=1$、full primary CRT 与 $3,73,137$ 处分歧给
$\operatorname{Gal}(F_m/B)=(\mathcal O_K/q)^\times$，到
$\operatorname{Gal}(C_m/B)=(\mathbf Z/q)^\times$ 的商为 norm。

所有 $H(gX_m)$ 都是数域单位。在任一有限处作潜在好约化扩张后，$H$ 每个差标记都含原 $137$、$219$ 的奇扭主部；任一剩余特征至少留下一个不同于该特征的非零主部，不会被 $p$-primary 点抵消。因此 $O$ 与 $gX_m$ 的截面都避开水平除子。好模型上的竖直常数由 $H(0)=U$ 的零估价确定为零。下文所有范数因此在真正的单位格上进行。

## 1. 完整 Fourier 恒等式

若 $\theta$ 为模 $q$ 的 primitive Dirichlet 角色，以 $\lambda,\mu$ 为 $\eta,\nu$ 的排列，使 $\lambda\theta$ 偶、$\mu\theta$ 奇，则
$$
\begin{aligned}
 &\sum_{g\in(\mathcal O_K/q)^\times}\theta(Ng)\log|H(gX_m)|^2\\
 &=16\bigl(2+\theta(2)^{-1}\bigr)\theta(D)^{-2}L(0,\mu\theta)
 \sum_{v\bmod f_\lambda q}\lambda(v)\theta(v)
             \log|1-\zeta_{f_\lambda q}^{,v}|.                 \tag{1}
\end{aligned}
$$

证明如下。R15 的原差除子 CRT 和 Green 归一化在任意 $z$ 给
$$
\log|H(z)|^2=8\chi(\bar\lambda_2)
 \sum_{r\bmod D}\chi(r)
 \{G(z-\beta r/D+T_0)-G(z-\beta r/D)\},
$$
其中 $\chi(r)=(Nr/D)$、$\lambda_2=(1+i)^3$、$\chi(\bar\lambda_2)=-1$，
$\rho=1+i$ 的核是 $O,T_0$。两边除子相同，R15 (9)–(10) 在 $z=0$ 的值消去加法常数。原差除子与 $H(0)$ 又给 $H\circ[i]=H$。复共轭同时把两原 $R_d$ 拉回 $[-i]$，所以 $cH=H$。在上述 norm 轨道上共轭保持 norm 商，故 $e_m$ 是实单位；$\operatorname{Gal}(B/K)$ 以 $\eta$ 作用。

置 $n=Dq,\Psi(r)=\chi(r)\theta(Nr)$。换标 $r'=Dg-qr$ 给独立因子 $\theta(D)^{-2}$。由
$G(z)+G(z+T_0)-G(\rho z)$ 为常数及 $\sum\Psi=0$，dyadic 差因子为
$$
\Psi(\rho)^{-1}-2=-\theta(2)^{-1}-2.
$$
以 $e^{2\pi i\operatorname{Re}(r)/n}$ 定向的 Gaussian Gauss 和记为 $\tau_K(\Psi)$。Green Fourier 系数给
$$
\sum_{r\bmod n}\Psi(r)G(\beta r/n)
 =-\frac4\pi\tau_K(\Psi)L(1,\eta\bar\theta)L(1,\nu\bar\theta).       \tag{2}
$$
$\Psi$ 是本原角色；非单位频率的加性变换零，单位频率给逆角色乘 Gauss 和。系数 $4$ 是四个 Gaussian 单位。理想角色 $L$ 分解为两 Dirichlet $L$；此处保留 $2$ 处的 $\nu\theta$ 因子，因为 $\Psi(\rho)=\nu(2)\theta(2)$。可先在绝对收敛域写二次型 Epstein 和，再延拓到 $s=1$；非平凡周期角色的 theta 衰减使所得值等于 Green Fourier 的热核极限。

CRT 与 R15 已算的 $\tau_{K,D}(\chi)=D$ 给
$$
\tau_K(\Psi)=D\theta(D)^2\tau_{K,q}(\theta\circ N).
$$
一维 Fourier 反演及配方给
$$
\begin{aligned}
\tau_{K,q}(\theta\circ N)
 &=\tau(\bar\theta)^{-1}
   \sum_{u\in(\mathbf Z/q)^\times}\bar\theta(u)
       e_q(-1/(4u))g_q(u)^2\\
 &=(-1)^m\theta(4)\tau(\theta)^2.
\end{aligned}
$$
这里 $g_q(u)^2=(-1)^m q$；换 $v=-1/(4u)$ 并用
$\tau(\theta)\tau(\bar\theta)=\theta(-1)q$ 即得第二行。另一方面，
$$
\tau(\eta\theta)\tau(\nu\theta)
 =\eta(q)\nu(q)\theta(4D^2)\tau(\eta)\tau(\nu)\tau(\theta)^2,
$$
$\tau(\eta)=2\sqrt D,\tau(\nu)=i\sqrt D,\eta\nu(q)=(-1)^m$。因此 Gaussian 和与两 Dirichlet 和的比恰为 $1/(2i)$。

对偶角色 $A=\lambda\theta$，Fourier 展开给
$$
\sum A(u)\log|1-\zeta^u|=-\tau(A)L(1,\bar A).
$$
对奇角色 $B'=\mu\theta$，同一 $\log(1-\zeta)$ 的虚部给
$\tau(B')L(1,\bar B')=i\pi L(0,B')$。把所有因子相乘即得 (1)。$q=1$ 的同一计算给
$$
48L(0,\nu)\log t_{4D}=\log|U|^2,
$$
其中 $t_{4D}=\epsilon^{-16}$，与 R15 和 #16 R31 的原规范吻合。

## 2. 有界整群环中的实际单位分解

令 $A_m=(\mathbf Z/q)^\times$，$[u]$ 表示固定 $B$、把 $\zeta_q$ 送至 $\zeta_q^u$ 的算术作用。定义
$$
\begin{gathered}
c_{\lambda,m}=\prod_{\substack{v\bmod f_\lambda q\;(v,f_\lambda q)=1\\v\equiv1\pmod q}}
       (1-\zeta_{f_\lambda q}^{,v})^{\lambda(v)},\qquad
 e_\pm=\frac{1\pm[-1]}2,\qquad \mathcal L_m=8(2+[2])[D]^2,\\
\mathcal S_{\mu,m}=-\frac1{f_\mu q}
 \sum_{\substack{1\le v\le f_\mu q\\p\nmid v}}v\mu(v)[v]^{-1}.
\end{gathered}
$$
每个 $\mathcal S$ 坐标内的 $\sum_{v\equiv a\bmod q}\mu(v)$ 都为零，故其分子被 $q$ 整除。把 $m+1$ 层下推到 $m$ 层，剩余差是 $(p-1)/2$ 乘同一零和，因此 $\mathcal S_\mu$ 是整有界测度。$c_{\lambda,m}$ 是真 norm-compatible 圆单位；$e_m$ 的兼容性来自 $[p]$ 的完整核及字面函数范数 $\operatorname{Nm}_{[p]}H=H$。

以加法书写单位群，每一层都有
$$
 e_m=\mathcal L_m
   \bigl(e_+\mathcal S_{\nu,m}c_{\eta,m}
          +e_-\mathcal S_{\eta,m}c_{\nu,m}\bigr)
       \quad\text{in }\mathcal O_{C_m}^{\times}\otimes\mathbf Z_p.       \tag{3}
$$
确实，$\theta$ 加权对数变换把 $[u]$ 送到 $\theta(u)^{-1}$，所以 $\mathcal S$ 的本原读数是 $L(0,\mu\theta)$。单位对数用 $\log|\cdot|$，不是 (1) 的平方绝对值，因而系数是 $8$。正导子的旧角色按真范数兼容性降到其本原层。平凡角色下，左边原始层的全范数为
$\operatorname{Nm}_{[p]}H(O)/H(O)=1$；右边底层含
$(1-\eta(p))(1-\nu(p))=0$。

两边对 $\operatorname{Gal}(B/K)$ 都为 $\eta$ 型，在整体复共轭下都为实；圆单位的可能根单位因子由
$1-\zeta^{-v}=-\zeta^{-v}(1-\zeta^v)$ 控制。故 $A_m$ 的全部 Fourier 读数决定所有复嵌入下的对数，单位定理给有理系数恒等式。两边系数分母与 $p$ 互素，$B\cap K(\mu_{p^\infty})=K$，$\eta$ 分量又没有 $p$ 主根单位，因此 (3) 是写明的整式。

## 3. #16 R31 的全部核基及准确倍数

设 $\eta(p)=1$，于是 $\nu(p)=-1$。从 $q=p^{n+1}$ 层向 $KM_n$ 作范数，其中 $M_n=MQ_n,[Q_n:\mathbf Q]=p^n$。奇分量消失；所得元素确实属于 $M_n$，因为 $p$ 部分的 $[-1]$ 已入范数核，而整体共轭固定该元素。这里把 $KM_n$ 中的元素识为 $M_n$ 的元素，**不再作一次 $KM_n/M_n$ 范数**。

#16 R31 的 $c_\infty$ 是 $c_{\eta,m}$ 同塔范数的 $960$ 倍。因此这个字面椭圆单位系统等于 $h_\infty c_\infty$，其中
$$
h_\infty=\frac{8(2+[2])[D]^2\mathcal S_\nu}{960},\qquad
h_\infty(1)=\frac{24(1-\nu(p))L(0,\nu)}{960}=2.                       \tag{4}
$$
使用 R15/#16 R31 已登记的 $L(0,\nu)=h(J)=40$。当 $p\nmid960$ 时，$h_\infty$ 为 pro-$p$ 圆分整群环的单位。

按 #16 R31 的 $(\gamma-1)z_\infty=l_\gamma c_\infty$，对本系统的 Solomon 商可取 $h_\infty z_\infty$，中心恰为 $2z_0$，指定 $w$ 估价为 $2\log_pU\ne0$。若另作 $KM_n/M_n$ 的数域范数，已在 $M_n$ 的元素被平方，中心才会变成 $4z_0$。#16 R31 所需 $\Xi_p$ 是模 $Lz_0$ 的原系数；本计算识别了完整 indeterminacy，并没有求出商中的中心差。逐 $\gamma$ 的两侧 Weil 互反给相同的 $e_m$，若同时用本刚化，二者中心同为 $2z_0$，差为零。

## 4. 逆 Tate 权的实际非零投影

在含 $\mu_q$ 的满圆分层作 Kummer，张量统一的
$t_q^{-1}=\zeta_q^{\otimes-1}$，再 corestrict 到基域并取极限。这把对单位输入的 $[u]$ 送为 $u$：在同一 corestriction 下把 $t_q^{-1}$ 的标量反向移动即可检验。因此是 (1) 的 $\theta=x^{-1}$ 特化，(3) 只留奇分量，而 $\mathcal L$ 特化为 $32D^2$。

$\mathcal S_\eta$ 的读数为 $L_p(1,\eta)$。对 Teichmüller 角色 $\omega$ 和任一 $p$-power 有限角色 $\varphi$，取 $\theta=\omega^{-1}\varphi$，其 Fourier 值为
$$
L(0,\eta\omega^{-1}\varphi)=L_p(0,\eta\varphi).
$$
有界 KL 测度由这些有限 Fourier 值唯一确定，继而令 $\varphi(x)=\langle x\rangle^{-1}$ 正是 $s=1$。Leopoldt 公式（Shiratani 1974, p.59）给
$$
 L_p(1,\eta)=-\left(1-\frac{\eta(p)}p\right)
            \frac{\tau(\eta)}{4D}\log_p t_{4D}\ne0,
 \qquad t_{4D}=\epsilon^{-16}.                                      \tag{5}
$$
这里非挠代数单位的 $p$ 进对数非零，按 R15 的原单位归一化。

把 $c_{\nu,m}$ 的同一 twist 记为 $c_{0,\nu}^{\mathrm{un}}$。它是
$H^1(\mathbf Q,\mathbf Q_p(\nu))$ 中的非零类。为核准这个特定系统而不是只用一维数判断，Huber–Kings Definition 3.1.2 在 $\zeta_{Dq}$ 处使用同一 $1-\zeta_{Dq}$，其 $t_q=\zeta_{Dq}^D=\zeta_q$；乘 $t_q^{-1}$ 后作 corestriction。上述未归一 tame 权与其归一 $\nu$ 投影只差原 tame 阶的非零有理标量。Definition 3.1.6、Corollary 3.2.7 和 Lemma 3.3.1 的证明，取其参数 $r=1,\chi=\nu$（奇），给
$$
 c_0=\left(1-\frac{\nu(p)}p\right)\widetilde c_0,
$$
而 $\widetilde c_0$ 的 $\exp^*$ 由 $L(\nu,1)\ne0$ 给出。
当 $\eta(p)=-1$，此 Euler 因子是 $1-1/p$，(5) 的是 $1+1/p$；另一支次序交换。乘积总是 $1-p^{-2}\in\mathbf Q_p^\times$，这里没有把它称为整单位，也没有误用权一因子 $1-\chi(p)$。

故字面原混合椭圆单位的这次特化为
$$
32D^2L_p(1,\eta)\operatorname{res}_{K/\mathbf Q}
              c_{0,\nu}^{\mathrm{un}}
       \ne0\quad\text{in }H^1(K,\mathbf Q_p(\eta)).                   \tag{6}
$$
因为 $\nu|_{G_K}=\eta|_{G_K}$，且有理系数的二次 restriction 单射。R22 的类域计算把此 $\mathbf Q$ 分量识别为实际 $J$-反圆分线 $\mathbf Q_p s_J$。本节是完整奇 tame component 的权零特化；第3节是偶 component 的权一特化。二者都没有替换 #16 R31/R33 两指定 moving primitives 的差。

## 原文定位

K. Shiratani, *On certain values of p-adic L-functions* (1974), p.59，[原PDF](https://www.jstage.jst.go.jp/article/kyushumfs/28/1/28_1_59/_pdf)。A. Huber and G. Kings, *Bloch–Kato conjecture and main conjecture of Iwasawa theory for Dirichlet characters*, Duke Math. J. 119 (2003), Definitions 3.1.2, 3.1.6, Corollary 3.2.7, Lemma 3.3.1 的证明，[原PDF](https://arxiv.org/pdf/math/0101071)。本条的原单位、相同标记和规范则以本会话 R15/R24 及 #16 R31 为准。
