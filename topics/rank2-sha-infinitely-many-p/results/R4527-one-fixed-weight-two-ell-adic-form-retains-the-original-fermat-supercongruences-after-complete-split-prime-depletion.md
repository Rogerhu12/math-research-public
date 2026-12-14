# R4527 — One fixed weight-two ell-adic form retains the original Fermat supercongruences after complete split-prime depletion

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-weight-two-ell-adic-form-retains-the-original-fermat-supercongruences-after-complete-split-prime-depletion.md)。以下保留全部证明正文。

# One fixed weight-two ell-adic form retains the original Fermat supercongruences after complete split-prime depletion

For $q=19,37$ let $W_q(m)\in K^1$ be the [fixed norm-one product for the original Fermat cubic](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md), where $K=\mathbf Q(\sqrt{-3})$ and $K^1$ denotes the elements of absolute norm one. Fix a split auxiliary prime $\ell=\lambda\bar\lambda$ with $\lambda\equiv1\bmod 3\cdot19\cdot37$. Write $E_q(m)$ for the same product with *both* norm coordinates restricted to $\ell$-units. For $n$ prime to $\ell$, put $M_j=W_q(\ell^j n)$ and $E_j=E_q(\ell^j n)$. For every $j\ge3$ there is an identity in $K^\times$:
$$
                E_jE_{j-1}=M_jM_{j-1}^{-3}M_{j-2}^3/M_{j-3}.           \tag{1}
$$
The fixed pair $j=3,2$ preserves the original all-depth inert criterion for both curves simultaneously on choosing $\ell$ as below. Moreover, for each curve and a chosen embedding at $\ell$, the logarithms of this *completely depleted* pair are the Fourier coefficients of a single $\ell$-adic cusp form of weight two, independent of the inert study prime. The arithmetic coefficients whose logarithms it gives are global elements of $K^1$.

## Removal of both split ideal directions

Recall that $W_q(m)$ is the raw product over $a,b\in\mathcal O_K$ with $Na+Nb=qm$, weighted by $2\phi e_q$. Here $\phi$ is the fixed old matrix coefficient at $3$ and $e_q=(\nu_q-\bar\nu_q)/\delta$, $\delta=\sqrt{-3}$ in the marking of the norm-one product. Its multiplicative argument is $v=b\bar a/(\bar b a)$. Zero and axis kernels at $q$ are omitted, so entries with nonzero weight have $a,b\ne0$. For $m\not\equiv1\bmod3$ the products are defined to be one, and (1) holds in that case since $\ell\equiv1\bmod3$.

Use additive notation for the abelian group $K^\times$ just in this counting argument. Strip the two distinguished prime elements $\lambda,\bar\lambda$ uniquely from each coordinate, retaining the actual unit in the remainder. Write $a=\lambda^r\bar\lambda^{x-r}a_0$ and $b=\lambda^s\bar\lambda^{y-s}b_0$ with $\ell\nmid Na_0Nb_0$. All lifts retain exactly the same finite weights, including zero weights, by the ray condition. Their arguments differ from $v_0=v(a_0,b_0)$ by the factor $(\lambda/\bar\lambda)^{2s-y-2r+x}$. Summing for $0\le r\le x$, $0\le s\le y$ makes this exponent precisely zero. Thus each such group of lifts contributes $(x+1)(y+1)$ times the original weighted bracket of $v_0$, with no residual root of unity.

If $\min(x,y)=t<j$, the valuation of $\ell^x Na_0+\ell^y Nb_0=q\ell^j n$ forces $x=y=t$. The total of these groups for a given $t$ is $(t+1)^2 E_{j-t}$. In the remainder write $x=X+j$, $y=Y+j$. Now $\ell^X Na_0+\ell^Y Nb_0=qn$ is independent of $j$. Summing the brackets with multiplicity $(X+j+1)(Y+j+1)$ gives a polynomial $P_n(j)$ of degree at most two in $j$, with coefficients in the abelian group. This also works at $j=0$, where there is no first sum. Hence for $j\ge0$
$$
 M_j=\sum_{t=0}^{j-1}(t+1)^2 E_{j-t}+P_n(j)
$$
in additive notation. The series for $(t+1)^2$ is $(1+Z)/(1-Z)^3$, while multiplication by $(1-Z)^3$ kills the tail in degrees at least three. Comparing coefficients and restoring products proves (1) over $K$.

## The same native derivative after depletion

Take $\ell$ subject also to $\lambda\equiv-1\bmod7$. Such degree-one prime generators exist by the ray class prime ideal theorem and the Chinese remainder theorem; prime ideals of degree two have density zero. The first congruence fixes the primary generator convention of $f_0=\theta(D)$ at three. Thus $a_\ell(f_0)\equiv-2\bmod7$ and $\ell\equiv1\bmod7$. In particular
$$
 K_\ell=a_{\ell^3}(f_0)-3a_{\ell^2}(f_0)+3a_\ell(f_0)-1
                         \equiv-20\bmod7
$$
is a fixed nonzero integer, using the weight-two good Hecke recurrence. Fix one such $\ell$ for both curves. Write $A_q(n)=E_q(\ell^3 n)E_q(\ell^2 n)$. At every sufficiently large inert study prime $p$, and for each $t\ge1$, the logarithmic comparison (5) of the norm-one product gives
$$
 \log_p\frac{A_q(p^{2t})}{A_q(p^{2t-2})}\equiv
  \frac{288}{\delta}\,K_\ell\,\log_p\gamma\,(-p)^{t-1}B'_q(0)
                                      \pmod{p^{2t}\mathcal O_{K,p}}.    \tag{2}
$$
Apply it with the four multipliers $\ell^j$, $0\le j\le3$, in (1). Each original quotient has residue one, hence so does the quotient on the left of (2). The same signed generator $\gamma$ and the original bounded half-slope derivative $B'_q(0)$ occur throughout. Thus its vanishing is equivalent to $A_q(p^{2t})\equiv A_q(p^{2t-2})\bmod p^{2t}$ for all $t$; if nonzero, the valuation of the difference from one is $t+v_p(B'_q(0))$ for $t>v_p(B'_q(0))$, outside the fixed primes dividing the displayed constants. This is the original derivative with both ideals over a fixed split prime omitted.

## A fixed weight-two modular realization at the auxiliary prime

Fix $K\hookrightarrow\mathbf Q_\ell$ and let $\langle x\rangle=x/\operatorname{Teich}(x\bmod\ell)$ for local units. Write $\chi$ for the old cubic character of the specified factor at $q$ and $a_+$ for reduction there. For $C=\chi,\bar\chi$ define
$$
  F_{C,+}(s)=\tfrac16\sum_{\ell\nmid Na} C(a_+)\langle a\rangle^s Q^{Na},
 \qquad
  F_{C,-}(s)=\tfrac16\sum_{\ell\nmid Na} C(a_+)\langle\bar a\rangle^s Q^{Na},
 \quad Q=e^{2\pi iz}.
$$
Take $s$ in $\mathbf Z_\ell$. At nonnegative integers $s$ divisible by $\ell-1$ these are the completely $\ell$-depleted weight-$1+s$ Hecke theta series of the two CM types. The six units drop out, and ideal conjugation can interchange the two infinity types in the holomorphic theta construction. Equivalently these are the two explicit split CM ordinary families with the other Euler direction also deleted, as in the split-prime construction of [Darmon, Lauder and Rotger, *First order p-adic deformations of weight one newforms*](https://web.mat.upc.edu/victor.rotger/docs/DLR4.pdf). The explicit series do not require distinct roots at weight one.

Use $B(F,H)=-FH/2+3(F^{9\mid}H+FH^{9\mid})/2$, where $9\mid$ retains the terms of index divisible by nine. Let $\Pi_1$ retain indices congruent to one modulo three, and set
$$
 \begin{split}
  J_C(s)&=B(F_{\bar C,-}(s),F_{C,+}(s))-
          B(F_{\bar C,+}(s),F_{C,-}(s)),\\
  \mathcal D_q(s)&=\frac{72}{\delta}\,\Pi_1(U_q+\langle q\rangle^s)
                  (J_\chi(s)-J_{\bar\chi}(s)).
 \end{split}
$$
All four products have weight $2+2s$ on the classical progression. The $9\mid$ operation amounts to a scalar times $Q\mapsto Q^9$ on each theta series. Depletion of a good-prime classical theta series raises its $\ell$-level by at most $\ell^2$. Hence the levels of the progression divide one fixed $3^5q\ell^2$. On this progression the product nebentype is trivial: each theta series contributes $\epsilon_K$ times its fixed cubic character, since the common positive norm power on rational ideals supplies the weight. The forms are cuspidal. The combination vanishes identically at $s=0$.

On the upper-unit patch $a_+,b_+\ne0$ of the norm-$qm$ shell, the signed old cubic weight is $(\chi(b_+/a_+)-\bar\chi(b_+/a_+))/\delta$ since the minus sign in the kernel slope is a cube. The derivative of the two CM-type products supplies exactly $\log_\ell(b\bar a/(\bar b a))$. The factor $72$ accounts for the two factors $1/6$ in normalized theta series and the factor two of $2\phi$. The missing rank-one patch with zero upper row and unit lower entries is carried by left $J$ to the upper-unit subset with lower row zero. The kernel stays fixed, as do each of the two products $\langle\bar a b\rangle^s$ and $\langle a\bar b\rangle^s$. On that subset stripping the common generator of $\bar{\mathfrak q}$ divides the total norm by $q$ and contributes $\langle q\rangle^s$ to either product. The upper character and the $\ell$-depletion are preserved. Axis kernels and zero matrices contribute zero. This accounts for $U_q+\langle q\rangle^s$, including at multiples of $q$, as in the [two-patch Artin product](../notes/2026-12-14-a-product-of-two-fixed-artin-theta-series-at-one-wild-dirichlet-character-recovers-the-entire-fermat-digit-in-weight-two.md). Therefore $a_m(\mathcal D'_q(0))=\log_\ell E_q(m)$.

For an elementary modularity check take $s_b=(\ell-1)\ell^b$. The classical cusp forms $\mathcal D_q(s_b)/s_b$ converge in the uniform $\ell$-adic Fourier-coefficient norm to the indicated derivative. Indeed the first-order exponential remainder divided by $s_b$ tends to zero uniformly on $1+\ell\mathbf Z_\ell$, and the nonarchimedean norm bounds every finite sum of coefficient errors by the same bound. The weights tend to two in weight space. This constructs a weight-two $\ell$-adic cusp form in the sense of Serre at a fixed auxiliary level. The single form is
$$
                 \mathcal A_q=(U_\ell^3+U_\ell^2)\,\mathcal D'_q(0),
             \qquad a_n(\mathcal A_q)=\log_\ell A_q(n)
                                  \quad ((n,\ell)=1).                    \tag{3}
$$
The local logarithm on $K^1$ determines its argument up to $\mu_6$: if it vanishes, the image in $\mathbf Q_\ell^\times$ is $\ell^d$ times a root of unity, hence the same holds algebraically, and the norm-one condition forces $d=0$. Thus the sixth powers of the global multiplicative arguments are determined uniquely by (3). Raising to the sixth power preserves every test in (2) at inert study primes. The argument uses finite depletion at both primes and no infinite ordinary projector. To reduce (2) to finitely many classical modular periods would require further control of the nonclassical part and its denominators at the study primes.
