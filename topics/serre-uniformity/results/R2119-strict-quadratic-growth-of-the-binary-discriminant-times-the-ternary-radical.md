# A strict quadratic exponent for the binary discriminant times the ternary radical at every noncube

Let $E/\mathbf Q$ be non-CM with $J=j(E)\notin\mathbf Q^{\times3}$. Select any finite set of attained nonsplit Cartan normalizer levels $p^h$ at distinct primes $p>37$. Let $P$ be their product, with **all** their actual quotient fields allowed. Let $k$ be the permutation sign field on $E[2]$, possibly trivial, and $d=|\operatorname{disc}k|$ (one if trivial). Put
$$
  T=\prod_{q\ge5,\ 3\nmid v_qJ}q,\qquad
  V=\prod_{q\ge5,\ v_q(J-1728)>0\ {\rm odd}}q,\qquad
  O=\prod_{q\ge5,\ v_qJ<0\ {\rm odd}}q .
$$

**Theorem (proved).** There is an absolute $b>0$ such that
$$
                         dT\asymp VOT\gg P^{2+b}.                  \tag{1}
$$
The lower bound may be ineffective. Thus for integral $J$ one always has $VT\gg P^{2+b}$, with no restriction on the number, discriminants, class numbers or relative weights of the rotation fields. The same conclusion, with half the gain, holds whenever $O\le P^{b/2}$. All levels may be taken at their maximal attained depths.

Here $k$ is cut out by the squareclass of $J-1728=c_6^2/\Delta$. Thus outside six the ramified primes are exactly those in the disjoint union of the supports of $V,O$, proving the comparability in (1). This explains precisely which extra poles are paid for in passing from $VT$ to the unconditional bound $dT$.

## 1. The sign not covered by a binary witness

Put $I=\mathbf Q(i)$ and $M=\mathbf Q(\sqrt{-3})$. Let $L$ be the compositum of $kI$ and all selected quotient fields $K$. For $g\in\operatorname{Gal}(L/\mathbf Q)$ denote by $D_-(g)$ the product of the selected levels whose quotient fields have negative sign on $g$. By [the four-character binary witness](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md),
$$
               D_-(g)\ll_\epsilon d^{1/4+\epsilon}
                          \quad\text{whenever }g|_{kI}=1.           \tag{2}
$$
Let $c$ be complex conjugation. Since every $K$ is imaginary,
$$
                  D_-(g)D_-(cg)=P .                                 \tag{3}
$$
Consequently it suffices to construct a product of Frobenius elements having the same restriction to $kI$ as $c$, with small nonzero true traces.

First dispose of $M\subseteq kI$. Then $kI=MI$ and $d$ is bounded. Averaging the logarithm of (2) over $\operatorname{Gal}(L/kI)$ shows that the product of all levels with field outside $kI$ is bounded, since each of their logarithms occurs with probability $1/2$. The only imaginary quadratic fields inside $MI$ are $M,I$, both of class number one. Hence for large $P$ the combined class-number-one product is at least $P^{1/2}$. By [the quantitative rank theorem, (2)](R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md), $VT\gg P^{2+b_0}$ for an absolute $b_0>0$. This gives (1) in this case.

Assume now $M\not\subseteq kI$. If $kI$ has degree four, write $K_0$ for its unique imaginary quadratic subfield other than $I$. It is $k$ when $k$ is imaginary and is given by the product of the characters of $k$ and $I$ otherwise. Its absolute discriminant is $\ll d$. To agree with $c$ on $kI$ it suffices to be negative on both $I$ and $K_0$. When $kI=I$ only the first sign is required. There is **no** assumption that either field occurs as an actual quotient.

## 2. Two short true traces

Put $H=dT$. We may suppose $H\le P^{2+\eta}$ for a small fixed $\eta>0$ and $P$ large. Choose $\eta<1/10$ no larger than the constant of [the positive interior mass theorem](R2119-positive-reciprocal-mass-of-simultaneous-primes-in-a-strictly-shorter-interior-interval.md). Apply that theorem to the actual ternary cubic partition character of $M(\sqrt[3]J)/M$ first with the norm pullback of the character of $I$, and, when needed, also with that of $K_0$. The cubic character is nontrivial by the noncube assumption, and the quadratic characters are nontrivial on $M$ by the current case. Use the respective parameters
$$
              X_1=C P^{\eta/10}T,\qquad X_2=C P^{\eta/10}dT .
$$
An absolute $C$ suffices by the conductor bounds since the rational cubic conductor outside six divides $T$. When only the first character is needed keep $X_2$ as an upper-bound parameter.

In each application the detected primes $q$ have reciprocal mass at least $\eta$ in
$$
                         X_i^\eta<q<X_i^{1/2-\eta}.
$$
They split in $M$, act nontrivially on the cubic partitions, and have negative sign for the respective prescribed field. The upper limits are less than $P$ since $(2+11\eta/10)(1/2-\eta)<1$. We may omit all primes dividing $6PdT$, since their number is $O(\log P)$ while the lower limits are fixed positive powers of $P$. We may also omit every true pole, as in [the positive proportion theorem, §1](R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition.md): the congruences $q\equiv\pm1$ at each selected level imply $P\mid q^2-1$, so there are at most $2^{\omega(P)}=P^{o(1)}$ candidates below $P$.

Choose $q_1$, and $q_2$ if needed, from the remaining sets. Their Frobenius signs on $L$ are unambiguous by [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md). Let $g_i$ denote these signs. By the true trace argument of [the strict fourth-power theorem, §2](R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md), the projective ternary action is a three-cycle and on a good model over the prime residue field we have
$$
                  D_-(g_i)\mid a_i,\qquad 0<|a_i|\le2\sqrt{q_i}.
$$
For $kI=I$ take $g=g_1$. Otherwise use a single $g_i$ if it is negative at both fields. If neither is, the two sign pairs are $(-,+)$ and $(+,-)$, so take $g=g_1g_2$. In every case $g$ agrees with $c$ on $kI$ and
$$
               D_-(g)\le4 (X_1 X_2)^{1/4-\eta/2} ,
$$
since a negative sign of a product occurs in at least one factor.

## 3. The strict gain

By (2) applied to $cg$, with $\epsilon=\eta/8$, and by (3),
$$
 \begin{aligned}
  P&\ll_\eta d^{1/4+\eta/8}
           P^{\eta/20}(dT^2)^{1/4-\eta/2}\\
   &\le P^{\eta/20}H^{1/2-3\eta/8}.
 \end{aligned}
$$
But $\eta/20+(2+\eta)(1/2-3\eta/8)<1$. This contradicts $H\le P^{2+\eta}$ for large $P$. Taking the smaller of $\eta,b_0$ proves (1).
