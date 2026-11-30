# R1572：同一全负原分母的两条 Frey 曲线、固定 CM 生成元与同一交替配对

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume / root。

**状态：已证明（所列原全负假设下的条件公式）。** 全文纸证；未证明实际支集必满足这些检测，也未排除所得变量曲线的三阶 Sha。沿 R1336、R1433、R1452、R1529、R1553、R1558 原四域同指标假设，$B_p(G_d)=Z^p>1$，$d=19,43,67,163$，$p\equiv11\bmod12$ 在 $K=\mathbf Q(\sqrt{-d})$ 惰且充分大。$A=A_d$ 取原极小判别式 $-d^3$ 的 CM 曲线，$F=F_p$ 取原六标记重建的真有理曲线，$F'=F^{(-d)}$。$N=\{\ell:\ell\mid Z\}$ 为无重有限集。本篇主式假设 $N$ 全负，即每个 $\ell\equiv-1\bmod p$；原先的 $\rho,\tau,c_0$ 等任一零支均容许。

## 1. 固定基线与两套有理标记

四个 $A$ 的原极小式统一为 $y^2+y=x^3+ax+b$。下表的 $U$ 是真正自由生成元，符号并无影响。

| $d$ | $(a,b)$ | $U$ | LMFDB |
|---|---|---|---|
|19|$(-38,90)$|$(0,9)$|[361.a2](https://www.lmfdb.org/EllipticCurve/Q/361/a/2)|
|43|$(-860,9707)$|$(17,0)$|[1849.b2](https://www.lmfdb.org/EllipticCurve/Q/1849/b/2)|
|67|$(-7370,243528)$|$(201/4,63/8)$|[4489.b2](https://www.lmfdb.org/EllipticCurve/Q/4489/b/2)|
|163|$(-2174420,1234136692)$|$(850,68)$|[26569.a2](https://www.lmfdb.org/EllipticCurve/Q/26569/a/2)|

[Rodriguez Villegas, *On the Taylor coefficients of theta functions of CM elliptic curves*, §3.1](https://frvillegas.github.io/pdf/frv-cm-theta.pdf) 列这四个 Gross 模型及 $A(\mathbf Q)\simeq\mathbf Z$。上表各数据页还给解析秩一；四导子皆小于 $500000$，在[原库的严格模符号/生成元认证范围](https://www.lmfdb.org/EllipticCurve/Q/Reliability)。[Zhang, Annals 153 (2001), Theorem A, p.28](https://web.math.princeton.edu/~shouwu/publications/Heegner01.pdf) 在全实底 $\mathbf Q$、权二平凡中心特征、解析秩一给有限 $\Sha(A/\mathbf Q)$。因而排固定的有限多个素数后，
$$
        \mathrm{Sel}_p(A/\mathbf Q)=\mathbf F_p\delta_p U.
$$
前述固定阈值与 $Z$ 无关。下文的三挠结论无须 $\Sha(A)[3]=0$。

由原 R1336 PM.2，$F[6]\simeq A[6]$ 辛，$F[p]\simeq A[p]$，后一 Weil 乘子不预定。置 $J=[\sqrt{-d}]$，$gJg^{-1}=\epsilon_K(g)J$，$J^2=-d$。故复合 CM 算子和扭同构得到有理 $d$ 同源 $A^{(-d)}\to A$。它在 $3,p$ 上可逆，其在 $6$ 上的 Weil 乘子为 $d\equiv1\bmod6$。分别扭原标记再复合于此同源，实际识别 $F'[p]$、$F[p]$ 与同一 $V=A[p]$，也实际识别双方三挠与同一 $A[3]$。各 Weil 乘子为非零标量，局部正交补及下述子空间均有意义。这一步未将 $J$ 当作 $F$ 自身的有理 CM。

## 2. 同一真实支集的两种相反局部条件

由 R1336 §2、R1433 §2，$N$ 避开 $2,3,d,p$，$A$ 在 $N$ 全部真好；$F$ 在 $N$ 真乘法，极小判别式赋值 $6p v_\ell Z$，在其它有限位除 $d$ 都好。$F'$ 在 $N$ 也是乘法，在 $dN$ 外真好。三曲线在 $d$ 的 $V$ 均无惯性不变量，因为实际惯性有四阶元，其平方为 $-1$；对 $V^*(1)=V$ 同样如此。$d\ne p$ 的局部 Euler 公式给 $H^1(\mathbf Q_d,V)=0$。在 $p$ 三者真好，原 $V$ 的有限平坦模型由其泛纤维唯一（Raynaud 的 $e<p-1$ 全忠实性，底为 $\mathbf Z_p$；参 R1427）。好模型的 fppf Kummer 列及 $H^1(\mathbf Z_p,\mathcal E)=0$ 给相同的 Kummer 子空间 $H^1_{\rm fl}(\mathbf Z_p,\mathcal V)$；后一个消失由光滑 Hensel 与有限域 Lang 定理。其余 $q\notin N$ 的好位条件都是未分歧，实位为零。所有陈述对系数 $3$ 也成立，在 $3$ 本位用 $e=1<3-1$；在 $p$ 用素于 $p$ 的好约化；在 $d$ 用相同四阶元。

对负 $\ell$，R1558 给 $\ell$ 在 $K,K_0=\mathbf Q(\sqrt{-3})$ 同时惰，故 $\ell\equiv-1\bmod3$，$a_\ell(A)=0$。对 $j=p,3$，$V_j=A[j]$ 在 $\ell$ 的算术 Frobenius 有互异特征值 $1,-1$。定义
$$
 U_{\ell,j}=H^1(\mathbf Q_\ell,V_j^+),\qquad
 W_{\ell,j}=H^1(\mathbf Q_\ell,V_j^-).
$$
此处 $V_j^\pm$ 指对应 Frobenius 特征线。前者是完整未分歧线：平凡模的驯惯性贡献须被 $\ell-1$ 杀，而 $j\nmid\ell-1$。后者是完整分歧线：$V_j^-\simeq\mu_j$，$\mathbf Q_\ell^\times/(\mathbf Q_\ell^\times)^j$ 由一个均匀元生成。局部 Weil–Tate 对偶使两线自消、互为完全对偶。

好 $A$ 的条件为 $U_{\ell,j}$。若 $F$ 分裂乘法，则 Tate 参数 $q_T$ 的估值 $6p v_\ell Z$ 是 $j$ 倍且各单位都是 $j$ 次幂，故 $q_T\in\mathbf Q_\ell^{\times j}$。Tate 均匀化的 Kummer 像来自连通 $\mu_j$，均匀元类非零，故条件是 $W_{\ell,j}$。若 $F$ 非分裂乘法，有理分量群阶至多二；恒等分量中 $[j]$ 的逆像在最大未分歧扩张中存在，因为约化环面在代数闭剩余域上可除、形式核上 $j$ 可逆。因此条件包含在 $U_{\ell,j}$，又由局部自对偶（或点群模 $j$ 的阶为 $j$）得等号。$F'$ 将这两种情况对换，因为 $\epsilon_K(\mathrm{Fr}_\ell)=-1$。在同一标记中，未分歧线和 $\mu_j$ 分歧线由 Frobenius 两特征空间本身指定，扭后用 $J$ 的运输没有额外线选择。

置 $S=\{\ell\in N:F\ \text{在}\ \ell\ \text{分裂乘法}\}$。可在原 $F$ 的任意 $\ell$-极小式上由 $-c_6(F)$ 的二次剩余号检测 $S$；此处 $\ell>3$ 且 $c_6$ 为单位。$F'$ 的对应集为 $S^c=N\setminus S$。以下均用同一个 $S$。

对每个负 $\ell$，$\#A(\mathbf F_\ell)=\ell+1$，且该群循环。的确较小不变因子同时除 $\ell-1$ 和 $\ell+1$，所以至多二。R1336 §4 给二除域为全 $S_3$，判别式平方类 $-d$，惰性于 $K$ 的好 $\ell$ 的 Frobenius 为换位，因而仅一非零有理二挠，排除较小因子二。故对 $j=p,3$ 有不含离散对数的判据
$$
 a_{\ell,j}:=\operatorname{loc}_\ell(\delta_jU)\ne0
       \quad\Longleftrightarrow\quad
       [(\ell+1)/j]\bar U\ne O .                                      \tag{A}
$$
$U$ 在负位约化定义良好，约化诱导模 $j$ 的同构。即使 $j^2\mid\ell+1$，(A) 仍然成立。特别对有界 $(\ell+1)/p$，充分大的 $p$ 逐位给 $a_{\ell,p}\ne0$，因为固定有限多个非零有理倍点仅在有限多个好素数约化到 $O$。

## 3. 同一个交替型给两条实际 Selmer 维数

缩记 $U_N=\bigoplus_{\ell\in N}U_{\ell,p}, W_N=\bigoplus_{\ell\in N}W_{\ell,p}$。在 $N$ 外取上述原共同自对偶局部条件，在 $N$ 内全部放宽，取全球上同调在 $U_N\oplus W_N$ 的实际限制像 $B$。Poitou–Tate 正交性给 $B=B^\perp$；这正是 [Mazur–Rubin, *Finding large Selmer rank via an arithmetic theory of local constants*, Annals 166 (2007), Proposition 1.3 的证明，pp.583–584](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf) 中放宽/严格两条件在局部直和内的像。记
$$
 L=B\cap U_N=\langle(a_{\ell,p})_{\ell\in N}\rangle,\qquad
 W_0=\operatorname{Ann}_{W_N}L .
$$
等式用 §1 的固定完整 Selmer 群。全部 $N$ 处严格为零的全球群维数是 $1-\dim L$。由 $B=B^\perp$，$\dim B=\#N$，在 $W_N$ 上的投影正好是 $W_0$。对 $w,w'\in W_0$ 取 $z+w\in B$，定义
$$
                     T_N(w,w')=\langle z,w'\rangle .
$$
另一选择只差 $L$，所以定义良好；$B$ 自消及局部 Weil–Tate 配对在 $H^1$ 上对称给 $T_N(w,w')=-T_N(w',w)$，$p$ 为奇故交替。横向基和每条线的规范可同时改变，以下两秩不受影响。

对 $C\subset N$ 置 $r_C=\dim\mathrm{pr}_{U_C}L$，$W_C^0=W_C\cap W_0$，$\dim W_C^0=\# C-r_C$。全球条件的局部像为 $B\cap(U_{C^c}\oplus W_C)$。它在 $W_C^0$ 的像恰为 $T_N|_{W_C^0}$ 的根：$z$ 能以 $L$ 调整至 $U_{C^c}$ 当且仅当它配 $W_C^0$ 全零，因为 $(W_C^0)^\perp=U_{C^c}+L$。该投影核维数为 $\dim L-r_C$。加上原严格核得精确两式
$$
\begin{split}
 \dim\mathrm{Sel}_p(F/\mathbf Q)
    &=1+\#S-2r_S-\operatorname{rank}(T_N|_{W_S^0}),\\
 \dim\mathrm{Sel}_p(F'/\mathbf Q)
    &=1+\#S^c-2r_{S^c}-\operatorname{rank}(T_N|_{W_{S^c}^0}).          \tag{B}
\end{split}
$$
同一 $A[p]$、同一 $B$、同一 $T_N$ 同时给两式。特别两维数之差模二等于 $\#N\bmod2$。$\#S=1$ 时，如 (A) 在该素数非零，第一维数为零；如 (A) 为零，第一维数恰为二。$\#S=0$ 时为一。相同陈述应用于 $S^c$ 得到第二维数。对一般 $N$ 未算的交替秩在 (B) 中保留。

尤其两个不同负素数各一处分裂，且 (A) 在两处对 $p$ 皆非零，则两个 Selmer 均为零。二次域上分解把 $\mathrm{Sel}_p(F/K)$ 的正负空间分别识别为上式两群：逐位限制/核限制与 Kummer 相容，二在 $\mathbf F_p$ 可逆。因此 $F(K)$ 秩零且 $\Sha(F/K)[p]=0$。该结论直接限制原 $F$，不要求 $A_d$ 和 $M_d$ 两种标记在一个挠点上相等。

## 4. 六标记将两次降低变成实际的三阶主齐性空间

(B) 若给 $\mathrm{Sel}_p(F)=0$，则 $F(\mathbf Q)$ 秩零。若还满足对每个 $\ell\in S$ 有 $[(\ell+1)/3]\bar U=O$，则原 $\delta_3U$ 经真模三标记运输至 $F$ 后，在发生局部条件转换的所有位皆为零。在 $N\setminus S$ 它保留未分歧条件，在 $N$ 外由 §2 保留原条件，故得到非零 $\mathrm{Sel}_3(F)$ 类。这个类非零来自 $U$ 是自由生成元及全球标记同构。$F(\mathbf Q)[3]=0$，因为 $A[3]$ 绝对不可约（R1336 §4）；结合秩零得 $F(\mathbf Q)/3=0$，故它在 $\Sha(F/\mathbf Q)[3]$ 中仍非零。$F'$ 用 $S^c$ 有完全相同的结论，其参考模三标记为 §1 中实际的有理 CM 同源复合。这里没有假设 $\Sha(A)[3]=0$。

特别在 §3 的两负素各一处分裂且 $p$ 两处检测均非零的情形，若两处三检测均为零，这两个三阶主齐性类限制到 $K$ 后分属正负本征空间。限制单射由核限制与二可逆，反号来自 $K$ 上识别 $F'\simeq F$ 的二次扭下降。故
$$
          \operatorname{rank}F(K)=0,\qquad \Sha(F/K)[p]=0,\qquad
                     \dim_{\mathbf F_3}\Sha(F/K)[3]\ge2 .             \tag{C}
$$
没有将 (C) 本身当作排除全负 $Z$。其两个素数和所有检测均指同一个实际 $Z$；素数个数更大、生成元局部检测全零、或交替型退化的分支仍按 (A)、(B) 保留。


**复核记录与使用范围。** root 已逐项核固定四个极小模型及真正生成元、解析秩的认证范围与 Zhang Theorem A 的有限 Sha 条件；独立读 Mazur–Rubin Proposition 1.3 的自正交像来源，并纸核同一超曲直和中的交替图、严格核及式 (B)。局部两条线、有限平坦本位、CM 同源的模三运输、循环约化群的判据 (A) 和两个正负三阶类全保。这里的阈值只排固定四个 $A_d$ 的有限坏素数；未给变量 $F$ 的 Sha 上界，不把 (C) 本身作为矛盾。O0–O6 及全部无 CM 椭圆曲线的主目标仍 OPEN。
