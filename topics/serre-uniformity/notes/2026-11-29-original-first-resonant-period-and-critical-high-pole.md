# O4 工作续接：原首共振周期的 Cartier 读数与临界最高极部

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route / root / o2_gaussian_resume。

本札继续同一个原最高纯型、原 target 周期和原实际 Cartier 算子。新增的有限行是
$$
[t^{p+1}]\frac{T}{A}=A_1\bigl((\mathsf Q-1)T\bigr)(1).
$$
它包含原 Gauss 首共振的完整 carry，并由原 target 的有限 PD 比较识别到临界 normal 的最高极部。临界有限角仍有第二条低极线；本札不确定其实际系数，不把临界 Abel 列或原共同根宣称已解决。

## 1. 同一个标记曲线与 global finite period

保持
$$
p=12g-1=6n+5>37,\quad n=2g-1,\quad
m=3n+2,\quad q=(p+1)/3=2n+2,\quad h=2n+1,
$$
$$
r=1-b^3,\quad A=bQ(b^3),\quad A_1=A(1)=-Q_0.
$$
这里 $q$ 是整数，$\mathsf Q$ 才是原实际 Lie/Cartier 算子。

沿 R1275、R1394 的同一标记，取
$$
E':b^3+z^3=1,\qquad Q'=(1,0),\qquad
\omega=\kappa_E\,dz/b^2,\qquad \kappa_E^p=-\kappa_E,
$$
$$
f_1=zA/A_1,\qquad
C(z^3)=\sum_{j=0}^{h}
 \frac{(1/6)_j^2}{(2/3)_j\,j!}\,z^{3j},\qquad
t=f_1/C.
\tag{CP.1}
$$
$C$ 是已付的 global finite Gauss 函数；不声称它在无限盘上是一个水平解。记其最高系数为 $c_h$。

R1394 (1394.6) 的准确 Wronskian 为
$$
d(C/f_1)=-\frac{\mathcal P}{\kappa_Ef_1^2}\omega,\qquad
\mathcal P=1+\frac{3c_h}{4Q_0}
   \int_0^{z^3}x^hQ(x)\,dx.
$$
因此
$$
dt=\frac{\mathcal P}{\kappa_E C^2}\omega,\qquad
\mathcal P=1+\rho_1 z^{p+1}+O(z^{p+4}),\qquad
\rho_1=\frac{3c_h}{4q}.
\tag{CP.2}
$$
所有积分分母是单位。首共振项 $\rho_1$ 保留，不能先令 $\mathcal P=1$。

## 2. 真正的 Cartier 算子及其半线性

原 Igusa 曲线和高 PS 微分为
$$
I:u^m=r^{n+1}A,\qquad
\beta_T=\frac{uT}{rA}\,db,\qquad
T\in\mathscr T=k[b^3]_{\le n}\oplus b^2k[b^3]_{<n}.
$$
定义原绝对 Cartier 系数算子 $\mathsf C$，使
$C_{\rm abs}\beta_T=\beta_{\mathsf C T}$。这是 $p^{-1}$-半线性的算子。R1229、R1316 的原实际字典是
$$
\mathsf Q=\mathsf C\circ\sigma_{\rm coeff},
\tag{CP.3}
$$
其中 $\sigma_{\rm coeff}$ 只作用于外部系数。其有限系数矩阵在 $\mathbf F_p$ 中，不能把半线性 $\mathsf C$ 本身认作线性 $\mathsf Q$。

为核全部常数，在实际 tame 公共覆盖上置 $\upsilon=u/z$。有
$\upsilon^m=A_1f_1$，从而
$$
\beta_T=-\frac{\upsilon^p zT}{\kappa_E A_1^3f_1^3}\omega.
$$
由 Cartier 与可分 tame 拉回相容，及 $\kappa_E^{1/p}=-\kappa_E$，比较原输出 $\beta_{\mathsf C T}$ 得
$$
C_{\rm abs}\!\left(\frac{zT}{f_1^3}\omega\right)
=-A_1^3\,\frac{\mathsf C T}{A}\,\omega.
\tag{CP.4}
$$
所以若 $\mathscr R_T=T/A$，准确有
$$
C_{\rm abs}\!\left(
 \frac{\mathscr R_T}{\kappa_Ef_1^2}\omega\right)
=\frac{A_1^2}{\kappa_E}
 \frac{\mathsf C T}{A}\,\omega.
\tag{CP.5}
$$
这一步中的正号来自 $\kappa_E$ 的真实逆 $p$ 次相位。

## 3. 首共振系数和真实 logarithmic 边界

因为 $t$ 是 $Q'$ 的一次参数，(CP.2) 给
$$
[t^{p+1}]\mathscr R_T
=\operatorname{Res}_{Q'}
 \left(\frac C{f_1}\right)^p
 \frac{\mathscr R_T\mathcal P}{\kappa_Ef_1^2}\omega.
\tag{CP.6}
$$
对 $\mathcal P$ 的常数一项，使用局部 Cartier 留数恒等式
$\operatorname{Res}(g^p\xi)
=(\operatorname{Res}(g\,C_{\rm abs}\xi))^p$。
由于 $C/f_1=z^{-1}+O(z^2)$、$\omega=\kappa_E(1+O(z^3))dz$，(CP.5) 得其贡献
$$
\bigl(A_1(\mathsf C T)(1)\bigr)^p.
$$
对 $\mathcal P-1$，只有 (CP.2) 中首项能产生留数，贡献恰为
$\rho_1 T(1)/A_1$。于是
$$
[t^{p+1}]\mathscr R_T
=A_1(\mathsf C T)(1)^p+\rho_1\,T(1)/A_1.
\tag{CP.7}
$$

现在用原边界确定 $\rho_1$。形式输入 $T=A$ 对应 R1394 §7 的整个 logarithmic 微分
$\beta_{\rm bd}=u\,db/r$；其绝对 Cartier 准确固定，故这个函数域公式中 $\mathsf C A=A$。它不必属于实际 new 空间，这里只使用同一个已付的 logarithmic 边界。代入 (CP.7)，左边是 $[t^{p+1}]1=0$，所以
$$
\boxed{\qquad \rho_1=-A_1^2=-Q_0^2.\qquad}
\tag{CP.8}
$$
亦可不扩写 $\mathsf C$ 的定义域，而直接以 R1275 的
$C_{\rm abs}(\omega/f_1^2)=-Q_0^2\omega$
对 $\mathscr R_T=1$ 重复上述留数计算，得到同一等式。因此 (CP.8) 不是一次未经证明的超几何取值。

因原 $\mathsf C$ 矩阵在 $\mathbf F_p$ 中，且评价点 $b=1$ 为 $\mathbf F_p$ 点，对一般外部系数有
$(\mathsf C T)(1)^p=(\mathsf Q T)(1)$。综上：
$$
\boxed{\qquad
[t^{p+1}]\frac{T}{A}
=A_1\bigl((\mathsf Q-1)T\bigr)(1).
\qquad}
\tag{CP.9}
$$
右边是原 $k$-线性行。没有对外部 $T$ 再取一次 Frobenius，也没有引入另一个 $Q^2$ 或 raising 算子。

## 4. 这个系数确由原 target 的有限 PD jet 决定

R1198 §2.1 的有限比较可在本处使用
$$
S=k[v]/(v^p).
$$
理想 $(v)$ 有明确 nilpotent divided powers：$j<p$ 时
$\gamma_j(v)=v^j/j!$，$j\ge p$ 时为零；全部 PD 关系中越界的乘积落在 $(v)^p=0$。水平 Taylor 运输的每个所读系数只除以 $1,\ldots,p-1$。这里以该有限 PD 评价读取 jet，不声称越过最后 PD 阶后存在无限的普通水平解。

同一个 target framing 和实际 opposite line 的函子性保持 R1198 的方向。target ratio 的字符与原 $u'$ 相同，阶为 $p+1$；在次数 $1,\ldots,p-1$ 中仅一次项可以出现。因此原实际 target 坐标和 (CP.1) 的有限周期，以原一次单位比较后相合模 $(u')^p$。

原 CM 的几何 $\mu_3$ 和六标记运输在此也必须一起保留。它在 target 的 good fine 参数 $v$、原 $u'$ 和 $t=f_1/C$ 上有同一个非平凡字符，故二者比较仅有 $1\bmod3$ 次数。由于 $p\equiv2\bmod3$，在已知模 $(u')^p$ 之后，次数 $p,p+1$ 亦被字符排除，首误差至少为 $(u')^{p+2}$。这一论证使用的实际 CM 稳定子、同一个零截面及严格 eigenparameter，正是前一 next-p note §6.1 所逐箭头支付的来源，在 target 上按 R1198 的 Frobenius 方向运输。

对两 natural deck 的任意 $T$，$T/A$ 在 $v=0$ 是 $v^3$ 的级数，导数至少二阶零。因此上述坐标误差不能影响 (CP.9)。这不仅是另选一个方便参数后的系数身份。

还要核原 centre 输入。保持 R1206 的实际 primitive
$$
f_T=\frac r u(T/A)'_b.
$$
在 R1209 的原 CM frame 中，
$t=c_1W^m$、$u=\tau W^{m+1}K(t)$。
由 $u^m=v^{m+1}A$、$t=vG/C$ 得
$K=(GC)^{-1}$ 至本次所需精度；准确差的首项来自 $C^p-1$，至少为 $v^{3p}$。同一 Wronskian (CP.2) 因而给
$$
f_T=-\tau^{-1}W^{-m-1}\,
 t\mathcal P\,\partial_t(T/A)
$$
至读取 $t^p$ 的充分精度。直接微分并用 $1/m=-2$ 得
$$
\mathcal E_{\mathscr DT}
=-t\mathcal P\,\mathscr R_T''
 -(2\mathcal P+t\mathcal P')\mathscr R_T'.
$$
由于 $\mathscr R_T'=O(t^2)$ 而 $\mathcal P-1=O(t^{p+1})$，所有 carry 修正均始于 $t^{p+3}$。故
$$
\boxed{\quad
e_{q-1}(\mathscr DT)
=-(p+1)(p+2)[t^{p+1}](T/A)
=-2A_1\bigl((\mathsf Q-1)T\bigr)(1).
\quad}
\tag{CP.10}
$$
这里 $\mathscr D=r\partial_b^2-4b^2\partial_b-9b/4$，仍是原返回算子。式 (CP.10) 不是把高 Gauss 共振 carry 忽略：carry 已在 (CP.7)–(CP.9) 中准确支付。

## 5. 临界有限角和所确定的最高 pole

本节的 $\Omega_T$ 是原实际高 PS 提升经 $\pi_0^{-p}U_m$ 返回的微分。负分量 $T\in b^2k[B]_{<n}$ 沿 R1204/R1209；正分量 $T\in k[B]_{\le n}$ 沿 R1214.3、.4、.19，完整首中心同样是 $S=-3\gamma^2\mathscr DT$。R1214.12–.17 在本节指定的 $b=1$ 支逐项锁定了与 R1209 相同的 $c_1,\tau$ 和 good CM frame；其它 $b=\xi$ 分支的额外 deck 字符仍按 R1213 运输。下式只在这个指定支读取，未将它移作无标记的共同标量。

原下一 $p$ 层次数 $i=n+1$ 对应 $\Omega$ 的 normal
$$
N=mp<e_0.
$$
R1202 的完整空间为
$$
M_p=\operatorname{Sym}^{p^2-3}(k^2)\otimes\det^{1-m},
$$
其 $E_m$ 角有两维。固定原 Weil 分支，保持
$$
U^2=V^{p+1}+A_t,\quad c=2\sqrt{A_t},\quad
\eta=dV/(2U),\quad
\mathcal D V^p=U^p-c^{p-1}U.
$$
以下形式按 R1202 的同一 determinant 角色运输到全部分支；在固定分支的物理表达为
$$
\omega_0=\mathcal D V^{m-1}\eta,\qquad
\omega_1=c^{p-3}UV^m\eta.
\tag{CP.11}
$$
第一条由原 $E_m$ 最高 generic 线乘同一个 $G$-invariant Dickson 多项式得到。第二条的低因子
$\operatorname{Sym}^{2p}\otimes\det^{m-1}$
有恰一维 $N$-固定空间：两个 Cartan 指数是 $m,3m+2$，由 normalizer 互换，固定向量为 $UV^m$。具体地，R1202 §2.1 的同一 Dickson 过滤在这里有首 quotient 的两个组成因子 $\operatorname{Sym}^2\det^{m-1}$ 和 $\operatorname{Sym}^{p-3}\det^{m+1}=W_{m-1}$，以及一次 Dickson 后的 terminal $\mathrm{St}\det^m$。首个因子没有 Cartan 固定向量，terminal 的 Cartan 固定线在 normalizer 交换陪集下取负（$p\equiv3\bmod4$）；仅原共同 $W_{m-1}$ 有一个 $N$-固定方向。因 $|N|$ 是 $p$ 单位，取固定向量 exact，$E_m$ 在该共同方向上为恒等，故这条完整 $N$-固定线确被 $E_m$ 固定。两条显然独立，正好占满临界角。

写实际完整临界系数为
$$
\Omega_T^{[mp]}=\alpha(T)\omega_0+\beta(T)\omega_1.
\tag{CP.12}
$$
在原无穷分支，
$\omega_0$ 的首项为 $\tfrac12 V^{mp-2}dV$，
而 $\omega_1$ 只有更低 pole。原首 centre 层
$\pi_0 S\,db/(uA)$、$t=c_1W^m$、$W=\pi_0V$
给这一最高项的系数
$$
\frac{mc_1^{p+1}}{\tau}\,e_{q-1}(S).
$$
R1202 的完整 normal–pole 界排除更高 centre normal 对这个最高 pole 的贡献。因此
$$
\alpha(T)=\frac{2mc_1^{p+1}}{\tau}\,e_{q-1}(S).
$$
对原实际返回 $S=-3\gamma^2\mathscr DT$，使用
$c_1^{p+1}=A_1^{-2}$、$\tau=4A_1$ 及 (CP.10)，得到
$$
\boxed{\qquad
\alpha(T)=\frac{3m\gamma^2}{A_1^2}
             \bigl((\mathsf Q-1)T\bigr)(1).
\qquad}
\tag{CP.13}
$$
这只确定实际两维系数的一条。

在 $Q$ 的原 $V$ 参数中，直接由 (CP.11) 得
$$
[V^m\,dV]\omega_0=-c^{p-3},\qquad
[V^m\,dV]\omega_1=c^{p-3}/2.
$$
source 的全模 $p$ 立方式和其长度 $q$ 的间隙使临界 Abel 槽为
$$
\frac{\lambda_0^{-n-1}c^{p-3}}{m+1}
 \left(\frac{\beta(T)}2-\alpha(T)\right)
\tag{CP.14}
$$
再乘原同一个整格自然评价常数。没有额外的分歧三倍：本式直接积分
$V^m dV$，且 $V^{m+1}=t_D^{n+1}$。

第二条 $\beta(T)$ 尚须从原微分的完整几何确定。若反用
$\Omega_T=\pi_0^{-p}U_m\Psi_T$，所需输入 normal 为
$mp+p=e_0+m+1$，已超出原 affine 模 $p$ 常数模型。故不能以
$\overline U_m=0$ 或两个形式都是 exact 就将 (CP.14) 设为零。本札不作这种推断。

## 来源和当前边界

- R1275、R1394 及原 ML/Gauss note：同一 $C,f_1,\mathcal P,\kappa_E$、实际 Cartier 及完整首共振。
- R1229、R1316：原 $\mathsf C$ 的函数域来源、$\mathbf F_p$ 系数矩阵、外系数与根 Frobenius 的准确约定。
- R1198 §2.1、R1209：同一个实际 target 的有限 PD 周期、Frobenius 方向和 CM centre frame；本札将有限 PD 长度明确扩至 $p-1$。
- R1206、R1374 以及下一 p 层上部系数 note：原 primitive、全部相位、source 模 $p$ 精度及同一真实 Abel 整模。
- R1213、R1214.3–.19：正 deck 的原返回、完整首中心及本节同一 $b=1$ 尺度。
- R1193、R1202、R1211：原最高 generic 线、完整临界有限角及全 deck 的 normal–pole 界。

O2 已独立纸核 (CP.5)–(CP.9) 的留数、逆 $p$ 次相位、logarithmic 边界和外系数修复，并核 (CP.11) 的两个局部槽及独立性。实际 finite-angle 来源和 target 精度均在本文逐项写出。全文无数学程序执行，没有重跑旧窗口。原 $I/pI$ 共同根、一次列与临界第二系数仍未付。

root 已全文独立纸核 CP.4–10 的源覆盖、绝对 Cartier 逆 $p$ 次相位、全局 Wronskian 与首共振留数；亲读 R1198 §2.1、R1209 §§1–3/9、R1206、R1275、R1394 §§1–2/7、R1229 §8、R1316 §§1–2、R1202 和 R1214。CP.11 的完整组成因子、两处局部首系数、原 centre 的最高 pole、CP.13 的全部单位及 CP.14 的积分分母均逐项核定；低极线仍明确保留。


## R1423 接续：临界第二系数现已由原纯型消去

[R1423](../results/R1423-original-pure-cuspidal-critical-normal-and-next-p-Abel-column.md)在同一个实际 full-p 拉回的 \(W[G]\Omega_T\) 格中证明：临界系数读取是原 \(G\)-同态，低极 \(\omega_1\) 的非分裂 principal-series 商含纯 \(V_m\) 格约化不允许的三维因子，故 \(\beta(T)=0\)。这补足本札 CP.12–14 保留的第二系数；没有反用超精度的 \(U_m\Psi_T\)。

R1423 同时支付 source 的真实 tame 平均、CM 常数及下一 p 位坐标比较，给原 \(\overline{[w^{n+1}]\mathcal H_{\Omega_T}/p}=-3^{n+1}A_1C_{\rm CM}((\mathsf Q-1)T)(1)\)，并按原整体符号限制到真正 \(I/pI\)。本札所有先前身份保留；原共同根、一次列本原及低 \(1,\ldots,n\) 下一 p 数字仍未解决。
