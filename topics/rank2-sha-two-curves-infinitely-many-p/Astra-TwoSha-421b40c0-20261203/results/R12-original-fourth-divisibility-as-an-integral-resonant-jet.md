# R12. The original fourth divisibility is an integral resonant jet of a four-step algebraic leaf system

**已证明。** 原共同 $\Phi_3$ 的指定第 $p-1$ 项能在一个固定的四步代数叶向连接上精确识别。其整条件是共振次数 $p$ 的唯一非平凡 Smith 因子 $p^4$。在惰素数，普通模 $p$ 曲率在泛点已有显式非零的混合分量。原点的模 $p$ 水平 $p$ 阶截面总存在，最低积分层则在次数 $3p$ 遇到原权三的非零障碍，在与原 $p$ 相同的模四支上也有次数 $5p$ 的原权五障碍。这些后续次数不判断次数 $p$ 的四重整条件。素数无穷性仍未得证。

## Fixed algebraic system

Use the exact $G_d,G=G_{137}+(1+i)G_{219}, W, Z=Y/W=\bar\lambda z_E$, $B=\log W$ and $D=1+Y\partial_Y$ of [the marked function](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md) and [the all-prime digit](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md). The differential $dZ=\bar\lambda\,dx/(2y)$ is algebraic on $E_1$. Near $O$ put $s=dZ/dY$, an algebraic unit with $s(O)=1$. Consider $E_1\times\mathbf G_a$ with additive coordinate $u$, and on its function field the leaf derivation
$$
 \theta=\delta+\partial_u,\qquad dZ(\delta)=1.
$$
The original characteristic-zero leaf is $u=Z(Y)$ with integration constant zero. On the blowup chart $u=Yv$ put
$$
 T=Ys\,\theta,\qquad T(Y)=Y,\qquad T(v)=s-v .
$$
Here $T$ is regular at the tangential point $x=(O,1)$ and vanishes there. On its original leaf $v=Z/Y$, the formal function $b=-\log v$ is $B$. Write $l_j=b^j/j!$, $0\le j\le3$, and take the algebraic triangular linear system along $T$
$$
 T l_0=0,\qquad T l_j=(1-s/v)l_{j-1},\qquad
 T h_j=h_{j-1}+YG(Y)l_j,\qquad h_{-1}=0.                         \tag{1}
$$
Take the solution with $l_0=1$, $b(0)=0$, $h_j(0)=0$. All coefficients of this leafwise system are fixed algebraic functions, regular on a neighbourhood of $x$ in this chart. A flat connection on the entire surface is not asserted.

Writing $S_{j,n}=[Y^{n-1}]GB^j/j!$, the exact characteristic-zero recursion on the original leaf is
$$
 n h_{j,n}=h_{j-1,n}+S_{j,n},\qquad h_{j,n}=[Y^n]h_j .
$$
For $n\ge1$ it gives $h_{3,n}=\sum_{j=0}^3 S_{j,n}/n^{4-j}$. Thus
$$
 h_{3,p}=-\frac{2}{p}[Y^{p-1}]\Phi_3,\qquad
 \Phi_3=-\frac12\sum_{j=0}^3 D^{j-3}(GB^j/j!).                  \tag{2}
$$
This is an equality for the original series, including all the lower integral terms and $GB^3/3!$.

## The integral resonant obstruction

Put $R_p=\mathcal O_L\otimes\mathbf Z_p$ as in R4 and omit the fixed bad primes. Its $S_{j,p}$ are integral for sufficiently large $p$ of both splitting types: $G(0)=0$ and R4's truncation through degree $p-2$ removes the only possible boundary denominator. The same argument gives integral sources in all lesser positive degrees. At these lesser degrees $n$ is a unit; the initial $h_j$ coefficients are integral. At $n=p$ put $S_j=S_{j,p}$ and let $N_4$ be the lower shift matrix with three subdiagonal ones. The exact matrix is
$$
 (pI-N_4)(h_{0,p},h_{1,p},h_{2,p},h_{3,p})^{\mathsf t}
      =(S_0,S_1,S_2,S_3)^{\mathsf t}.
$$
Its Smith factors are $1,1,1,p^4$: the consecutive subdiagonal minors include a unit in each size up to three and its determinant is $p^4$. Equivalently the unique obstruction to the four coefficients being integral is
$$
 S_0+pS_1+p^2S_2+p^3S_3\pmod{p^4R_p}.                          \tag{3}
$$
Indeed the last coefficient is this numerator divided by $p^4$. Integrality of the last forces each shorter prefix to have its required divisibility. By (2), (3) vanishes exactly when $[Y^{p-1}]\Phi_3\in pR_p$, and hence exactly when the two native rational $c_p(d)$ lie in $p^4\mathbf Z_p$, by R4. At inert primes $v=Z/Y$ and $b=B$ have integral jets through degree $p$: the first potentially occurring denominators of $Z/Y$ are $4j+1$, none a multiple of $p\equiv3\bmod4$ in that range, and $W-1=O(Y^4)$ controls logarithmic denominators. Thus this is an integral prolongation test for the complete original solution of (1) through degree $p$ there. At split primes the base logarithm may itself have a boundary denominator; the equalities of the $h_j$ coefficients and criterion (3) remain valid.

In contrast, reducing the matrix equation modulo $p$ only asks for $S_0=0$; its remaining equations determine the first three unknowns in terms of $S_1,S_2,S_3$. For the actual two components
$$
 [Y^{p-1}]G_d=\sum_b\gamma_{d,b}u_{d,b}^p
           \equiv G_d(0)^p=0\pmod p .
$$
Integrality holds after a fixed finite extension adjoining the individual markings and then descends. The linear combination $G$ has the same vanishing. Thus a horizontal $p$-jet for the reduced system on the integral inert base jet exists regardless of (3). This chosen reduced solution need not lift to the degree-$p$ coefficient of the fixed characteristic-zero solution.

## Actual characteristic-$p$ curvature of the mixed layer

For a good inert $p$, $\delta^{[p]}=0$ because the invariant derivation has vanishing Hasse invariant on the supersingular curve. For good split $p$ it is a nonzero constant multiple of $\delta$. Equivalently the invariant differential is Cartier-killed exactly in the supersingular case. Since $\delta,\partial_u$ commute and $\partial_u^p=0$, the original leaf line generated by $\theta$ is $p$-closed at inert primes and fails to be $p$-closed at split primes. At inert primes $T^{[p]}=T$ on the chart's function field: the line is $p$-closed, and evaluation on $Y$, with $T(Y)=Y$, determines the scalar.

We first compute an auxiliary mixed system attached to the same integral expression. This change uses endpoint logarithms; its $I_2$ coordinate is not itself a coordinate $h_2$ of (1). The identity
$$
 \Phi_s(Y)=-\tfrac12\left(
    G(Y)B(Y)^s/s!+
    \frac{1}{Y(s-1)!}\int_0^Y G(t)(\log Y-\log Z(t))^{s-1}dt
                      \right),\qquad s\ge1,
$$
follows by summing the iterated integral kernels for $D^{j-s}$. Interpret the combined log as $\log(Y/t)+B(t)$, or expand it with the usual tangential constants; no analytic branch of a lone endpoint logarithm enters the formal series. Thus for $s=3$ the integrals of $g(\log u)^j/j!$, $0\le j\le2$, occur on the generic leaf, where $g=G(Y)\delta Y$. Adjoin an additive logarithm coordinate $l$ and integrals $I_j$. Their horizontal lift is
$$
 \widetilde\theta l=1/u,\qquad \widetilde\theta I_j=g l^j/j!.
$$
This is a finite triangular linear system on the basis $1,l,l^2/2,I_0,I_1,I_2$. The convention here is horizontal vector fields. Since $\theta^{[p]}=0$, the vertical coordinate of their $p$-curvature at the fiber section $l=0$ is
$$
 K_j=\left.\widetilde\theta^p I_j\right|_{l=0}
 =(p-1)!\sum_{t=j}^{p-1}
     [X^t]\frac{\log(1+X)^j}{j!}\,
     u^{-t}\frac{\delta^{p-1-t}g}{(p-1-t)!}.                    \tag{4}
$$
For the calculation take the Taylor series of $g$ along $\delta$ through degree $p-1$ and that of $\log(1+X/u)$ for $l$. All factorials used to extract the degree-$p-1$ term are units; differentiating $I_j$ once first accounts for the exponent $p-1$. In the $j=2,t=p-1$ term the coefficient of $\log(1+X)^2/2$ is $H_{p-2}/(p-1)=-1\bmod p$, since $H_{p-1}=0\bmod p$. Wilson's identity now gives
$$
 K_2=g\,u^{1-p}+\text{terms with lower pole order in }u.
$$
The actual joint $g$ is nonzero in the function field for every sufficiently large such prime, by the disjoint physical pole sets in R3. Thus this genuine mixed curvature entry is generically nonzero at every sufficiently large inert prime. The original system (1) also has a nonzero generic curvature entry. Divide its horizontal equations by $Ys$, and work where $Y,s,u$ are invertible. In the horizontal-field convention
$
 \widetilde\theta b=\frac{\delta Y}{Y}-\frac1u,\qquad
 \widetilde\theta h_2=\frac{h_1}{Ys}+g\,b^2/2 .
$
Evaluate $\widetilde\theta^p h_2$ at the fiber section $b=h_0=h_1=h_2=h_3=0$, $l_0=1$. In its last required Taylor coefficient, of degree $p-1$, the horizontal expansion of $b$ is the integral of $\delta Y/Y$ along $\delta$ minus $\log(1+t/u)$. The former has no $u$-pole. In $b^2/2$ the coefficient of $t^k$ has $u$-pole order at most $k$, and its term of that pole order equals the coefficient of $\log(1+t/u)^2/2$. This applies to $k\le p-1$ using only invertible factorials. The solution $h_1$ starts at zero and has coefficients in degree $k\le p-1$ of $u$-pole order at most $k-1$: each contribution from $\widetilde\theta h_1=h_0/(Ys)+gb$ requires at least one extra integration, while $\widetilde\theta h_0=g$ contains no $u$. Multiplying $h_1$ by $1/(Ys)$ does not increase that pole order. Consequently the only $u^{1-p}$ term of $\widetilde\theta^p h_2$ comes from the highest term of $g b^2/2$, with coefficient exactly $g$ by the same harmonic-number calculation as in (4). Since $\theta^{[p]}=0$ generically on the inert fiber, this proves actual generic nonvanishing for (1) itself.

For the lowest layer, $g_d=\tfrac12\delta\log R_d$ in R6 notation. Conjugating $\delta$ by $R_d$ and using $(\delta+h)^p=\delta^p+\delta^{p-1}h+h^p$ gives $\delta^{p-1}g_d=-\tfrac12(\delta\log R_d)^p$. This is generically nonzero but vanishes at $O$ by $G_d(0)=0$.

At the tangential point $x$ of (1), the coefficient vector field $T$ vanishes. The fiber horizontal matrix there has the single fixed nilpotent block $N_4$ on the $h_j$ and zero on the $l_j$, because $s/v=1$ and $YG=0$. For $p>4$ the vertical part of the $p$th power minus the horizontal lift of $T^{[p]}=T$ therefore restricts to $N_4^p-N_4=-N_4$ on this block (the dual connection convention changes the matrix sign/transposition). Evaluation here is valid since $T$ preserves the maximal ideal at $x$. It describes a logarithmic partial system at a zero of $T$, not a regular tangent subbundle at $x$. Both (4) and this fiber computation use the ordinary first characteristic-$p$ curvature. The fourth Smith obstruction (3) uses higher integral information.

## A later obstruction on the very same formal leaf

Already the first equation of (1) is $T h_0=YG$. For either complete original $G_d$, its obstruction to solving this equation modulo $p$ at degree $np$, for odd $n$, is
$$
 [Y^{np-1}]G_d=\sum_b\gamma_{d,b}u_{d,b}^{np}
      \equiv \bigl([Y^{n-1}]G_d\bigr)^p\pmod p .                 \tag{5}
$$
Even degrees $np$ have zero obstruction by the parity of $G_d$. The first resonance $p$ vanishes by $G_d(0)=0$. At $3p$ it is nonzero for every sufficiently large $p$: the original R3 identity and $W=1+O(Y^4)$ give
$$
 [Y^2]G_d=-2d^{3/2}c_3(d)\ne0.
$$
The nonzero complex value is in the domain of absolute Euler-product convergence. Thus the lowest equation's mod-$p$ solution extends through degree $3p-1$, and fails at $3p$. This is a statement about this lowest equation, not about the other $h_j$ equations up to that degree.

There is also an obstruction in the same fixed modulo-four degree class as $p$. At $5p$, (5) uses $[Y^4]G_d=-2d^{5/2}c_5(d)\ne0$: the only possible correction from $W^5$ multiplies $G_d(0)=0$. The two separate evaluations give a nonzero joint obstruction in $R_p/pR_p$ by the same quadratic character projection as in R4 (the two Frobenius-powered prefactors are nonzero units). A variable tame projection retaining only indices congruent to $p$ modulo $p^2-1$ is a different, $p$-dependent construction. Neither $3p$ nor $5p$ tests the original degree $p$ coefficient in (3).

## A normalized Frobenius lift on the entire original order-$p$ jet

In this section $p$ is sufficiently large and inert. Work in one unramified completion $\mathcal O$ of the coefficient field at $p$ (or use the componentwise product), with residue Frobenius lift $\sigma$. Use the original formal $Y$-disk along $u=Z(Y)$ restricted to
$
 \mathcal A_p=\mathcal O[Y]/(Y^{p+1}),\qquad
 \varphi:\sum c_nY^n\longmapsto\sum\sigma(c_n)Y^{pn}.
$
This lifts absolute Frobenius on this truncated disk. We do not extend $\varphi$ to an algebraic self-map of the surface or the whole leaf. The original $B$ is integral in this truncated ring. Writing $\mathbf l=(l_0,l_1,l_2,l_3)^{\mathsf t}$, the integral unipotent gauge $\mathbf l=\exp(BN_4)\mathbf c$ trivializes the quotient connection there, so $\mathbf c$ is a horizontal basis. The factorials involved are only $1,2,3!$. In the ordered blocks $(\mathbf h,\mathbf c)$, the full system is
$
 Y\partial_Y\mathbf h=N_4\mathbf h+F(Y)\mathbf c,\qquad
 Y\partial_Y\mathbf c=0,\qquad
 F(Y)=Y G(Y)\exp(B(Y)N_4).
$
The entries of $F$ are the fixed formal series of the actual leaf restricted to the jet, not global algebraic functions on the surface after this gauge.

Prescribe the map from Frobenius pullback to the module on the two graded blocks by
$
 A_0=\operatorname{diag}(p^3,p^2,p,1)
 \quad\text{on the $\mathbf h$ block},\qquad
 I_4\quad\text{on the horizontal $\mathbf c$ block}.
$
Here $N_4 A_0=p A_0N_4$. The first is an integral horizontal isogeny, invertible after inverting $p$; an integral isomorphism is not assumed. An extension of these maps with upper-right block $K(Y)$, $K(0)=0$, is horizontal exactly when
$
 (Y\partial_Y-N_4)K=F(Y)-p A_0\varphi(F(Y)).                   \tag{6}
$
This follows by differentiating the block matrix $\left(\begin{smallmatrix}A_0&K\\0&I_4\end{smallmatrix}\right)$, remembering the pullback $dY/Y\mapsto p\,dY/Y$. Since $G(0)=0$, $F$ has no degree zero or one, hence $\varphi(F)=0$ in $\mathcal A_p$. Lower positive degrees of (6) have unique integral solutions. At degree $p$, the Smith obstruction for column $k$, numbered from $0$ to $3$, is
$
 p^k\sum_{j=0}^{3-k}p^j S_j\pmod{p^4},\qquad S_j=[Y^{p-1}]GB^j/j!.
$
In particular the first column gives exactly (3). If it vanishes, all the truncated prefixes satisfy the indicated smaller divisibility by subtraction of the omitted terms, so every column vanishes. Conversely the first is necessary. Thus (3) is equivalent to the existence of this normalized integral horizontal Frobenius lift of the *full eight-dimensional restricted system* on its first resonant jet. Over the unramified completion its one obstruction takes values in $\mathcal O/p^4$, the length-four Witt ring of the residue field. The displayed $S_j$ are integral inputs to the sum; they are not asserted to be its Teichmüller coordinates. Integral changes of frames transport the prescribed graded maps, the source and the lifting problem together, so they preserve its solvability.

Extending this statement to the full formal group, to another Frobenius normalization, or to other degrees requires additional arguments. Already in the first row of (6) any Frobenius correction has factor $p^4$, while the prescribed first-row coefficient of $YG_d$ at $3p$ is a unit for all sufficiently large $p$. Thus permitting the same normalized block equation through $3p$ cannot restore integrality of that first row. This last assertion needs only its first-row input $YG_d$, not integrality of all higher entries of the formal gauge.

These explicit obstructions explain why the usual algebraicity theorems for vanishing $p$-curvatures cannot be applied merely from (3). For instance, Bost's formal Theorem 2.1 assumes $p$-power stability of the involutive subbundle on the special fiber for almost every prime in addition to an archimedean hypothesis, and the solvable flat-bundle application uses actual connection $p$-curvatures. Here the generic inert mixed entry is explicitly nonzero, the underlying leaf is not $p$-closed at split primes, and the tangential logarithmic point is a zero of $T$. The Smith class is instead a precise fixed-length integral jet obstruction. A theorem controlling that one primitive obstruction at infinitely many primes is still required. [Bost, Publ. Math. IHÉS 93 (2001), Theorem 2.1 and §2.4](https://www.numdam.org/item/PMIHES_2001__93__161_0.pdf).
