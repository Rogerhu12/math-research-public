# R1256：原二挠标准系数的有向对偶交比及判别式纠缠支的局部 Hilbert 行列式

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 设 $p>37$、$p\equiv3\bmod4$，$E/\mathbf Q$ 带原非分裂 Cartan 正规化子标记，$L=\mathbf Q(E[2])$ 在 $p$ 未分歧且其群为 $S_3$。若正规化子二次角色 $\epsilon_N$ 等于三根置换的符号角色 $\epsilon_2$，同一有理点的两套二核交比在 $p$ 的规范读数满足一个零行列式。两个权是 $\omega^4$ 与 $\omega^{-3}$；第二套在有向 Cartan 上取值，其 $p$-local Gaussian 读数是一个明确的完整四次多项式，并有非零的指定四次系数。结论只在第一套 R1250 的 $R=4$ 实际出现时使用它；在两条实际 Gaussian 线，原平移 Appell 核的对称性使两包连同全部参考常数逐项严格成比例，比例为 (AH.12) 的显式单位。因此该全局 Hilbert 必要式在整个 Gaussian 分量恒自动满足，没有排除其任何原节点。

## 1. 有向的真实互补交比

记 $F=\mathbf Q(\zeta_p)^+$、$K_0=\mathbf Q(\zeta_p)$、$K=K_0 L$。在同一原标记的 $p$ 挠 $P_v$ 上取 R1250 (UR.1) 的 $r_{jk}(P)=(x(P)-x_j)/(x(P)-x_k)$。记 $U_{jk}$ 为该篇 $R=4$ 的正交比。另在完整有向 Cartan 和有序二挠层取整数 $n_h$，$h\in\mathbf F_p^\times$，使 $\sum_hn_h=0$、$n_h\equiv h^3/(p-1)\bmod p$，并定义
$$
 W_{jk}=\prod_{v\in\mathbf F_{p^2}^\times/\{\pm1\}}
                             r_{jk}(P_v)^{-n_{Nv}}.             \tag{AH.1}
$$
不将 $Nv$ 与 $-Nv$ 合并；$N(-v)=Nv$ 仍给每个乘积因子良定义。改变整数 lifts 只改一个 $p$ 次幂，在固定 norm 的有向 level 上全部权积下降。几何上，$\ker N$ 固定每个 norm 壳层；行列式一的正规化子另一支代表 $v\mapsto b v^p$ 有 $Nb=-1$，故在类上按负号作用。更一般地，若 $\sigma$ 的实际 $p$ 标记变换为 $v\mapsto b v$ 或 $b v^p$，则 $Nb=(\det\sigma)\epsilon_N(\sigma)$。因此在实际 Kummer 类上
$$
 \sigma[U_{jk}]=\omega^4(\sigma)[U_{\sigma j,\sigma k}],\qquad
 \sigma[W_{jk}]=\omega^{-3}(\sigma)\epsilon_N(\sigma)
                           [W_{\sigma j,\sigma k}].            \tag{AH.2}
$$
计算用 $v\mapsto\sigma^{-1}v$ 重标和原负指数，保持同一 Weil 根。若 $\epsilon_N=\epsilon_2$，固定 $\zeta_p$ 和 $E[2]$ 的 Galois 元在有向 norm-one Cartan 中，(AH.1) 作为函数值即在 $K^\times$。在几何函数域讨论 $W$ 的二次域时用完整有向 Cartan，在有理点评价时用上述实际角色。

(1) 的全局 cusp divisor 是 $p$ 倍，可直接在 full-level Tate chart 核验。在任一 cusp 写点为 $\zeta_p^u q^{b/p}$，$(u,b)\in\mathbf F_p^2$，非零二挠点为 $-1,\pm q^{1/2}$。在残余特征零的 chart 上，若 $b\ne0$，相对任一后两根的横坐标差的 $q$ 阶为 $\min(b,p-b)/p$，相对第一根为零；$b=0$ 的非零 $p$ 点横坐标与三根的差均为单位。这由 Tate 横坐标级数直接读出，$b$ 取 $1,\ldots,p-1$ 时最短指数严格小于 $1/2$，无同阶抵消。对每个固定 $b$，$N(v)$ 是 $u,b$ 的二次型，在 $u$ 上次数至多二。因此
$$
 \sum_{u:\,(u,b)\ne(0,0)}n_{Nv}\equiv
       (p-1)^{-1}\sum_{u\in\mathbf F_p}N(u,b)^3=0\bmod p .    \tag{AH.3}
$$
最后的多项式次数最多六，$6<p-1$；可在 $b=0$ 补零项。用参数 $q^{1/(2p)}$ 后各行估值均为整数，(AH.3) 给 $p$ 倍。除 cusps 外产品及其逆都是单位。下降到有向 Cartan 层的几何商次数除 $p^2-1$ 的因子及可能的二层因子，均素于 $p$，故原层也保除子 $p$ 整除性。R1132 §3 的 $\omega^{-3}$ 奇尖点线（$s=3$, $B_8=-1/30$）与此方向一致；本文未将 (AH.1) 的二层标准类视为那条一层线的拉回。

## 2. 有理点在非 p 位的完整估值

$[U_{jk}]$ 的非 $p$ 估值由 R1252 (AS.3) 给出。对 $W_{jk}$，在给定非 $p$ 位可先作素于 $p$ 的扩张，最后将 $p$ 整除性下降。$E[p]$ 的整个定义域次数整除 $2(p^2-1)$。潜在好约化时，还可加 $E[\ell']$ 使其好约化，取 $\ell'\in\{3,5\}$ 不同于本处剩余特征：潜在好时惯性像有限，$\mathrm{GL}_2(\mathbf Z_{\ell'})\to\mathrm{GL}_2(\mathbf F_{\ell'})$ 的核无有限非平凡子群，故该扩底下惯性平凡，由 Néron–Ogg–Shafarevich 判据得好约化。这些扩张次数的素因子都小于 $p$。在好模型上每个非零 $p$ 点约成非零 $p$ 点，故与任何约化不在 $O$ 的二核横坐标不同。约化在 $O$ 的二核（可在剩余特征二发生）的横坐标有负估值，给所有 $p$ 点同一估值。于是 augmentation 使该位的交比乘积估值为零。

潜在乘法时再作至多二次扩张取 split Tate 曲线。在包含全部二挠和 $p$ 挠的域上，$q^{1/p}$ 和 $q^{1/2}$ 的估值为整数。$b\ne0$ 时 $x(P)$ 的估值为 $\min(b,p-b)v(q)/p$，而 $x(\pm q^{1/2})$ 的估值至少 $v(q)/2$；$b=0$ 的非零 $\zeta_p^u$ 在恒等 torus 上的横坐标为单位。剩余特征奇时，$-1$ 与这些 $p$ 次根的约化相异，故相对 $x(-1)$ 的差在所有行都是单位；在二特征时，$x(-1)=-1/4+O(q)$ 有负估值，所有差给同一个估值。因而每个核的估值只依 $b$，(AH.3) 逐行给 $p$ 倍。综上 $W_{jk}$ 在 $K$ 所有非 $p$ 素位的估值为 $p$ 倍，不需 $L$ 自身在那里未分歧。非 $p$ 局部类可各取单位代表，其 $p$-Kummer 扩张均未分歧，故任意一正一奇类的当地 Hilbert 符号为一。

## 3. 所有 p 位及准确的局部迹

置 $a_j=\frac13\sum_k[U_{jk}]$、$b_j=\frac13\sum_k[W_{jk}]$，两组三坐标都和零，差还原原交比。由 $L$ 在 $p$ 未分歧，有 $\operatorname{Gal}(K/\mathbf Q)=S_3\times\operatorname{Gal}(K_0/\mathbf Q)$，每个 $p$ 位的分歧度 $p-1$，剩余度为 $f$。选择一位，统一取 $\pi=\zeta_p-1$，$k=\mathbf F_{p^f}$。以 $U_i=1+\pi^i\mathcal O$ 表示当地单位过滤。$a_j$、$b_j$ 的圆分角色分别为 $\omega^4,\omega^{p-4}$，故在当地 Kummer 商分别可由
$$
       1+A_j\pi^4\bmod U_5,\qquad
       1+B_j\pi^{p-4}\bmod U_{p-3}                            \tag{AH.4}
$$
给出，$A_j,B_j\in k$ 唯一。理由是 $U_i/U_{i+1}$ 在 tame 圆分群上的作用为 $\omega^i$，$U_{p+1}$ 为 $p$ 次幂（对数除 $p$ 后落入 $\pi^2\mathcal O$）；$U_p/U_{p+1}$ 仅有 $\omega$，valuation 与剩余单位不给这两角色。非平凡 $p$ 次幂的 principal-unit 部分至少在 $U_p$。取幂等元后可删去低于目标的全部其它角色。

规定局部 Kummer 符号用第二变量的 local Artin 作用于第一变量的 $p$ 次根，uniformizer 对未分歧扩张作 arithmetic Frobenius。对 $x=A\pi^4+O(\pi^5)$、$y=B\pi^{p-4}+O(\pi^{p-3})$，有
$$
 \log_{\zeta_p}(1+x,1+y)_p=-4\,\operatorname{Tr}_{k/\mathbf F_p}(AB).
                                                                    \tag{AH.5}
$$
这里 $\log_{\zeta_p}$ 只表示根单位的离散指数。证明用两个 Steinberg 关系 $\{1+x,-x\}=\{1+x(1+y),-x(1+y)\}=0$，相减得
$\{1+x,1+y\}=-\{1+xy/(1+x),-x(1+y)\}$。第一个新自变量模 $U_{p+1}$ 等于 $1+AB\pi^p$。因为 $p/\pi^{p-1}\equiv-1\bmod\pi$，方程 $(1+\pi z)^p=1+s\pi^p$ 化为 $z^p-z=s\bmod\pi$，导数为单位，给真正未分歧 Kummer 扩张；Frobenius 在其 $p$ 次根上的乘因子为 $\zeta_p^{\operatorname{Tr}s}$。因此第二自变量仅贡献其估值四。若 $A$ 或 $B$ 为零则当项加深一层，符号为一。反向 reciprocity 规范只使整个式同时反号。

固定三指标次序，令
$$
 \mathcal D=\sum_{\rm cyc}(A_jB_k-A_kB_j).                    \tag{AH.6}
$$
对 $g\in S_3$，(AH.2) 在共轭 $p$ 位同搬两组三根：循环取向给 $\epsilon_2(g)$，第二包的系数再给 $\epsilon_N(g)$。纠缠时其积为一。当地的未分歧 Frobenius 同理使 $\mathcal D^p=\mathcal D$，所以 $\operatorname{Tr}\mathcal D=f\mathcal D$。对每个**有序**配对的全局 Hilbert 互反再作 (AH.6) 的交错和。非 $p$ 位已在 §2 消掉，$K$ 无实位；共有 $6/f$ 个 $p$ 位，全部传回所选处后得到
$$
             0=(6/f)(-4)f\mathcal D=-24\mathcal D ,
 \qquad \boxed{\mathcal D=0}.                                 \tag{AH.7}
$$
因两包各自和零，在特征 $p>3$，(AH.6) 为两坐标行列式的三倍。因而原有理点的两套实际当地向量必须线性相关。它是不同权、保留交叉和次序的必要式；两正权包的普通 cup 在 $F^+L$ 的各 $p$ 位本就因不含 $\mu_p$ 而为零。

## 4. 原 Gaussian 两包的完整首系数

在 R1071 与 R1135 的同一个 Gaussian fine frame 中，保持 $\varpi^{p^2-1}=p$、$\rho=\varpi^{p-1}$、$\Gamma=\overline{\pi/\varpi^{p+1}}$、$\beta_0$、$\tau=\lambda_{\rm src}t_*$。对参考 $j,k=0,e,-e$ 置
$$
 D_d^{jk}=[T^{d-1}]\frac{d}{dT}\log r_{jk}(P(T)).
$$
这是实际 CM reference 的微分展开；$r_{jk}$ 在 $O$ 的首项是一，不用含极的除法函数作替换。令 $R_+=4,R_-=p-4$，$C_+=p+1,C_-=(p+1)/2$。对任取的这两个 $R$，$N=(p+1)R$、$d_i=N-(p-1)i$。则 (AH.4) 的**差坐标**在两种情形分别准确为
$$
 A_j-A_k\ \text{或}\ B_j-B_k
 =-\frac{C_\pm}{\Gamma^R}\left[
       \frac{\beta_0^N D_N^{jk}}N+
       \sum_{i=1}^4\beta_0^{d_i}\tau^i D_{d_i}^{jk}
                    \frac{\binom{d_i-1}{i-1}}i\right].          \tag{AH.8}
$$
前三根共用同一 $\pi$。这给个别 $A_j,B_j$，因为两包各自取三个差的三分之一。没有删去 $D_N$ 或其余低次项。

证明依 R1071 的 $T(P_v)=\varpi\beta_0(v+\rho\tau v^p)+O(p\varpi)$。用原全非零向量模 $\pm$ 的乘积，换 Teich 权后根正交指数为 $D\equiv N\bmod p^2-1$；正权用 $1/m$，奇权用 $1/(p-1)$，故根和分别为 $C_+,C_-$。换权差为 $p$ 乘一件同层 norm-壳单位的对数：完整壳层积在 cyclotomic 加不分歧底的整数环，绝对分歧度至多 $p-1$，去根单位后 log 至少有 cyclotomic 阶一。故这个误差严格在 $N$ 以上。换入近似 $p$ 点或参考系数的相对误差均在 $1+p\mathcal O$，log 的 $\varpi$ 阶至少 $p^2-1>N$。其余高层 $D=N+s(p^2-1)$ 的分母检查同 R1071 §§4–5：$i>0$ 用 $D_d\binom{d-1}{i-1}/i$，欲流回需 $p^s\mid i,d$；$s=1$ 与 $D\equiv R-1\ne0\bmod p$ 矛盾，$s\ge2$ 与 $D<(s+1)p^2<p^{s+1}$ 矛盾。$i=0$ 时 $s=1,2$ 用 $R-1,R-2\ne0\bmod p$，$s\ge3$ 用 $D<p^s$。在 $D=N$，正权直接 $i\le4$；奇权 $4<i\le\lfloor N/(p-1)\rfloor<p$ 时 $d_i-1\bmod p=i-5<i-1$，Lucas 使该项为零。两权的 $i=1,2,3,4$ 因子分别是 $(1,5/2,5,35/4)$ 与 $(1,-3/2,1,-1/4)$。模 $\pi$ 的 Kummer 单位系数等于相同的 leading log，因目标级数阶至少四。式中 $\Gamma^{-R}$ 正好将 $\varpi^N$ 系数换成 $\pi^R$ 系数。

实际两 twist 仍按 R1245 §4 的归一方块运输：$j'=\alpha^2j,\ T'=\alpha^{-1}T$、$D_d'=\alpha^d D_d$、$\beta_0'=\alpha^{-1}\beta_0$、$\tau'=\tau$，同标记 $\Gamma$ 固定，故 (AH.8) 连常数逐项相容。变换 Cartan 标记 $b$ 时按原 Weil 根与 norm 一起运输；反转有向 Cartan 使奇包换号，(AH.7) 的零条件保持。

指定的奇四次项确实非零。$d_4=p(p-7)$，实际 $d\log$ 的 Cartier 恒等式给 $D_{d_4}^{jk}=(D_{p-7}^{jk})^p$。在安全低权，R1135 (1135.21) 的除法给 $d\log r_{jk}/dT=2(\zeta_j-\zeta_k)-2(j-k)T$，所以 $D_{p-7}^{jk}=-2(G_{p-7}(E_j)-G_{p-7}(E_k))$。若 $G=G_{p-7}(E_a)$，则由 $1+i$ 的 Gaussian 同源 $G_{p-7}(E_0)=G/8$，R1135 (1135.26) 给 $G_{p-7}(E_e)=121G/128$。因此
$$
 D_{p(p-7)}^{0e}=(210G/128)^p\ne0                            \tag{AH.9}
$$
由 R1135 (1135.4)，$G$ 为单位；$210$ 的素因子均小于 $p$。本式与 (AH.8) 给真正奇交比模单位的非零四次项，与无关 $c$ 的权相符。正包按 R1250 (UR.5) 即原二商标签差的固定尺度；不需要奇权的圆单位分母。两套各自非零不足以证明 (AH.6) 作为节点函数非零。

## 5. 角色条件的范围

若 $\epsilon_N\ne\epsilon_2$，同一有序交错和在所有 $p$ 位传送后带角色 $\epsilon_N\epsilon_2$，平均不能由上述论证给单一 $p$ 位零式。在传递 $S_3$ 情形，$\mathrm{Std}\otimes\mathrm{Std}=\mathbf1\oplus\epsilon_2\oplus\mathrm{Std}$ 且 $\wedge^2\mathrm{Std}=\epsilon_2$；若 $\epsilon_N$ 独立于 $L$，在 $LK_0$ 再加其二次域后同样被该独立 involution 消去。普通正层投影也不会制造奇权。

$\epsilon_N$ 在复共轭上为负：复共轭是非标量 involution，而 nonsplit Cartan 中没有这样的 involution。因此纠缠迫三次核域判别式为负。在 $p$-good supersingular 情形，$E[p]$ 的惯性含 niveau-two 基本角色的非标量 Cartan 元，算术 Frobenius 对它作 $p$ 次幂共轭，故 $\epsilon_N(\operatorname{Frob}_p)=-1$。等价地可在 R1071 的同一惯性 Cartan 和半线性 Frobenius 标记中直接读取。故纠缠还要求 $p$-Frobenius 在 $E[2]$ 上为 transposition；Gaussian 两支中只有 $e^2=-a$ 在 $\mathbf F_p$ 无解的那条 good reference 符合。因另一 quartic twist 把 $a$ 乘非平方，这一局部必要条件本身已经区分两条支。但它没有把全体原有理点限制在纠缠支，也没有证明剩下那条线上 (AH.6) 的每个目标节点非零。原 Gaussian 全 mask 及 Serre 目标继续开放。


## 6. 在两条实际 Gaussian 线上，完整行列式恒等消去

在这里有进一步的确切判定。两套读数连同各自的常数项都严格成比例。取任意两个二核 $j,k$，记
$$
 S^{jk}_{u,v}=[T^u U^v](\widehat{\mathscr K}_j(T,U)
                          -\widehat{\mathscr K}_k(T,U)),
 \qquad \widehat{\mathscr K}_j=e^{-jTU}\mathscr K_{E_j}.
$$
这是特征零上先相减再按下文付整性的指定读数；$S^{jk}_{u,v}=S^{jk}_{v,u}$。对 $R=4,p-4$ 及 $0\le i\le4$，令 $u=R-i,\ v=p-R-i,\ r=v+1$，则有
$$
 D_{d_i}^{jk}=
 -\frac{2(S^{jk}_{u,v})^p}
        {(2\delta)^v(R+i-1)!}.                                \tag{AH.10}
$$

证明用原曲线的平移，避免在任一商上假设另一个高权 Appell 公式。置 $x_Q(T)=x(P(T)+Q)$、$y_Q(T)=y(P(T)+Q)$、$\zeta_Q(T)=\zeta(T+Q)-\zeta(Q)$。R1079 的原 Deuring 加法律，取 $Q_j=-Q_j$ 后给
$$
 \Psi(P+Q_j)-\Psi(P)=m_j(P)^p,\qquad
 m_j=y/(x-j)=\zeta_{Q_j}-\zeta .
$$
也可由 $D\Psi=\delta$ 知左侧是 $p$ 次幂，在 $O,Q_j$ 的两个 $p$ 阶极首项与 $m_j^p$ 相同；其 $p$ 次根仅有简单极，差遂为常数，再由奇性消去。将 R1116 (1116.2) 的原短 carry 代入得 $\Psi(P+Q_j)=\delta T+(Z(T)+m_j(T))^p+O(T^{p^2})$。$Z(T)+m_j(T)$ 在 $O$ 正规，至本次所需的 $T^{R-i}$ 次与 $\zeta_{Q_j}(T)$ 相同；$R-i\le p-4$，没有约化整条高尾 zeta。

对 $d\log r_{jk}/dT=2(\zeta_{Q_j}-\zeta_{Q_k})$ 作 $\ell=R+i-1$ 阶 invariant 导数，得到 $-2(D^{R+i-2}x_{Q_j}-D^{R+i-2}x_{Q_k})$。提取 $T^{p(R-i)}$ 后，左边的乘子 $(d_i-1)_\ell\equiv(R+i-1)!\bmod p$，包括 $R+i=p$ 的末端。取 $r=p+1-R-i$，两种 $R$ 及所有 $i$ 均有 $1\le r\le p-3$。R1116 (1116.26) 是原椭圆曲线上的有理函数恒等式，故可逐个代 $P+Q_j$，
$$
 D^{R+i-2}x_{Q_j}
 = \mathcal C_r(\Psi(P+Q_j);x_{Q_j}^p,y_{Q_j}^p,a^p)/
                 (r!\delta^{r-1}).
$$
展开时 $\delta T$ 的次数 $\nu$ 在 $0,\ldots,r<p$，其余均为 $p$ 次方，故读取指定 $p$ 倍指数只有 $\nu=0$。平移后的 $x_{Q_j},y_{Q_j},Z+m_j$ 全部在 $O$ 正规，$O(T^{p^2})$ 的短 carry 误差没有被极点降阶；微分和 additive 参数替换亦安全，因为所用原指数 $d_i-1<p^2-1$。特别这些界也覆盖 $i=0$ 的常数项，无需对裸的总次数 $p$ 核逐项作约化。

由完整 Appell 定义
$$
 \mathcal C_r(\zeta_{Q_j};x_{Q_j},y_{Q_j},a)
 =r![U^{r-1}]\mathscr K_{Q_j}(T,U),\qquad
 \mathscr K_{Q_j}=e^{-\zeta(Q_j)U}\mathscr K(T+Q_j,U).
$$
因 $r\le p-3$，其有限 Appell 系数、及平移后在 $T$ 至 $u\le p-4$ 的读取均整。R1135 (1135.23) 的分布式给
$$
 \mathscr K_{Q_j}(T,U)-\mathscr K_{Q_k}(T,U)
 =\widehat{\mathscr K}_j(T,U/2)-\widehat{\mathscr K}_k(T,U/2).
$$
所以这一次读数等于 $2^{-v}S^{jk}_{u,v}$，且其整性在 $i=0$ 也已由左边的平移公式单独付清。这证明 (AH.10)，保留了三个核、刚化指数与原 Frobenius 次方。

将 (AH.10) 代 (AH.8)。对 $i\ge1$ 用 $\binom{d_i-1}{i-1}/i=(R+i-1)!/(i!R!)$ 模 $p$，对 $i=0$ 用 $N\equiv R\bmod p$。两包的实际差分别为
$$
 F_R\sum_{i=0}^4
   \frac{(2\delta\tau\beta_0^{1-p})^i}{i!}
       (S_{R-i,p-R-i}^{jk})^p,\qquad
 F_R=\frac{2 C_\pm\beta_0^{(p+1)R}}{\Gamma^R R!(2\delta)^{p-R}}.
                                                               \tag{AH.11}
$$
$R\leftrightarrow p-R$ 把两个核指数交换，(AH.11) 的内部全部相同。用 Wilson 给 $(p-4)!=1/6\bmod p$，故两套真实向量准确满足
$$
 \boxed{\quad B_j=\Lambda A_j\ (j=0,e,-e),\qquad
  \Lambda=72\left(\frac{2\delta\,\beta_0^{p+1}}{\Gamma}\right)^{p-8}
   \ne0 .\quad}                                                \tag{AH.12}
$$
这里的 $A_j,B_j$ 是各自和零的三坐标，所以所有差相等已足以逐个定标。$\Lambda$ 在同一不分歧物理 frame 中使用，不预设其属于 $\mathbf F_p$。在两条下降线之间，(AH.8) 的逐系数运输已给对应的 $\Gamma,\beta_0,\delta$ 同搬；若改变有向标记，奇权须同时变号。于是 (AH.7) 在**整个** Gaussian 局部圆盘族上恒成立，包括 (AH.9) 为单位时及 $S=0$ 的非对称方差情形。这条全局必要式不排除任何 Gaussian 节点，原因正是同一个实际平移 Appell 核的对称性。其它 supersingular 分量尚未由本节判定，未对未被充分观测的三商方差赋零。

来源为 [R1067](R1067-original-cuspidal-labels-supported-only-at-p.md)、[R1071 §§3–6、11、15](R1071-original-p-local-cuspidal-label-polynomials.md)、[R1132 §§2–4](R1132-original-full-Cartan-odd-cusp-and-constant-K2-torsion.md)、[R1135 §§8–10](R1135-original-Gaussian-low-row-fiber-constraint.md)、[R1245](R1245-original-Gaussian-complete-two-isogeny-trace-and-split-node.md)、[R1250](R1250-original-unsmoothed-two-torsion-cross-ratio-and-standard-cusp-module.md) 与 [R1252](R1252-original-global-Artin-specialization-and-relative-cubic-Kummer-constraint.md)。R1146 的正商 proper 杯积和 R1132 的单层奇尖点线未作这里的有向二层交错 Hilbert 收缩。本篇全为纸面推导，无数学程序执行。
