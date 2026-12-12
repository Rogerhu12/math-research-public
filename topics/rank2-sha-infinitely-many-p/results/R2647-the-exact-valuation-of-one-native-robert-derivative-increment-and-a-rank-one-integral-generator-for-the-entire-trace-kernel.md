# R2647 — The exact valuation of one native Robert derivative increment and a rank-one integral generator for the entire trace kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-valuation-of-one-native-robert-derivative-increment-and-a-rank-one-integral-generator-for-the-entire-trace-kernel.md)。以下保留全部证明正文。

# The exact valuation of one native Robert derivative increment and a rank-one integral generator for the entire trace kernel

Let $p=\pi\bar\pi$ be a sufficiently large ordinary study prime for $A:y^2=x^3+225$ and the rank-zero reference $A_0:y^2=x^3+5625$. Let $D_n/K$ be the anticyclotomic layer of degree $p^n$, $K=\mathbf Q(\sqrt{-3})$, and $L_n$ its completion at either study prime. Set $L_0=\mathbf Q_p$, take compatible generators $\sigma$ of the cyclic groups, and normalize $w_n$ by $w_n(\mathfrak P_{L_n})=1$. For $h=n+1$, let $a_{n,E}=J A_{h,0,E}$ be the identity-labeled [exterior-independent Robert logarithmic derivative](../notes/2026-12-12-an-exterior-independent-robert-derivative-and-a-polynomial-threshold-for-deciding-the-original-first-wild-orbit.md), including its fixed common denominator $J$. Choose the marks represented by $\Omega_E/(90p^h)$ and the label $0$ in additive wild notation. Write
$$
 e_n=p^{-1}\operatorname{Tr}_{L_n/L_{n-1}},\qquad
 M_n=\ker\big(\operatorname{Tr}_{L_n/L_{n-1}}:\mathcal O_{L_n}\to\mathcal O_{L_{n-1}}\big),
 \qquad y_{n,E}=(1-e_n)a_{n,E}.
$$
For $n\ge2$ one has $e_n a_{n,E}=a_{n-1,E}$, so $y_{n,E}$ is the difference of two single labeled algebraic numbers. Put $R_n=\mathbf Z_p[\zeta_{p^n}]$, acting on $M_n$ by $\zeta_{p^n}\mapsto\sigma$. The integral assertions are
$$
 M_n=R_n y_{n,A_0},\qquad
 R_n y_{n,A}=(\zeta_{p^n}-1)^{2\lambda_p}M_n,\qquad
 w_n(y_{n,A})=2\lambda_p+
                       \left\lceil\frac{2\lambda_p}{p-1}\right\rceil .\tag{1}
$$
The reference assertion holds at every $n\ge1$; the target assertions hold on every nonzero primitive layer, hence unconditionally at every $n\ge2$. Here $\lambda_p$ is the genuine ordinary residual Weierstrass degree. In particular at conductor $p^3$ one obtains
$$
        \lambda_p=1\quad\Longleftrightarrow\quad
                 w_2(a_{2,A}-a_{1,A})=3 .                           \tag{2}
$$
This suffices for the original ordinary first derivative to be a unit and the whole usual $p$-primary Tate–Shafarevich group to be finite. The first wild central orbit vanishes exactly when $w_2(a_{2,A}-a_{1,A})\ge2p+3$. In fact $w_2(a_{2,A})=w_2(a_{2,A}-a_{1,A})$, so the raw cubed-conductor derivative alone supplies both tests. These tests use one element of the native degree-$p^2$ field, without Fourier coefficients or an integer norm in their inputs.

## The trace lattice and its discriminant

These local extensions are totally ramified of degree $p^n$. A character of exact order $p^i$ has conductor exponent $i+1$, by the first wild anticyclotomic quotient of the two split unit groups; on local inertia at either prime it is the full corresponding character. Let $D(n)$ denote the exponent of the local discriminant. The conductor-discriminant formula gives
$$
 D(n)=\sum_{i=1}^n(i+1)\varphi(p^i),\qquad D(0)=0,\qquad
              D(n)-pD(n-1)=p^n+p-2.
$$
Total ramification identifies the last quantity with the exponent of the relative different in $L_n$. The inverse-different characterization of the trace dual yields, for every $i\ge0$,
$$
 \operatorname{Tr}_{L_n/L_{n-1}}(\mathfrak P_{L_n}^i)
       =\mathfrak P_{L_{n-1}}^{\lfloor(i+p^n+p-2)/p\rfloor}.       \tag{3}
$$
Indeed containment of this trace ideal in $\mathfrak P_{L_{n-1}}^k$ is equivalent to $\mathfrak P_{L_n}^{i-pk}$ lying in the relative inverse different. In particular the trace of integers is exactly $p\mathcal O_{L_{n-1}}$. The operator $e_n$ is an integral retraction and gives an orthogonal decomposition for the absolute trace pairing
$$
                  \mathcal O_{L_n}=\mathcal O_{L_{n-1}}\oplus M_n .
$$
For $d=\varphi(p^n)$, the discriminant exponent on $M_n$ is
$$
             D(n)-D(n-1)-p^{n-1}=(n+1)d-p^{n-1},                   \tag{4}
$$
since the old trace pairing is multiplied by $p$ in each of its $p^{n-1}$ dimensions. On $M_n$ the trace operator $\Phi_{p^n}(\sigma)$ vanishes, and the normal basis theorem identifies the rational primitive component with one copy of $\mathbf Q_p(\zeta_{p^n})$. Thus $M_n$ is a rank-one free module over its full discrete valuation ring $R_n$.

For the compatible marks in the statement, the finite Fourier coefficients of $\operatorname{Tr}_{n/n-1}a_{n,E}$ on the lower group are the same angular sums as the lower coefficients, with factor $p^{n+1}$ where the old one used $p^n$. Indeed the CRT Eisenstein formula on any lower character gives the same Hecke value in these two sums. For $n\ge2$ both moduli already contain the two study primes; the deleted factors at the trivial angular character therefore agree as well. The smoothing and differential are the same. Fourier inversion gives $\operatorname{Tr}_{n/n-1}a_{n,E}=p a_{n-1,E}$.

## A single reference generator

For $y=y_{n,E}$ every primitive resolvent $\sum_{j\bmod p^n}\eta(j)\sigma^j y$ equals the corresponding $Jc_{\eta,E}$, and every lower resolvent is zero. On a nonzero primitive layer the $d$ elements $y,\sigma y,\ldots,\sigma^{d-1}y$ form a basis of the sublattice $R_n y$. The trace Gram matrix has entries
$$
 p^{-n}\sum_{\eta\ {\rm primitive}}
       \eta(k-j)\,(Jc_{\eta,E})(Jc_{\eta^{-1},E}),\qquad 0\le j,k<d .
$$
Its determinant is, up to sign,
$$
        p^{-nd}\operatorname{disc}\Phi_{p^n}
                \prod_{\eta\ {\rm primitive}}(Jc_{\eta,E})^2.
$$
This follows by taking the two Vandermonde determinants at the primitive roots and their inverses; inversion permutes the roots. The cyclotomic discriminant exponent is $nd-p^{n-1}$. The [exact primitive study valuations](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md) give $(n+1)/2$ for each reference resolvent and $(n+1)/2+2\lambda_p/d$ for each target resolvent. The determinant exponent for the reference is precisely (4); that for the target exceeds (4) by $4\lambda_p$. Since the index is squared in the discriminant, the reference generates $M_n$ and the target has index $p^{2\lambda_p}$. The residue degree of $R_n$ is one, so these are precisely the two module statements of (1).

## From the orbit index to the valuation of its generator

Let $M_{n,i}=M_n\cap\mathfrak P_{L_n}^i$. This is an $R_n$-submodule. Its colength is computed by projecting $\mathcal O_{L_n}/\mathfrak P_{L_n}^i$ under $e_n$: the cokernel of $M_n\to\mathcal O_{L_n}/\mathfrak P_{L_n}^i$ is $\mathcal O_{L_{n-1}}/e_n(\mathfrak P_{L_n}^i)$. By (3) and $w_{n-1}(p)=p^{n-1}$ the latter has length $\lfloor(i+p-2)/p\rfloor$. Hence
$$
 M_{n,i}=(\zeta_{p^n}-1)^{s_i}M_n,\qquad
                    s_i=i-\left\lfloor\frac{i+p-2}{p}\right\rfloor .
$$
A generator of $(\zeta_{p^n}-1)^sM_n$ has $w_n$ equal to the largest $i$ for which $s_i\le s$. Writing $s=q(p-1)+r$, $0\le r<p-1$, this largest $i$ is $qp$ for $r=0$, and $qp+r+1$ otherwise. This is $s+\lceil s/(p-1)\rceil$. The formula with $s=2\lambda_p$ proves the last equality of (1). The reference generator itself is a local unit.

At $n=2$ the primitive layer is always nonzero at sufficiently large $p$. The [first-layer gap](../notes/2026-12-12-a-nonzero-conductor-p-cubed-central-norm-with-exact-study-valuation-four-times-the-original-ordinary-weierstrass-degree.md) gives $\lambda_p\ge p$ when the first layer vanishes and $\lambda_p\le(5/8+o(1))(p-1)$ otherwise. The strictly increasing formula for $w_2$ proves the stated alternatives. Finally $e_1a_{1,A}=0$ by the original rank-two central zero with its study Euler factors omitted. If the first wild layer vanishes then $a_{1,A}=0$ by Fourier inversion; otherwise $w_1(a_{1,A})$ is the same positive number in (1). The tower identity $a_{n,A}=a_{n-1,A}+y_{n,A}$ and $w_n|_{L_{n-1}}=p w_{n-1}$ consequently show inductively that $w_n(a_{n,A})=w_n(y_{n,A})$ at every $n\ge2$. Here positivity follows from the original mass zero, which gives $\lambda_p\ge1$. The unit-derivative criterion (2) uses $\lambda_p=1$ and the exact mass zero of the original unary measure. Proving survival of the third uniformizer digit at infinitely many different study primes remains open.
