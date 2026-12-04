# R1897：原有理盘点的 Mordell–Weil 系数、全原点整性与非主低域的必要指数

2026-12-05，Astra-serre-c19f8e22-20261205；kummer_escape / root。

**已证明，限于下面的实际原有理提升及原活跃局部分支。** 若原非零剩余盘真的包含全局有理点，则其在原简单商上的 Mordell–Weil 系数有准确的本位赋值。浅三次非主分支中，原周期 $z$ 的赋值为 $3$ 或 $4$ 分别强迫真实原像指数被 $p^{f_{\mathfrak p}}$ 或 $p^{2f_{\mathfrak p}}$ 整除。证明同时控制全部原有理点的归一化对数整性，不假定简单商的 Néron 格或端同态 order 极大。

取 R1184 的
$$
 X_1=\operatorname{Norm}\bigl(X_{\rm ns}^{+}(p)\times_j\mathbf P^1_b\bigr),
 \qquad j=6912b^3(1-b^3),
$$
指定项链的 $c_1$ 和 $b=1+p^3w$ 原截面。**假设**
$$
 X=x(w_*)\in X_1(\mathbf Q),\qquad
 w_0=w_*\bmod p\ne0.                                      \tag{1}
$$
一般异常有理 $j$、或只有 $X_1(\mathbf Q_p)$ 的局部点，不自动给 (1)。保持 R1036/R1224 的实际非挠 non-CM paired block，并在第4节分别保留 R1849/R1857、R1850 的全部原分支条件。无数值试算。

## 1. 同一全局点、同一实际系数

固定原 $\mathbf Q$-简单商 $q_C:J_{X_1}\to C$、选定份和系数槽。须清有理同源分母时，两点同步清。置
$$
 \beta=q_C((p-1)D_0),\qquad P_X=q_C([X-c_1]),\qquad
 G=C(\mathbf Q)/C(\mathbf Q)_{\rm tors}.
$$
R1011、R1036 (16–20)、R1224 §§3–5 给
$$
 \beta\ne0,\qquad
 \operatorname{End}_{\mathbf Q}^{0}(C)=F_0,\qquad
 G\otimes\mathbf Q=F_0\beta.                                \tag{2}
$$
故存在唯一 $\lambda_C\in F_0$，使 $P_X=\lambda_C\beta$ 于 $G\otimes\mathbf Q$。同比缩放 $q_C$ 不改变该系数。

R1273 (7–9) 对同一 Abel 映射给
$$
 \mathcal H_{\iota j}(w)
 =\pi_0^{-a}\int_{c_1}^{x(w)}\iota j
 =\mathscr B(j,\mathcal V(w)),\qquad
 \mathcal V(w)=\pi_0^{-a-2m}
 \log_{\mathcal H}\bigl(f E_m\operatorname{AJ}_{c_1}(x(w))\bigr).
                                                               \tag{3}
$$
$v_{\mathcal H}$ 按 R1685 §1 以同一个 $f,E_m$、new 投影、系数槽及 $\pi_0^{-a-2m}$，作用于 $(p-1)D_0$ 定义。R1224 的 split-good 中心 $F_0$ 在两臂上按同一嵌入 $\iota_\psi$ 作标量；原 Jacobian 中的该块只有一份 $C$。R1877 §1 支付这个实际 Lie 投影。清除 $\lambda_C$ 的整数分母，再用有理同态与对数的函子性，得
$$
 \boxed{\quad
 \mathcal V(w_*)_\psi
   =\iota_\psi(\lambda_C)(v_{\mathcal H})_\psi .
 \quad}                                                       \tag{4}
$$
因此原 $\Omega\in\mathcal M$ 已消去整个实际 MW 对数时，$\mathcal H_\Omega(w_*)=0$ 在特征零准确成立。这里全部位数由真实 $w_*=(b(X)-1)/p^3$ 固定。使用 R1682 (4–5) 的实际整换参，不以 $[y_0]$ 代替无限精度的 $y$，也不由此声称该换参全精度均在 $\mathbf Z_p$。

## 2. 原积分首层在整个整负序上的比较

写
$$
 v_{\mathcal H}=x_{\rm ev}e+qze,\qquad
 \mathcal V(w_*)=x_{\rm ev}^{*}e+qz^{*}e,
$$
并以 $x,x^*$ 记两个偶坐标在原负序 $\mathcal R$ 中的像。沿 R1273 (3–10)，
$$
 \Phi(r,s)=q^2re+qse,\qquad
 \vartheta(rs)=\mathscr B(qre,qse)
$$
在 $\mathcal R$ 上给完美关联型。自伴性和 deck 正交给
$$
 \mathcal H_{\iota\Phi(r,s)}(w_*)=\vartheta(rx^*+sz^*).          \tag{5}
$$

须比较**全 pure 输入**，而非只在已知消失的 whole 子模上比较。R1374 (19–24) 对所有原 $T$ 给
$$
 \overline{\mathcal H_{\Omega_T}}(w_0)
   =C_{\rm CM}(L_u-L_0)(T),\qquad
 u^3=3A_{\rm CM}(1)^6w_0=-y_0,
$$
$$
 L_u(T)=[t^{m+1}](1-ut)^m\,T/A_{\rm CM},\qquad m=3k-1.
$$
令 $Y=t^3$。因为 $m=-1/2$ 于剩余域，且 $(-1)^{3i}u^{3i}=y_0^i$，差式准确为
$$
 \sum_{i=1}^{k-1}\binom{-1/2}{3i}y_0^i
        [Y^{k-i}](T/A_{\rm CM}).                             \tag{6}
$$
$i=k$ 的二项式为零。R1762 (2) 及 §3 的同一水平恒等式
$$
 (tT/A_{\rm CM})''
   =\frac{t^2}{A_{\rm CM}(1)}\frac{F^5}{G^2}\mathscr DT
$$
与
$$
 (3j)(3j+1)\binom{3/2}{3i}
   =\frac34\binom{-1/2}{3i},\qquad j=k-i,
$$
将 (6) 识别为同一个非零常数乘原 $\mathfrak A(T)(y_0)$。两 natural deck 共用原 Lie/物理字典及同一单位，不独立缩放两臂。

R1796 §3、(13) 在全 pure 上给 $f=\bar{\mathfrak J}_{[y_0]}=\mathfrak A_T(y_0)$ 及
$$
 f(\iota\Phi(r,s))
  =\bar\vartheta\bigl(\bar\upsilon
       (\bar\Gamma_+\bar r+\bar\Gamma_-\bar s)\bigr).
$$
因而对某个共同单位 $c_0$，(5) 模 $p$ 等于 $c_0f$。取 $c_0$ 的整单位提升 $c^*$，先在整个原整 $\mathcal R$ 对全部 $r,s$ 使用 $\vartheta$ 自对偶，得到
$$
 \boxed{\quad
 x^*\equiv c^*\upsilon\Gamma_+,\qquad
 z^*\equiv c^*\upsilon\Gamma_-\pmod{p\mathcal R}.
 \quad}                                                       \tag{7}
$$
若使用 $\mathfrak i=-d_\zeta\iota$，两边同步乘该同一单位。不得先归一化局部域再猜一个行比较。

投到原活跃泛槽 $\psi$。若 $v_p(\Gamma_{-,\psi})<1$，则 (7) 的 $p$ 倍整误差严格更深，结合 (4) 给
$$
 \boxed{\quad
 v_p\iota_\psi(\lambda_C)
    =v_p(\Gamma_{-,\psi})-v_p(z_\psi).
 \quad}                                                       \tag{8}
$$
正臂同理；在 inactive 块上不作除法。

## 3. 同一归一化对所有原有理点的整性

下面证明的范围更大：任意 $Z\in J_{X_1}(\mathbf Q_p)$。取足够大的有限未分歧 $W$，置
$$
 R=W[\pi_0],\quad K_R=\operatorname{Frac}R,\quad
 m=(p-1)/2,\quad a=m^2,\quad e_0=m(p+1)=2a+2m .
$$
沿 R1218 §§2–3，保留实际
$$
 v_0:J\otimes_{\mathbf Z}\mathcal O_0\longrightarrow B_{\rm im},
 \qquad \mathcal H=e_\iota B_{\rm im}[p^\infty],
 \qquad f=D_{\rm den}^{-1}v_0,\quad D_{\rm den}\in\mathbf Z_p^\times,
 \qquad fE_m=f.
$$
令 $b=v_0(Z\otimes1)\in B_{\rm im}(\mathbf Q_p)$。良约化精确列取 pro-$p$ 完备后仍为
$$
 0\longrightarrow\widehat B_{\rm im}(\mathfrak m_R)
 \longrightarrow B_{\rm im}(K_R)^{\wedge p}
 \longrightarrow B_{\rm im}(k)[p^\infty]\longrightarrow0.       \tag{9}
$$
形式核是有限秩 pro-$p$ 群，有限商只去掉素于 $p$ 的部分，故没有额外核。

R1220 (19) 在完整 $\mathcal H$ 槽上给
$$
 F_{\mathcal H}^{\,2}=-p\alpha_{\mathcal H}^{\,2},
$$
其中 $\alpha_{\mathcal H}$ 为保持整格的可逆半线性算子，并与 $F_{\mathcal H}$ 相容。迭代后全部 Newton 斜率为 $1/2$，所以特纤无 étale 部，$e_\iota B_{\rm im}(k)[p^\infty]=0$。于是
$$
 Y=D_{\rm den}^{-1}e_{\rm new}e_\iota b
$$
在 pro-$p$ 群中是同一 $\mathcal H$ 槽的真实形式点。$e_\iota$ 为整 $\mathbf Z_p$ 幂等元，$e_{\rm new}=1-N/3$ 整，$D_{\rm den}^{-1}$ 也在 pro-$p$ 群中有定义。该点对原 tame 下降不变。

R1218 (23–24) 的真实余切基全为权 $-a$。在任意形式参数提升上以阶 $e_0$ 的 tame 群作单位平均，取得微分为该基的实际固有参数 $U_j$。对 tame 不变的 $Y$，
$$
 U_j(Y)\in\pi_0^{\,w}W,\qquad w=e_0-a=a+2m.
$$
完整形式对数总次数 $n$ 的系数分母至多为 $p^{v_p(n)}$：由不变微分整性，每个多指标系数 $a_\alpha$ 满足 $\alpha_j a_\alpha$ 整，而 $\min_jv_p(\alpha_j)\le v_p(n)$。这是 R1196 (9) 的完整估计。在此深度 $w$，对于 $n\ge2$，
$$
 nw-e_0v_p(n)>w,
$$
因为 $v_p(n)\le(n-1)/(p-1)$ 且 $(p-1)w>e_0$。故对数至少有深度 $w$；按同一余切权评价再除以 $\pi_0^w$ 属于 $W$。用 R1220 的实际主拟极化及整 Lie 识别，得
$$
 \boxed{\quad
 u_Z=\pi_0^{-a-2m}\log_{\mathcal H}Y\in\Lambda .
 \quad}                                                       \tag{10}
$$
也可先把点乘入形式开群再除回定义全局对数；与 (9) 的 pro-$p$ 读法相同。这里没有声称 $C$ 的 Néron 格在该模型中饱和。

当 $Z\in J(\mathbf Q)$ 时，写
$$
 u_Z=x_{Z,{\rm ev}}e+qz_Ze,\qquad x_Z,z_Z\in\mathcal R.
$$
在本篇所用满活跃 $\chi$ 整因子 $B_\chi$ 的各泛槽中，令
$$
 t_{Z,\psi}=\iota_\psi(q_C(Z)/\beta_C).
$$
这些槽各用其实际简单商的系数，组成 $t_Z\in\operatorname{Frac}B_\chi$；邻槽可能来自不同 $C$，不强令它们共用一个数域本位。由 (4) 的同一函子性及 (10)，
$$
 (x_Z,z_Z)=(t_Zx,t_Zz),\qquad
 \boxed{\quad t_ZI_\chi\subset B_\chi,\quad I_\chi=(x,z).\quad} \tag{11}
$$

## 4. 两种实际非主低域中的准确赋值

### 4.1 浅三次非极大阶

保持 R1849/R1857 的原浅三次分支：
$$
 B=W+\pi^2\mathcal O,\qquad v_\pi(p)=3,\qquad
 I_\chi=i\mathcal O,\qquad z=iZ_0,\quad Z_0\in\mathcal O^\times,
 \qquad v_\pi(\Gamma_-)=2 .
$$
式 (8) 给
$$
 \boxed{\quad
 v_\pi\iota_\psi(\lambda_C)=2-v_\pi(i)=2-v_\pi(z).
 \quad}                                                       \tag{12}
$$
因此原 $v_\pi z=2,3,4$ 三支分别给
$$
 v_p\iota_\psi(\lambda_C)=0,\ -1/3,\ -2/3.
$$
不需额外假设 $d\ge5$。另一方面，导子 $(B:\mathcal O)=\pi^2\mathcal O$，所以 (11) 对所有原有理 $Z$ 给
$$
 v_\pi(t_Z)\ge 2-v_\pi(i),                                   \tag{13}
$$
且指定 $X$ 恰达到等号。这是原整阶的界，不是任意选参考周期后的赋值。

可另用完美 $\vartheta$ 核验该深度：$\{u:\vartheta(u\mathcal O)\subset W\}=(B:\mathcal O)$。若 $\lambda_Cz$ 赋值至少为三，乘实际赋值二的 $r_2$ 后落入 $p\pi^2\mathcal O\subset pB$，与原 $\mathcal H_{\mathfrak iw_2}(w_*)\bmod p=c_0F_3\ne0$ 矛盾。

### 4.2 极大低域与真实黏合邻槽

保持 R1850 的原分支：
$$
 B=\mathcal O_K\times_k W,\qquad
 t=[K:\operatorname{Frac}W]\ge2,\quad v_K(p)=t,\qquad
 I_\chi=i_K\mathcal O_K\oplus i_WW,\qquad z_K=i_KZ_K.
$$
R1850 §§1–3 给 $v_K(\Gamma_{-,K})=t-1$。当 $t\ge3$ 时，$v_K(Z_K)=t-2$；当 $t=2$ 时，原两生成头的非零行列式与共同根在赋值一的等式迫 $Z_K$ 为单位。故 (8) 在两种情况下统一给
$$
 \boxed{\quad
 v_K\bigl(\iota_\psi(\lambda_C)i_K\bigr)=1.
 \quad}                                                       \tag{14}
$$
必有 $v_K(i_K)\ge1$：否则 $I_\chi$ 含 $K$ 坐标为单位的元，两坐标同剩余类使其成为 $B$ 单位，迫 $I_\chi=B$，与非主假设矛盾。

由于 $(i_K,0)\in I_\chi$，(11) 还给
$$
 v_K(t_{Z,K}i_K)\ge1                                         \tag{15}
$$
对每个原有理 $Z$ 成立，而 $X$ 达到等号。这里保留 $W$ 邻槽和 R1850 (7–8) 的实际补项；没有以丢掉该邻槽来制造可提升方向。

## 5. 未饱和真实指数的下界，以及指定本位饱和后的等式

令
$$
 \mathcal O'=\operatorname{End}_{\mathbf Q}(C)\subset\mathcal O_{F_0}.
$$
它是保持 $G$ 的整 order，不假定极大。由 (2) 和 Mordell–Weil 有限生成，
$$
 m_C=[G:\mathcal O'\beta]<\infty.
$$
更精确地，定义原实际像
$$
 H_{\rm im}
  =\mathcal O'\cdot\operatorname{im}\bigl(q_C:J(\mathbf Q)\to G\bigr),
 \qquad m_{\rm im}=[H_{\rm im}:\mathcal O'\beta].
$$
于是 $\mathcal O'\beta\subset H_{\rm im}\subset G$、$m_{\rm im}\mid m_C$，同时将 $q_C$ 乘非零整数不改变 $m_{\rm im}$。由 $m_{\rm im}P_X\in\mathcal O'\beta$，
$$
 m_{\rm im}\lambda_C\in\mathcal O'.                           \tag{16}
$$
故 $p\nmid m_{\rm im}$ 时，$\lambda_C$ 在每个 $p$ 位都整；不需局部极大性。

还可保留全部负赋值的范数。置
$$
 S=\{\mathfrak p\mid p:v_{\mathfrak p}(\lambda_C)<0\},
 \qquad f_{\mathfrak p}=[k_{\mathfrak p}:\mathbf F_p].
$$
在 $F_0\beta$ 坐标中把 $H_{\rm im}$ 写成系数格，分别将它与 $\mathcal O'$ 的 $p$ 完备投到
$\prod_{\mathfrak p\in S}F_{0,\mathfrak p}$，得满 $\mathbf Z_p$ 格 $U,T$。有 $T+\lambda_CT\subset U$，且 $U/T$ 是 $(H_{\rm im}/\mathcal O'\beta)\otimes\mathbf Z_p$ 的商。行列式比较给
$$
 \begin{aligned}
 v_p(m_C)\ge v_p(m_{\rm im})
 &\ge\operatorname{length}_{\mathbf Z_p}((T+\lambda_CT)/T)\\
 &=-v_p\det(\operatorname{mul}_{\lambda_C})
       +\operatorname{length}_{\mathbf Z_p}((T+\lambda_CT)/\lambda_CT)\\
 &\ge\sum_{\mathfrak p\in S}
             f_{\mathfrak p}\bigl(-v_{\mathfrak p}(\lambda_C)\bigr).
 \end{aligned}                                               \tag{17}
$$
这允许 order 非极大和不同本位的整黏合。

对第4节一个指定活跃槽，令 $\mathfrak p$ 为相应 $F_0$ 本位，令
$$
 r=e(K/F_{0,\mathfrak p}),\qquad
 s=\begin{cases}
     v_\pi(i)-2&\text{浅三次支},\\
     v_K(i_K)-1&\text{极大黏合支}.
   \end{cases}
$$
这里 $K$ 为该真实泛槽；split-good 特征所生成的 $F_0$ 按所示嵌入确进 $K$。本题所用分支有 $s\ge0$。由 (13)、(15)，每个原点系数在该槽赋值至少 $-s$，且 $X$ 达到。因此 $r\mid s$。

令 $\mathcal J_{\mathfrak p}$ 为 $H_{\rm im}/\beta$ 在 $F_{0,\mathfrak p}$ 中的像所生成的 $\mathcal O_{F_0,\mathfrak p}$-分式理想。因为 $\mathcal O'$ 的局部元素赋值非负，同一下界也适用于全部 $\mathcal O'$ 线性组合；达到最小赋值的 $X$ 给
$$
 \boxed{\quad
 \mathcal J_{\mathfrak p}
   =\mathfrak p^{-s/r}\mathcal O_{F_0,\mathfrak p},\qquad
 [\mathcal J_{\mathfrak p}:\mathcal O_{F_0,\mathfrak p}]
   =p^{f_{\mathfrak p}s/r}.
 \quad}                                                       \tag{18}
$$
(18) **只是指定本位按 $\mathcal O_{F_0}$ 饱和后的准确指数**，不声称 $m_{\rm im}$ 或 $m_C$ 等于该数。对未经饱和的真实 $m_{\rm im}$，(17) 仍强迫 $p^{f_{\mathfrak p}s/r}\mid m_{\rm im}$。

浅三次 $s=1$ 或 $2$ 时，$r\mid3$ 且 $r\mid s$，所以 $r=1$。原 $v_\pi z=3,4$ 因而分别强迫
$$
 \boxed{\quad
 p^{f_{\mathfrak p}}\mid m_{\rm im}
 \quad\text{或}\quad p^{2f_{\mathfrak p}}\mid m_{\rm im}.
 \quad}                                                       \tag{19}
$$
特别第二支强迫 $p^2\mid m_{\rm im}$，即使 $\mathcal O'$ 非极大也成立。极大黏合支中，$p\nmid m_{\rm im}$ 迫 $i_K\mathcal O_K=\pi\mathcal O_K$。

## 6. 已付结论和仍需的算术输入

真实全局 $X$ 给一个 $\lambda_C\in F_0$ 及固定的全部 $w_*$ 位数；解析公共零本身没有这个全局系数。(10)–(11) 控制所有原有理点，(12)、(14) 在指定点达到，(17)、(19) 约束真实未饱和原像指数。

没有证明 $m_{\rm im}$ 或 $m_C$ 统一素于 $p$，故尚不能排掉这些分支。零深分支也没有由本文排除。原 $\mathcal H_\Omega(w_*)$ 对 $\Omega\in\mathcal M$ 全精度为零，不迫它对 $F\in J_h$ 的 $\rho_l(F)\Omega$ 同样为零；R1895 在合法 whole 上的非平凡深位理想与之相容。

原 $N_y+\delta D$ 的 GH、critical、upper、正 $p$ 返回和同一 $\delta$ 全部保留。R1880/R1881 的清极权另有各自 determinant 与坏槽。本文没有证明完整下一位非零，也未把 R1184 的特殊有理提升扩成全体异常 $j$。主目标仍开放。

## 依赖与独立核验

- [R1184](R1184-original-uniform-cubic-CM-disc-and-Neron-integrality.md) (1–2)、(19–21)：真正的曲线、CM 截面与有理盘。
- [R1011](R1011-original-nonCM-half-rank-quotient-and-rational-CM-jet-transversality.md)、[R1036](R1036-original-integral-alternating-test-and-complete-MW-annihilation.md) (16–20)、[R1224](R1224-original-pure-model-complete-MW-annihilation.md) §§3–5：实际活跃简单商、准确中心、一次重数和整条 MW 线。
- [R1273](R1273-original-integral-Abel-jets-and-period-ideal-last-CM-column.md) (3–10)、[R1374](R1374-original-source-CM-phase-and-complete-disc-profile.md) (19–24)、[R1762](R1762-original-period-ideal-one-deck-root-exclusion-and-rank-one-negative-test.md) (2)、§3、[R1796](R1796-original-third-kind-lift-and-complete-period-Bockstein-at-the-common-root.md) §3、(13)：完整原积分、同相两 deck 与原转置。
- [R1218](R1218-original-one-p-cuspidal-model-and-special-BT-Frobenius.md) §§2–3、7、[R1220](R1220-original-pure-BT-polarization-and-integral-Lie-Frobenius-form.md) (17–24)、[R1196](R1196-original-highest-packet-Picard-log-and-finite-Cech-source.md) (9)：同一真实纯模型、全槽超奇异性、余切权及完整形式对数估计。
- [R1682](R1682-original-Frobenius-quotient-integral-cubic-phase-and-rational-Hensel-kernel.md) (4–5)、[R1685](R1685-original-arithmetic-descent-of-saturated-whole-lattice-and-Hensel-wedge.md) §1、[R1787](R1787-original-full-even-Abel-multipliers-and-seven-isogeny-separation.md)、[R1877](R1877-true-period-ratio-transcendence-and-finite-Hecke-whole-quotient.md) §1：原换参、实际归一和同一泛槽。
- [R1849](R1849-original-shallow-cubic-CM-forced-supplement-and-complete-row.md)、[R1857](R1857-original-shallow-cubic-named-inputs-and-complete-bare-targets.md)、[R1850](R1850-original-quadratic-CM-boundary-and-maximal-neighbour-supplement.md) §§1–3：本篇使用的两种实际非主低域。

root 独立核对了全 pure 行而非仅 whole 的比较、二项式恒等式、形式群全点整性、黏合邻槽、任意 order 的格行列式下界，以及饱和指数与真实指数的区别。全文为纸面证明，无新增数学计算。
