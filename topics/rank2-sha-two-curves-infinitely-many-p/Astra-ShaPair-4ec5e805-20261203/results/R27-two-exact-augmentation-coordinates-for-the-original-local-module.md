# R27: Two exact augmentation coordinates from three original Taylor coefficients

**Proved intermediate result.** 2026-12-03. This gives a uniform explicit basis of the original residual local module and an identity for each of the two marked sources. It supplies no infinite-prime nonvanishing theorem.

## The actual local module

Let $p\ge11$ be a sufficiently large inert good prime, $k=\mathbf F_{p^2}$, $q=p^2$, $N=q-1$. Use the same strict Lubin–Tate parameter $w$, with $[-p]w=-pw+w^q$, as [R21](R21-fixed-rational-template-for-the-original-normal-coefficients.md). Its reduced invariant differential is $dw$. Let $\Delta=\mu_N$ and $\Gamma=1+p\mathcal O_\Phi$.

The original norm-compatible local unit module and its Coleman realization are those of [#16 R27](../../Astra-2Sha-a091f83b-20261203/results/R27-exact-finite-local-quotient-and-the-original-pairing-at-seven-and-eleven.md), blob d13ebd13f9478dde84324ae66e1d87453c56cec1. In particular, with constants omitted,
$$
 U=(1+w k[[w]])/(1+w k[[w]])^p,\qquad
 M=e_\omega(U\otimes_{\mathbf F_p}k),\qquad
 S=k[[\Gamma]]=k[[C,Z]],
$$
and $M$ is free of rank two over $S$. The actual inverse-CM twist has trivial principal part modulo $p$; its tame part is the stated projection. The coefficient-conjugate branch is kept by the two embeddings in the scalar extension. Put $\mathfrak m=(C,Z)$.

Recall why arbitrary residue units here are legitimate local units. The isogeny norm $\mathcal N$ is the identity modulo $p$, because its pullback has $w\mapsto w^q$ and the product over the kernel reduces to the $q$th power. Also
$\mathcal N(1+p^n b)\in1+p^{n+1}\mathcal O_\Phi[[w]]$ for $n\ge1$: the linear trace is zero modulo $p$, and every nonlinear term has valuation at least $2n\ge n+1$. Iterating $\mathcal N$ on a lift therefore gives its unique norm-fixed lift, compatible with Coleman's evaluation map. This is the integral identification proved in the cited result, not a replacement of the original module by an arbitrary formal truncation.

## The two rows

For a residue unit $R$ write
$$
 f_R=\frac{R'}R=\sum_{n\ge0}f_n(R)w^n.
$$
These are $\mathbf F_p$-additive functions of the multiplicative class of $R$, and vanish on $p$th powers. The logarithmic Cartier identity is
$$ f_{pm-1}(R)=f_{m-1}(R)^p.                              \tag{1}$$
It follows directly by multiplying the elementary factors $1-bw^j$, or by applying Cartier to $d\log R$.

Define
$$
 n_1=q+p-2,\quad n_2=2q-2,\quad n_3=(p+1)q-2,
 \qquad
 \Lambda(R)=-f_{n_3}(R)+f_{n_1}(R)+f_{n_2}(R)^p.          \tag{2}
$$
For $\delta\in\Delta$ acting by $R(w)\mapsto R(\delta w)$, $f_n$ has weight $\delta^{n+1}$. Thus $f_0$ has character $\omega$, while $\Lambda$ has character $\omega^p$: both $n_1+1,n_3+1$ equal $p$ modulo $N$, and $n_2+1$ equals one modulo $N$.

The two $k$-linear rows on the tensor product, restricted to $M$, are
$$
 \rho_0(R\otimes b)=b f_0(R),\qquad
 \rho_1(R\otimes b)=b\Lambda(R)^p.                        \tag{3}
$$
They factor through $e_\omega$. In the second row the $p$th power is taken on the raw $\mathbf F_p$-linear value before scalar extension; it is not taken on the external scalar $b$.

We prove that both rows annihilate $\mathfrak mM$ and induce an isomorphism
$$ M/\mathfrak mM \ \xrightarrow[\ (\rho_0,\rho_1)\ ]{\ \sim\ }\ k^2.          \tag{4}$$

## Complete calculation of the principal action

Let $\gamma=1+p\alpha\in\Gamma$. Modulo $p$ its actual formal action is
$$
 h(w)=[\gamma]w
 =\overline F(w,[-\alpha](w^q))
 =\overline F(w,cw^q+O(w^{q^2})),\qquad c=-\bar\alpha\in k.                \tag{5}
$$
Indeed every endomorphism commutes with $[\delta]w=\delta w$, so its powers are $1+jN$ and $[-\alpha](w)=cw+O(w^q)$. Pullback of the invariant differential is $\gamma\,dw\equiv dw$, whence $h'(w)=1$ identically in $k[[w]]$.

The logarithmic derivative of $R(h(w))/R(w)$ is therefore $f(h(w))-f(w)$. Since $n_3<q^2$, the error in (5) cannot affect any of the three coefficients in (2). Set $H_jf=[y^j]f(\overline F(w,y))$. Up to degree $n_3$ the difference is
$$ \sum_{j=1}^{p}c^jw^{jq}H_jf.                          \tag{6}$$
For $j<p$, $H_jf=D^jf/j!$, with $D=d/dw$, since $\overline F-w-y$ is a $p$th power. At $j=p$, the exact original coefficient $[y^p]\overline F=w^{q-p}$ from R21 gives
$$ H_pf=H_p^{\rm add}f+w^{q-p}Df.                        \tag{7}$$

For $n_1$ only $j=1$ contributes; its value is $-c f_{p-1}=-c f_0^p$. For $n_2$ the value is $-c f_{q-1}=-c f_0$. At $n_3$ the $j=1$ term is $-c f_{pq-1}=-c f_0^p$, by (1). For $2\le j<p$ the coefficient is
$$
 \binom{(p+1-j)q-2+j}{j}f_{(p+1-j)q-2+j}=0,
$$
because its lowest base-$p$ digit in the binomial numerator is $j-2<j$. For $j=p$, the additive part in (7) is zero: $\binom{q+p-2}{p}=0$ in $k$. The other part gives $-f_{p-1}=-f_0^p$. Altogether
$$
 \begin{array}{c|c}
 \text{coefficient of }f_{R(h)/R}&\text{value}\\\hline
 n_1&-c f_0^p\\
 n_2&-c f_0\\
 n_3&-(c+c^p)f_0^p .
 \end{array}                                                       \tag{8}
$$
Substitution in (2) gives zero, and the constant coefficient of (6) is zero as well. Thus (3) annihilates every principal difference. Continuity gives its vanishing on $\mathfrak mM$; alternatively, this ideal is generated by the two chosen principal generators. This proves the required factorization in (4) for the actual group action, including $c=0$.

## Independence, basis and application to each curve

Take the actual norm-fixed Coleman lifts of
$$ R_1(w)=1-w,\qquad R_2(w)=1-w^{n_3+1},$$
then extend scalars and apply $e_\omega$. On $R_1$, $\rho_0=-1$. On $R_2$, the three smaller coefficients $f_0,f_{n_1},f_{n_2}$ vanish and $f_{n_3}=-(n_3+1)$, so
$$\rho_0(R_2)=0,\qquad \rho_1(R_2)=(n_3+1)^p=-1\ne0.$$
Projection does not change these values because the rows already have the required character. The two columns are independent. Rank-two freeness proves (4), and Nakayama, or the unit determinant in a free basis, proves that these two projected local units form an $S$-basis of $M$. These auxiliary units furnish coordinates only; they are not asserted to be the two original global Robert classes.

For either actual marked source $d=137,219$, [#16 R23](../../Astra-2Sha-a091f83b-20261203/results/R23-the-actual-cyclotomic-normal-derivative-of-the-mixed-tate-pairing.md), blob f92edfa44b43991a74bcd294398a13cfc56439d6, gives on $C=0$ the coordinates $(A_d(Z),0)$ and $\operatorname{ord}_ZA_d\ge s_d\ge2$. Therefore its augmentation in $M$ is zero. The same conclusion holds on the coefficient-conjugate branch. All original complete markings and smoothing factors are retained; multiplying by their comparison units does not change membership in $\mathfrak mM$.

Applying (3) separately to these actual classes yields
$$
 \boxed{\quad f_{d,(p+1)q-2}
       =f_{d,q+p-2}+f_{d,2q-2}^{\,p},
       \qquad d=137,219.\quad}                          \tag{9}
$$
This holds for every sufficiently large inert good $p$. In the raw Taylor-column notation of R21 it is the relation $A_{1,1}^{(d)}=A_{0,1}^{(d)}+(B_{0,2}^{(d)})^p$, not a relation obtained only after pairing the two sources. Equation (9) can be inserted in the original reader without changing its tame projection or its Frobenius.

Neither (4) nor (9) gives the required nonzero higher coordinates for infinitely many primes. Their role is to identify the precise local coordinates and remove a genuine original dependency before studying that remaining nonvanishing.
