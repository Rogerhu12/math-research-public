# R4388 — A fixed-old-field sequence of pure Hurwitz values bounds the full original Selmer group and has an explicit simultaneous congruence at all weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-fixed-old-field-sequence-of-pure-hurwitz-values-bounds-the-full-original-selmer-group-and-has-an-explicit-simultaneous-congruence-at-all-weights.md)。以下保留全部证明正文。

# A fixed-old-field sequence of pure Hurwitz values bounds the full original Selmer group and has an explicit simultaneous congruence at all weights

Let $E=F_{19}$ or $F_{37}$, and use the conductor generator $f$, period $\Omega$, Hecke character $\psi$ and inert prime $p$ of [the first-layer angular bound](../notes/2026-12-14-all-first-layer-holomorphic-angular-derivatives-bound-the-entire-original-residual-selmer-group-and-recover-the-integral-coleman-coefficient-content.md). Put $e=p^2-1$, $a=p-1$, and
$$
 c_m=(f/\Omega)^mL_{\mathfrak f}(\bar\psi^{\,m},m)\quad(m\ge3),\qquad
 s_E=2+\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p].
$$
The positive weights used below are all odd. They involve the primitive fixed curve and only its old marking. For all sufficiently large inert $p$ one has simultaneously for **every** $j\ge0$
$$
                 v_p(c_{p+je})+j\ \ge\ \min(p,s_E).                      \tag{1}
$$
Moreover for every integer $1\le b\le p$, the following three ideals in $\mathcal O_{K_p}/p^b$ are the same:
$$
 \big(p^j c_{p+je}:j\ge0\big)
  =\big(p^j c_{p+je}:0\le j<b\big)
  =\big(A_n(v_{\rm ell}):1\le n\le p\big).                               \tag{2}
$$
On the right the readings are the full first-layer holomorphic angular derivatives on the genuine smoothed elliptic unit from the linked paper. On the left there are no auxiliary characters or division fields. The numbers $c_m$ are in a single old number field: equivalently, each is the sum over the same fixed prime-to-$p$ old torsion orbit of a normalized algebraic Weierstrass derivative in the one invariant differential. For $m\ge3$ the derivative divided by $(m-1)!$ is given by the absolutely convergent sum of inverse $m$th powers; the generator of each ideal in the old residue kernel is its $\psi$-value. In particular none of the numbers in (1) vanishes.

If any of $c_p,pc_{p+e},p^2c_{p+2e},p^3c_{p+3e}$ has valuation below four then the whole usual $\Sha(E/\mathbf Q)[p^\infty]$ is zero. The statement follows from (1), parity and the alternating Cassels–Tate pairing, as in the linked work. The four ordinary algebraic values suffice to decide whether **any** member of the infinite family on the left can meet this threshold. They need not decide the finiteness of a primary group when the entire family misses the threshold.

The [earlier pure holomorphic construction for the coefficient-$225$ curve](../notes/2026-12-09-pure-holomorphic-values-from-the-actual-local-elliptic-unit-and-two-finite-sums-over-its-original-marks.md) already gives the inverse of $W(1-W)^e$ and integral coefficient congruences on the untwisted **constant** tame component, in the weights $1+je$, including higher-precision local Kummer comparisons at selected indices. Here the prefactor $\ell(W)^{p-1}$ and the crossed local coefficient put the whole ideal on the different weights $p+je$ of the two original Fermat curves and identify it with the full first-layer twisted system. The bound here uses the residual Kummer comparison.

## Exact coordinate change at the first division radius

Let $[-p]T=-pT+T^{p^2}$ with logarithm $\lambda$, normalized by its derivative at zero. Then $\lambda(T)/T$ has exponents divisible by $e$. Put $W=T^e/p$ and
$$
 \ell(W)=\lambda(T)/T,\quad W'=p^eW(1-W)^e .
$$
Initially $\ell$ is a formal series over the fraction field, with constant coefficient $1$. From $\lambda([-p]T)=-p\lambda(T)$ one gets the exact identity
$$
                      \ell(W)=(1-W)\ell(W').                             \tag{3}
$$
In particular $\ell$ is integral and $\ell\equiv 1-W\bmod p^e$. Indeed, $W_0=W$, $W_{i+1}=p^eW_i(1-W_i)^e$ satisfy $W_i\in p^{ie}\mathcal O\langle W\rangle$ for $i\ge1$. The product $\prod_{i\ge0}(1-W_i)$ thus exists in the restricted series ring and satisfies (3). Uniqueness as a formal series follows at the first nonconstant coefficient of a possible difference, since $1-p^{ej}$ is a unit in every positive degree $j$.

Let $H(Z)=\sum_{j\ge0} h_j Z^j$ where $h_j=[T^{a+je}]g(T)$ for the smoothed Coleman derivative $g$. Let $\beta$ be its fixed odd smoothing integer as in the linked note, and put $b_n=\beta^2+\beta^n$ for odd $n$. This is the actual smoothing factor on the coefficient in question. Every $b_{p+je}$ reduces to $\beta^2+\beta$ and is a unit. Taking the $a$-component under the full tame group, first in the invariant coordinate $z$ and then in $T$, gives as an identity of formal series
$$
 H(pW)=\ell(W)^a C\big(W\ell(W)^e\big),\qquad
 C(V)=\sum_{j\ge0}p^j b_{p+je}c_{p+je}V^j.                             \tag{4}
$$
Indeed the original holomorphic coefficient of $z^{a+je}$ in the smoothed old source is $b_{p+je}c_{p+je}$ and $z=\lambda(T)$. The square roots or differential of a different integral CM model may rescale $z$ by a local unit; one can identify the logarithm differential strictly, or replace $c_m$ by its corresponding unit power throughout (4). The intrinsic conclusions (1) and (2) are unaffected. In the formulas below choose the strict identification.

The substitution $V=W\ell(W)^e$ has linear coefficient one and an integral formal inverse. Multiplication by $\ell(W)^a$ likewise has an integral inverse. Consequently $C$ is integral. Modulo any $p^b$, all coefficients of $C$ generate precisely the same ideal as all those of $H(pW)$. These operations are triangular with unit diagonal on any finite initial segment. Since $h_j$ is integral, terms of $H(pW)$ with $j\ge b$ have coefficients in $p^b$. The identical ideal is therefore generated by the first $b$ coefficients of $C$, even if later coefficients of $C$ fail to tend to zero. Finally, the triangular derivative comparison of the linked paper identifies this ideal with that of the $A_n$ for $b\le p$. This proves (2). Their common divisibility by $p^{\min(b,s_E)}$ gives (1).

## An explicit congruence at arbitrarily large weights

Set $B_j=p^j b_{p+je}c_{p+je}$. For every $1\le b\le p$, the entire sequence of $B_j\bmod p^b$ is determined by $B_0,\ldots,B_{b-1}$ by an explicit rule. Define for $0\le i\le j$
$$
 d_{ji}=
  {a+(e+1)j-i-1\choose j-i}
        - e\,{a+(e+1)j-i-1\choose j-i-1};
 \qquad d_{ji}=0\quad (j<i),
$$
where a negative lower argument gives zero. Then for every $j\ge0$
$$
 B_j\equiv \sum_{0\le i<b} d_{ji}\,p^i h_i\pmod {p^b}.                 \tag{5}
$$
The first $b$ rows have unit diagonal and recover the displayed columns from the first $b$ values. To prove (5), reduce (4) using (3). One has $V=W(1-W)^e\bmod p^b$, where $b\le p<e$. Invert this as a **formal** substitution at zero. For a single monomial $W^i$ in the numerator of $(1-W)^{-a}H(pW)$, its coefficient in degree $j$ of the inverse substitution is, by change of variable in the formal residue,
$$
 [W^{j-i}](1-W)^{-a-ej}
             \left(1-\frac{eW}{1-W}\right)=d_{ji}.
$$
There is no division by $j$, so this formula remains integral even for weights of unbounded $p$-power divisibility. Equation (5) follows because all $p^i h_i$ with $i\ge b$ vanish modulo $p^b$. This reduction leaves the arithmetic question of the actual first four values; the infinitely many later indices obey the same four-digit constraints.
