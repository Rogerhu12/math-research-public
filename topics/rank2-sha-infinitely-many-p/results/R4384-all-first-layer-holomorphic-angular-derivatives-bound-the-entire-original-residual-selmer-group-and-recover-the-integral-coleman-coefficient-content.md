# R4384 — Simultaneous upper bounds for the entire original residual Selmer group from all of the first $p$ holomorphic angular derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-all-first-layer-holomorphic-angular-derivatives-bound-the-entire-original-residual-selmer-group-and-recover-the-integral-coleman-coefficient-content.md)。以下保留全部证明正文。

# Simultaneous upper bounds for the entire original residual Selmer group from all of the first $p$ holomorphic angular derivatives

Fix $E=F_q:x^3+y^3=q$ with $q=19$ or $37$, $K=\mathbf Q(\sqrt{-3})$, and the Hecke character $\psi$ and period $\Omega$ of its fixed invariant differential. Write $\mathfrak f=(f)$ for its conductor. For every sufficiently large inert $p$, put
$$
e=p^2-1,\quad \mathcal O=\mathcal O_{K_p},\quad
s_E=2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p].
$$
For $a$ prime to $p$, use a hat for its residue Teichmüller lift. Mark the full first division layer, including its scalar subgroup. Define the finite ideal character $\xi_n(\mathfrak a)=\widehat{\psi(\mathfrak a)}^{\,n-p}$ on ideals prime to $p\mathfrak f$. For every $3\le n\le p$ one has
$$
s_E\ \le\
v_p\left(\left(\frac{pf}{\Omega}\right)^n
              L_{p\mathfrak f}(\bar\psi^n\xi_n,n)\right)
                  -\frac{p-n}{p^2-1}.                                    \tag{1}
$$
The right side is an integer. Each value is nonzero by absolute convergence of its Euler product. The omitted Euler factor matters even for $n=p$: its product with $p^p$ is a unit there. At $n=p$ this recovers [the crossed Coates–Wiles bound](../notes/2026-12-14-a-crossed-coates-wiles-derivative-bounds-the-entire-original-residual-selmer-group-by-the-pure-weight-p-value-at-every-large-inert-prime.md). The other exponents use different full tame twists. The two further integral functionals at $n=1,2$ below require no convergence assertion.

There is a single geometric coefficient bound for this whole system. Take the actual smoothed logarithmic derivative $g(T)$ of the old elliptic unit in the marked Lubin–Tate coordinate specified below. Write
$$
h_j=[T^{p-1+j e}]g(T)\qquad(j\ge0).
$$
Then
$$
 \min(p,s_E)\ \le\ \min\left(p,\min_{0\le j<p}\big(j+v_p(h_j)\big)\right).
                                                                          \tag{2}
$$
In particular, for these curves a coefficient with $v_p(h_j)<4-j$ for some $0\le j\le3$ implies $\Sha(E/\mathbf Q)[p^\infty]=0$. This tests the whole group, including the possible divisible part. No positive frequency of such coefficients is assumed.

## An integral quotient before tame descent

Use the marked Lubin–Tate group with $[-p](T)=-pT+T^{p^2}$, $[\delta](T)=\delta T$ for $\delta\in\Delta=\mu_e$, and let $\tau$ be the parameter of a chosen primitive point $P_1$, so $\tau^e=p$. This coordinate is available by the strict Lubin–Tate isomorphism: the square of residue Frobenius is $[-p]$ on the original special fiber. A unit scaling of the invariant differential is harmless. The logarithm $\lambda(T)$ has linear term $T$ and no terms in degrees $2,\ldots,p^2-1$, by its $\Delta$-equivariance. The normalized invariant derivative is
$$
D=u(T^e)\frac{d}{dT},\qquad u(T^e)=1/\lambda'(T)\in 1+T^e\mathcal O[[T^e]].
$$
For each norm-compatible local unit $v$ with Coleman series $f_v(T)$, set $g_v=D\log f_v\in\mathcal O[[T]]$. For $1\le n\le p$ use
$$
 A_n(v)=\frac{1}{e\tau^{p-n}}\sum_{\delta\in\Delta}\delta^{\,n-p}
                    \frac{(D^{n-1}g_v)(\delta\tau)}{(n-1)!}.             \tag{3}
$$
For an integral series $B(T)$ the same projection and division gives exactly $\sum_{j\ge0}p^j[T^{p-n+je}]B(T)$. Thus (3) lies in $\mathcal O$ even though $\tau$ itself is ramified. Every factorial used here is a unit. To obtain its constant residue only degrees through $p-1$ of $g_v$ can contribute. The low-degree expansion of $D$ therefore gives on **the entire local module**
$$
 A_n(v)\equiv {p-1\choose n-1}[T^{p-1}]g_v
       \equiv {p-1\choose n-1}\overline{g_v(0)}\pmod p.                  \tag{4}
$$
The last equality follows from Cartier on the logarithmic differential $df_v/f_v$ over $\mathbf F_{p^2}$. The binomial coefficient is a unit for every $n$ in the range.

For a Galois element corresponding to the local unit $s$, the Coleman transform is $f_{\sigma v}=f_v\circ[s]$. Differentiate in the invariant coordinate and use $[s](\delta P_1)=\widehat{s}\delta P_1$. In the tensor with the inverse Tate generator $w^{-1}$ put $v\otimes b w^{-1}\mapsto\bar b A_n(v)$. The resulting character is
$$
       s^n\widehat{s}^{\,p-n}/\bar s=\langle s\rangle^n/\langle\bar s\rangle .
                                                                          \tag{5}
$$
In particular the full tame norm multiplies the reading by $e$. After the conjugate-linear integral local Iwasawa identification with this tensor module, (3) becomes an $\mathcal O$-linear functional. By (4) its mod-$p$ specialization is a unit multiple of the actual original finite Kummer quotient; this uses precisely the crossed coefficient and local augmentation comparison in [the crossed derivative construction](../notes/2026-12-14-a-crossed-coates-wiles-derivative-bounds-the-entire-original-residual-selmer-group-by-the-pure-weight-p-value-at-every-large-inert-prime.md). The character (5) factors through the global two-variable principal-unit quotient and has trivial residual specialization.

Here are the integral determinant details. At precision $p^b$ take the finite wild quotient cut out by (5) and its group ring over $\mathcal O/p^b$. Lift the two values of (3) on a local Iwasawa basis to a row over this group ring, using constant coefficients; its character specialization has the required two entries. The local complex is free of rank two in degree one. Append this row composed with localization to the original global $d$-by-$(d+1)$ matrix. The elliptic-unit basic-element theorem on this actual quotient, with the old finite conditions as in the cited proof, makes the evaluation on the smoothed global class an integral multiple of the square determinant. At the residue point its nullity is $\dim_{\mathbf F_{p^2}}\operatorname{Sel}_p(E/K)=s_E$: the $-3$ twist is rationally $3$-isogenous to $E$ and both rational eigenspaces have the same finite Selmer dimension. The usual old local conditions agree since the old ramified CM inertia images have prime-to-$p$ order and no invariants. Elementary divisors force divisibility by $p^{\min(b,s_E)}$. Taking all $b$ gives $v_p A_n(v_{\rm ell})\ge s_E$ on the actual old norm of the smoothed elliptic unit, after the unit tensor marking. The Tate pairing and parity assertion used for the consequence of (2) are the ones in the crossed derivative bound.

## The actual holomorphic value

Write $\psi((a))=\psi^\circ(a)a$ and $H=\ker(\psi^\circ)$ modulo $\mathfrak f$. The logarithmic derivative of the class before taking the tame norm is the locally holomorphic
$$
 g=(\beta^2+\beta[-\beta]^*)G,\qquad
 G(z)=\sum_{h\in H}E_1^*(Q_h-z),\qquad Q_h=\Omega h/f ,
$$
with the fixed positive old smoothing integer $\beta\equiv-1\bmod\mathfrak f$. It is the Coleman logarithmic derivative of the actual product of theta units, as in the cited construction. In (3) its smoothing multiplier on the unsmoothed derivative is
$$
    \beta^2+\beta(-\beta)^{n-1}\widehat{-\beta}^{\,p-n}
             \equiv\beta^2+\beta\pmod p .
$$
For $n\ge3$ the unsmoothed derivative at each marked point is an absolutely convergent sum of inverse $n$th powers. Write $P_1=\Omega d_0/p$ in the complex marking, $d_0\in(\mathcal O_K/p)^\times$, where the lift is arbitrary. The point $[\delta]P_1$ uses the residue $d_0\delta$. After multiplying the lattice variable by $-pf/\Omega$, its congruences are $a\equiv-ph\bmod f$, $a\equiv f d_0\delta\bmod p$. Since $\psi^\circ(-p)=1$, its old residue ranges through precisely $H$. Each ideal prime to $p\mathfrak f$ occurs with its unique generator in $H$, namely its $\psi$-value. Its weight in (3) is $\widehat{f d_0}^{\,p-n}\widehat a^{\,n-p}$. The resulting sum is exactly $(-pf/\Omega)^n L_{p\mathfrak f}(\bar\psi^n\xi_n,n)$ times the displayed Teichmüller factor, the smoothing multiplier and $(e\tau^{p-n})^{-1}$. Any unit factor from the invariant differential has valuation zero. This proves (1), including the ramified normalization at the specified embedding.

## Recovering the coefficients at the origin

Put $Z=T^e$ and $H_*(Z)=\sum_{j\ge0}h_j Z^j$. Only the component $T^{p-1}H_*(Z)$ of $g$ contributes to any of the rows (3): applying $D$ decreases the exponent label by one. On its $i$th derivative the operator on the coefficient series is
$$
  L_i=u(Z)(p-1-i+eZ\partial_Z).
$$
Consequently $A_{j+1}(v_{\rm ell})=(L_{j-1}\cdots L_0H_*)(p)/j!$ for $0\le j<p$, including the empty product. Relative to the columns $Z^iH_*^{(i)}(Z)/i!$, these $p$ operators form a lower triangular matrix over $\mathcal O[[Z]]$ with diagonal $e^j u(Z)^j$. Indeed the derivative of such a column under $Z\partial_Z$ is $i$ times that column plus $(i+1)$ times the next, and differentiating an integral coefficient by $Z\partial_Z$ preserves integrality. Up to $j=p-1$ division by $j!$ costs nothing. Evaluating the matrix at $Z=p$ is an integral invertible change of rows. Thus the ideal generated by the $p$ readings equals that generated by the first $p$ Taylor coefficients at $W=1$ of $H_*(pW)$. The remaining Taylor coefficients are divisible by $p^p$ because the coefficient of $(W-1)^i$ is $\sum_{j\ge i}\binom ji p^j h_j$. Modulo $p^p$, translation between $W$ and $W-1$ is an integral invertible transformation of the polynomials of degree $<p$. Therefore
$$
 \min\big(p,\min_{1\le n\le p}v_p A_n(v_{\rm ell})\big)
    =\min\big(p,\min_{0\le j<p}(j+v_p(h_j))\big).
$$
Together with the determinant this proves (2). Absolute convergence establishes nonvanishing of each value in (1); it supplies no valuation bound below four on an infinite set of marked primes.
