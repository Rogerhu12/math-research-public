# R1260：Gaussian 有向交比的仿射坐标及负一分母素数的标准系数筛

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 在 $p>37$、$p\equiv3\bmod4$ 的 Gaussian 分量上，$\omega^{-1}\epsilon_N$ 的真实有向二核交比给一个对 coarse 参数 $Z$ 斜率为单位的仿射坐标；比较两点时须固定同一个 Cartan 方向。更一般的 $\omega^{1-2n}\epsilon_N$ 交比产生互不相同的全局标准 Kummer 系数。在 R1115 原一层无法看到的 $\ell\equiv-1\bmod p$ 分母分支，若 $E[2]$ 在 $\ell$ 未分歧且 Frobenius 为换位，每一条非零标准系数都给一个独立的 Frobenius 条件。对给定底域 Frobenius 的所有提升，允许比例准确为 $p^{-d}$，其中 $d$ 是选定的非零、圆分角色互异的标准模数目。该限制也适用于非纠缠情形。令 $k$ 为 $(5k)!<p$ 的最大非负整数，则除至多 $k+1$ 个 Gaussian coarse 参数外，若全局 $E[2]$ 群为 $S_3$，当 $k\ge1$ 时可取 $d\ge k/2$。这个筛限制可能的分母素数，仍未排除所有此类素数或整 $j$ 的有理点。

## 1. 各实际有向交比及全局底域

设 $x$ 来自带正规化子 Cartan 标记的 $E/\mathbf Q$。写 $L=\mathbf Q(E[2])$，$M$ 为正规化子二次角色 $\epsilon_N$ 的域，$K_0=\mathbf Q(\zeta_p)$，$K=K_0LM$。取 $E$ 在 $p$ 有 Gaussian good deformation 的情形（亦可对同一粗点取二次扭）；$L$、$M$ 在 $p$ 未分歧，后者亦可直接从超奇异惯性在 Cartan 中读出。因而 $LM\cap K_0=\mathbf Q$，圆分因子 $\Delta=\operatorname{Gal}(K_0/\mathbf Q)$ 独立。若 $G=\operatorname{Gal}(L/\mathbf Q)=S_3$，$M$ 或为判别式域，或与 $L$ 不交，无需预选其中一种。

对偶整数 $r=2n$ 满足 $2(r-1)<p-1$，在 R1250/R1256 同一原 $p$-点及三非零二核上定义
$$
 W^{(r)}_{jh}=\prod_{v\in\mathbf F_{p^2}^\times/\{\pm1\}}
  \left(\frac{x(P_v)-x(Q_j)}{x(P_v)-x(Q_h)}\right)^{-n_{Nv}},
 \quad \sum_{a\in\mathbf F_p^\times}n_a=0,\quad
 n_a\equiv a^{r-1}/(p-1)\pmod p.                              \tag{FS.1}
$$
$Nv$ 在整个 $\mathbf F_p^\times$ 上读，$N(-v)=Nv$。R1256 (AH.2) 的逐点重标给 Kummer 角色 $\omega^{1-r}\epsilon_N$ 及三核自身的置换。固定 $K$ 的算术元素保持完整 norm 壳及各核，故 (FS.1) 本身是 $K$ 值；改整数权只改 $p$ 次幂。三个差 $j,h$ 加法相容，定义同一个三坐标和零的标准模映射。

全部这些交比的 cusp 估值是 $p$ 倍，专化在所有非 $p$ 位也有 $p$ 倍估值。为给出处，在 Tate chart 固定第二个模 $p$ 坐标 $b$，实际 norm $N(u,b)$ 是第一坐标 $u$ 的二次多项式。而 $2(r-1)<p-1$ 保
$$
 \sum_{u:(u,b)\ne(0,0)}n_{N(u,b)}
 \equiv(p-1)^{-1}\sum_u N(u,b)^{r-1}=0\bmod p.                \tag{FS.2}
$$
原点可补零权。相对二根 $\pm q^{1/2}$ 或相对 $-1$ 的每一个横坐标差的估值只依 $b$（二特征的 $x(-1)$ 负估值独立于 $b$）。故逐行 (FS.2) 付清 cusp 及潜在乘法位；好约化时非零 $p$ 点与至多二阶的约化横坐标不能相等，约化在 $O$ 的二核只给常数估值。取得好约化、split Tate、全部 $p$ 挠及二挠所需的辅助扩张均可取素于 $p$ 的次数，见 R1256 §2，因此一般非 $p$ 位亦包括。没有要求 $L$ 或 $M$ 在 $p$ 之外不分歧，也没有使用 $r$ 在原一层出现或 $B_r$ 为单位。

## 2. Gaussian 圆盘上的真实次数

固定 R1071、R1135、R1256 的同一 fine 物理标记及有向 Cartan；$Q_j$ 的三个横坐标记 $0,e,-e$，$e^2=-a$。置 $\delta,\beta_0,\tau=\lambda_{\rm src}t_*$、$\Gamma=\overline{(\zeta_p-1)/\varpi^{p+1}}$ 如原来源，$Z=(\delta\tau\beta_0^{1-p})^2\in\mathbf F_p$。令 $R=p-r$、$N=(p+1)R$、$d_i=N-(p-1)i$、$C=(p+1)/2$。对 (FS.1) 的局部 $\pi^R$ Kummer 首系数，R1256 (AH.8) 逐项成立，将上限四换为 $r$，其外系数为 $-C/\Gamma^R$。事实上 $R\le p-2$、$N<p^2-1$、$\lfloor N/(p-1)\rfloor\le p-1$，$R-1,R-2$ 在本范围均非零；这恰是去掉高 $p$ 分母的原估计条件。若 $i>r$，$d_i-1\bmod p=i-r-1<i-1$，Lucas 使该项为零；$i=r$ 时 $d_r=p(p+1-2r)$，因 $r$ 偶，$\binom{d_r-1}{r-1}/r=-1/r\bmod p$。

记 $J_r(Z)$ 为乘积 $W^{(r)}_{0,e}W^{(r)}_{0,-e}$ 的这一原始当地首系数，未除以圆单位。R1245–46 的 $[i]$ 交换两核，因 $N\equiv0\bmod4$、$d_i\equiv2i\bmod4$，两支相加只留偶数 $i$。原完整同标记 homothety 对 $\beta_0^{d_i}\tau^iD_{d_i}$ 及 $\Gamma$ 的逐项相容性见 R1256 §§4、6。故 $J_r$ 是公共 $Z$ 上次数至多 $n=r/2$ 的多项式；每条实际粗点只在这里固定的共同有向标记中比较。若单独反向，则整个奇包变号，其是否为零不受影响。

设 $h=p+1-2r$，$G_h=G_h(E_a)$。R1135 (1135.25) 的 $U^0$ 轴和 $1+i$ 的 Gaussian 商尺度，在 $4\le h\le p-3$ 给
$$
 G_h(E_0)=(1+i)^hG_h,\quad
 G_h(E_e)=G_h(E_{-e})=
       \bigl(1+2^{h-1}-(1+i)^h/2\bigr)G_h .
$$
特别，写 $s=(-1)^{r/2}$，利用 $(1+i)^{p+1}=2$，
$$
 G_h(E_0)-G_h(E_e)
       =-\frac{(2^r-s)(2^r-2s)}{2^{2r}}G_h.                  \tag{FS.3}
$$
本段 $h\ge4$：$r$ 偶、$p\equiv3\bmod4$ 且 $2(r-1)<p-1$ 给 $2r\le p-3$。R1256 的真实 $d\log$ Cartier 及安全低权读数给 $D_{d_r}^{0,e}=-2(G_h(E_0)-G_h(E_e))^p$，$-e$ 的值相同。故
$$
 [Z^{r/2}]J_r
  =-\frac{4 C\beta_0^N}{r\Gamma^R\delta^r}
                     \bigl(G_h(E_0)-G_h(E_e)\bigr)^p.         \tag{FS.4}
$$
本证明保留常数
$-C\beta_0^N(D_N^{0,e}+D_N^{0,-e})/(N\Gamma^R)$
及原低次项，不将其归零。

取 $r=2$，(FS.3) 的因子是 $-15/8$，R1127 的 $G_{p-3}=2a/(5\delta^3)$ 为单位。因此
$$
  J_2(Z)=J_2(0)+
       \frac{15 C\beta_0^{(p+1)(p-2)}G_{p-3}^{\,p}}
       {4\Gamma^{p-2}\delta^2}\, Z .                          \tag{FS.5}
$$
这给任意两个不同实际 Gaussian $Z$ 在共同有向 frame 中的非零差。它没有把有向二层类当成 $X_{\rm ns}^+(p)$ 上新出现的 good 一层行。无论 $J_2(0)$ 值为何，至多一个 $Z$ 可能使该标准包整包为零。在 $r=4$，(FS.3) 的因子是 $-105/128$，正回 R1256 (AH.9)。若原正 $R=4$ 标准包实际存在且非零，R1256 (AH.12) 使这一奇包在同一原点亦非零，不要求 $\epsilon_N=\epsilon_2$ 来作 Gaussian 系数运输。

## 3. 一个显式增长的实际角色集合

将 Gaussian 纯权在 $a=-1$ 规范计算，记 $x(T)=T^{-2}+\sum_{n\ge1}g_nT^{4n-2}$。由 $x''=6x^2-2$，
$$
 g_1=1/5,\qquad g_n=
 \frac{6\sum_{u=1}^{n-1}g_u g_{n-u}}{(4n+1)(4n-6)}
 \quad(n\ge2).
$$
因此 $0<g_n\le1$，上界由 $6(n-1)\le(4n+1)(4n-6)$ 归纳。另取 $u=x^{-1/2}$、$v=u'$。原方程给 $u'=v,\ v'=-2u^3$，初值 $(0,1)$，故 $u^{(j)}(0)$ 是整数。$u/T$ 只含 $T^{4i}$，$g_n=[T^{4n}](T/u)^2$。展开 $(1+(u/T-1))^{-2}$，一个组合 $n=\sum_{j=1}^t n_j,\ n_j\ge1$ 的项分母整除 $\prod_j(4n_j+1)!$；此积整除 $(4n+t)!$，后者整除 $(5n)!$。故
$$
              (5n)!g_n\in\mathbf Z,\qquad
                 1\le(5n)!g_n\le(5n)!.                       \tag{FS.6}
$$
在一般 Gaussian $a$ 上 $G_{4n}(E_a)=(-a)^n g_n/(4n-1)$。定义 $k=\max\{n\ge0:(5n)!<p\}$。对 $1\le n\le k$，(FS.6) 给低权 $G_{4n}$ 为单位。R1116 (1116.14) 的实际反射给对应 $h=p+1-4n$ 的 $G_h$ 为单位。$2^{2n}+2<(5n)!$，所以 (FS.3) 的两个整数因子亦为单位。各 $J_{2n}$ 在所有这些 $p$ 上均准确为 $n$ 次。

每个 $J_{2n}$ 在整个共同 $Z\in\mathbf F_p$ 上至多有 $n$ 个零点；若其系数先在不分歧扩张中，此界不变。故所有 $Z$ 上各包可能为零的次数总计至多 $k(k+1)/2$。于是除至多 $k(k+1)/2$ 个 $Z$ 外，全部 $k$ 个包均非零；若仅要求至少 $k/2$ 个非零，则例外至多 $k+1$ 个 $Z$。这是对实际 Gaussian 输入的界，不假设所有这些输入都有全局有理点。由 $(5n)!\le(5n)^{5n}$，有 $k=\Omega(\log p/\log\log p)$。对 $k=0$ 的小 $p$，(FS.5) 自身的结论仍成立。

## 4. 负一分母素数的局部必要条件

以下令 $G=S_3$；取 $\ell\ne p$、$\ell\equiv-1\bmod p$，并假设 $v_\ell(j(E))<0$，$L$ 在 $\ell$ 未分歧且其 Frobenius $g$ 为换位。本范围 $\ell>3$。原曲线潜在乘法，作至多二次扭可写 Tate 参数 $q$。二次扭在 $E[2]$ 平凡，在 $E[p]$ 上作标量，故不改变 $\epsilon_N$ 或这些全比值类（$P_v\mapsto-P_v$ 保横坐标）。Tate 表示的半单化为非标量、两个 $\mathbf F_p$ 有理特征值相反的 Frobenius，且其惯性在正规化子中不能有阶 $p$ 的 unipotent。故 $\epsilon_N$ 在 $\ell$ 未分歧，$\epsilon_N(\operatorname{Frob}_\ell)=-1$。这也沿 R1115 的负一分母局部分支。

在 Tate 标记中，恒等分量的非零二挠点 $-1$ 被固定，其余二根是互换的 $Q_+,Q_-=\pm q^{1/2}$（标签下标表示 Tate 二根）。对任一非零 $P_v$，若 $b=0$ 其横坐标为单位；否则估值为 $\min(b,p-b)v(q)/p<v(q)/2$。$x(Q_\pm)$ 估值至少 $v(q)/2$。从而在包含全部标记的局部扩张
$$
       r_{+,-}(P_v)\equiv1\pmod{\mathfrak m}
          \quad\text{对每个 }v.                                \tag{FS.7}
$$
该全 $p$ 挠域相对 $K$ 的次数素于 $p$。在 $\ell\ne p$ 的 principal units 上，取 $p$ 次幂为同构，故 (FS.7) 经 restriction–norm 给 $[W^{(r)}_{+,-}]=0$ 于 $K$ 该处的局部 Kummer 群。同样结论适用于 R1250 任何已有的正交比 $[U_{+,-}]$。这是对同一个原点、同一被 Frobenius 交换的二核之差的真实消失。

## 5. 真实 Kummer 扩张、完整提升比例与适用范围

对同一有理点选取 $d$ 个非零标准专化，取上述奇包或另加已证非零的原偶正包，要求在 $\Delta$ 上的角色互异。若一个包非零，$S_3$ 标准表示在 $p>3$ 绝对不可约，故其张成的 radical 恰二维，即 $\mathrm{Std}\otimes\omega^{1-r}\epsilon_N$ 或相应正包表示。即使 $M\subset L$，张量符号角色仍绝对不可约。互异圆分角色保证其在 $K^\times/K^{\times p}$ 的和为直和。令 $\mathcal R$ 为这个和，取真正扩张
$$
     \mathcal E=K(\mathcal R^{1/p}),\qquad
     A=\operatorname{Gal}(\mathcal E/K)
       =\operatorname{Hom}(\mathcal R,\mu_p)\simeq\mathbf F_p^{2d}.
                                                                    \tag{FS.8}
$$
$\mathcal R$ 在 $\operatorname{Gal}(K/\mathbf Q)$ 下稳定，故 $\mathcal E/\mathbf Q$ 正规。由 §1、R1252，每个这样的 Kummer 扩张在 $\ell$ 上未分歧；$K$ 本身也未分歧。这里仅用各真全局类，不假设其来自某个已算出的相对单位或忽略相对类群。

固定满足 $\omega(\sigma)=-1$、$g$ 为换位、$\epsilon_N(\sigma)=-1$ 的底域 Frobenius $\sigma\in\operatorname{Gal}(K/\mathbf Q)$，其阶二。对正偶权及奇有向权，乘上 $\operatorname{Hom}(-,\mu_p)$ 的 Tate 扭后，$\sigma$ 在各二维对偶上的作用都为 $-g$（用标准自对偶识别）。各不动线准确一维，配对到原 radical 的换位反号线。这条反号线由真实 $W^{(r)}_{+,-}$ 或 $U_{+,-}$ 生成；标准表示中的 $\mathbf e_+-\mathbf e_-$ 非零，非零标准映射已是单射。

任取 $\sigma$ 的提升 $\widetilde\sigma$，$K$ 的剩余度为二，故其在相应 $K$ 素位的算术 Frobenius 正是 $\widetilde\sigma^2\in A^\sigma$。逐条 (FS.7) 使它杀各二维空间的反号线，故对可能的分母素数
$$
            \widetilde\sigma^2=1 .                             \tag{FS.9}
$$
对固定 $\sigma$ 的全部 $p^{2d}$ 个提升，可写为 $a\widetilde\sigma$。以 $A$ 的加法表示
$$
       (a\widetilde\sigma)^2=(1+\sigma)a+\widetilde\sigma^2 .
$$
$1+\sigma$ 满射到 $d$ 维不动空间，核有 $p^d$ 个元素，且 $\widetilde\sigma^2$ 已在不动空间。因此 (FS.9) 恰保留 $p^d$ 个提升，比例 $p^{-d}$。这个计数不需要预先选择分裂截面。对整个底域共轭片，该条件共轭稳定，故 Chebotarev 亦给全提升素数相对该底片的同一自然密度；这是满足**必要条件**的素数密度，不是分母实际出现的概率。

一条非零标准类给 $1/p$。在 R1250 的正 $R=4$ 实际出现且该标准专化非零时，R1256 (AH.12) 使奇 $r=4$ 也非零，圆分角色 $\omega^4,\omega^{-3}$ 不同，故给 $1/p^2$；即使 Gaussian 两套局部读数成比例，它们的**全局** Kummer radicals 仍在不同 $\Delta$ 分量中。若再有不同角色的非零正包，同样可加入。无 Bernoulli 假设的 §3 给 $d\ge k/2$ 的陈述，从而在所示非例外 $Z$ 上，允许提升比例至多 $\exp(-\Omega((\log p)^2/\log\log p))$。

若 $g=1$，对这些包的 $-g$ 没有不动线，不能套用这里的非平凡筛；若 $L$ 在该素位分歧，(FS.8) 的底域 Frobenius 片亦不适用。若 $G=C_3$ 则不含换位。结论始终没有假设正一层在 $\ell\equiv-1$ 本来可见，也没有排除这些尚可取的提升、没有排除整 $j$ 的全局点。$L$、$M$、$\mathcal R$ 和整个扩张都依赖 $E$；不据此给出导子无关的最小素数界。

来源为 [R1115](R1115-original-cuspidal-nonintegral-j-branches-and-denominator-Frobenius.md)、[R1116](R1116-original-Gaussian-forced-tangents-and-Kronecker-band.md)、[R1135 §§8–10](R1135-original-Gaussian-low-row-fiber-constraint.md)、[R1250](R1250-original-unsmoothed-two-torsion-cross-ratio-and-standard-cusp-module.md)、[R1252](R1252-original-global-Artin-specialization-and-relative-cubic-Kummer-constraint.md) 及 [R1256](R1256-original-oriented-dual-cross-ratio-and-entangled-Hilbert-determinant.md)。全篇为纸面论证，无数学程序执行。
