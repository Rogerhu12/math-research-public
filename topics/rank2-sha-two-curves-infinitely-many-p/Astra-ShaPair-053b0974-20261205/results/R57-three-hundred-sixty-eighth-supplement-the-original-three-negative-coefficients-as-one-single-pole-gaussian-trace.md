# The original three negative coefficients as one single-pole Gaussian trace

R57 Supplement 368 (proved; joint with original_cycle). The rational primitive is that of session 6d21b4e7 R1, with the normalization and oddness $[i]^*r=ir$ recalled in R299. The complete input is R306, and the three lower zeros used below were proved in R365.

Work at a sufficiently large good inert study prime $p$, set $q=p^2,\ N=q-1$, and use either of the two original Robert rows. All coefficient and residue identities in this note are in the residue field, enlarged by the unramified old field when needed. Write $E$ for the actual marked supersingular Gaussian curve and $T=(0,0)$. Take the same strict Honda parameter $Z$ as in R312, with $[\epsilon]Z=\epsilon Z$ for $\epsilon\in\mu_N$. Write $\beta$ for the reduction of the original logarithmic differential, so in this coordinate $\beta=G'(Z)dZ/G(Z)$ and $C_j=[Z^{jN}](\beta/dZ)$. Before the tame projection this is the differential of the actual old-shifted, smoothed Robert function, or the prescribed linear combination of those logarithmic differentials. Thus its poles are simple, on the actual prime-to-$p$ marked divisor, with residues the orders of that divisor taken with their original weights. The function is a unit at $O$: in the old product, the shifts have primitive nontrivial old order and the smoothing ideal is coprime to the old conductor. In particular the full $\beta$ is regular at $O$. Multiplicative constants in Robert functions have zero logarithmic differential; the smoothing divisor and its residues are retained. If the row has already been tame-projected, start with its indicated unprojected Robert differential: the coefficients $C_j$ at these indices are identical.

Use the previously constructed rational additive primitive $r$, with its only pole of order $p$ at $T$, $r(O)=0$, and $dr=dZ$. In the common differential normalization $x$ denotes the Weierstrass function with $xZ^2|_O=1$; its divisor is $2T-2O$. Explicitly if $dZ=b\omega$ relative to the algebraic invariant differential used for $r_{\rm old},x_{\rm old}$, take $r=b r_{\rm old}$, $x=b^{-2}x_{\rm old}$ after reduction. This includes the original local frame scale. In characteristic $p$ the Honda invariant differential in coordinate $Z$ is exactly $dZ$; in particular $r/Z=1+\eta$ with the positive powers of $\eta$ all congruent to $-1\bmod p$. This follows just by differentiating $r-Z$; the more precise first term of the shear is unnecessary.

For $m=3,p+2,2p+1$, set
$$
 M_m=mN+1,\qquad F_m=x^{p(mp+1)/2}r^{m+p-1},\qquad
 V=x^{q(p-1)/2}r^{p-1}.
$$
The exponents are integers since all three $m$ are odd. The pole order of $F_m$ at $O$ is $M_m$, with leading coefficient one. Its order at $T$ is $(m-1)q-mp+2p>0$, and it is regular at every other point. All three $F_m$ are odd under $[-1]$, because $m+p-1$ is odd. Their successive ratio, in the order displayed, is $V$. Consequently $F=F_{2p+1}-2F_{p+2}+F_3=F_3(1-V)^2$ has its sole pole at $O$.

For every $\epsilon\in\mu_N=\mathbf F_q^\times$, choose a Gaussian integer $a_\epsilon$ congruent to its Teichmueller lift modulo $p^2$. One can require $a_\epsilon=1\bmod\mathfrak f$ at the full old conductor by CRT. Each such endomorphism is separable on $E$. Define
$$
 \beta_0=N^{-1}\sum_\epsilon\epsilon^{-1}[a_\epsilon]^*\beta .
$$
The height-two reduction gives $\operatorname{ord}_Z[p^2]Z=q^2$. Therefore $[a_\epsilon]Z=\epsilon Z+O(Z^{q^2})$, including for the actual strict Honda CM identification. Since $\beta$ is regular at $O$, differentiation of the error cannot affect any of the coefficients up to $M_{2p+1}$, which is less than $q^2-1$. Tame orthogonality gives
$$
 \beta_0/dZ=\sum_{j\ge0} C_j Z^{jN}
$$
through precisely the range needed. In particular this operation does not replace the two prescribed old characters by other ones.

Assume the established lower-coordinate vanishings $C_1=C_2=C_{p+1}=0$. Then
$$
 \operatorname{Res}_O F_m\beta_0=C_m\qquad(m=3,p+2,2p+1).                 \tag{1}
$$
Indeed
$$
 Z^{M_m}F_m=(1+\eta)^l U_m(Z)^p,\qquad
  l=(m-1)\bmod p,\quad 0\le l<p,\quad U_m(0)=1.
$$
Here $xZ^2$ has constant one and its exponent is divisible by $p$; the exponent $m+p-1$ of $r/Z$ is congruent to $l$. Over the perfect residue field this gives the displayed expression. A contribution from $i$ factors $\eta$, $0\le i\le l$, has degree congruent to $-i\bmod p$. To pair with the tame differential in the residue, its degree must be $kN$ for $0\le k\le m$. Hence $k\equiv i\bmod p$. The constant term pairs with $C_m$. At $m=3$ the only other possible terms involve $C_2,C_1$. At $m=p+2$ the possibilities are $k=1,p,p+1$; at $m=2p+1$ they are $k=p,2p$. These are exactly the asserted lower vanishings, proving (1).

In the negative reading normalized in R365 by $z=\operatorname{Norm} Z$ between the two indicated torsion layers and by $z\, d\log(\operatorname{Norm}G)/dz$, that result gives
$$
 A_{p+2N}=C_{2p+1}-2C_{p+2}+C_3.
$$
For reference the trace uses $x_a/Z=1+aS+aS^{p+1}-a^2S^{2p+1}/2+\cdots$, $S=Z^N,\ a\in\mathbf F_p$, with $dx_a/dZ=1$ to this precision. The first term of $Zz'/z$ is $-S^{p-1}$. In the trace at $S^{3p}$ the uncorrected binomials give $-C_{2p+1}+2C_{p+2}-C_3$; the corrected binomials touch only $C_{p+1},C_2,C_1$, with $C_{p+1}$ obtained from the preceding $S^{2p}$ equation and the two previously vanishing negative readings. Thus the sign in the physical single-pole answer is
$$
 A_{p+2N}=\operatorname{Res}_O F_3(1-V)^2\beta_0
 =-\sum_{Q\in\operatorname{poles}\beta} \operatorname{Res}_Q(\beta)\,
              (\Pi F)(Q),                                                \tag{2}
$$
where for an odd rational function $H$ regular off $O$ of pole order at most $M_{2p+1}$,
$$
 \Pi H=N^{-1}\sum_\epsilon\epsilon^{-1}\operatorname{Tr}_{[a_\epsilon]}H,
 \qquad
 (\operatorname{Tr}_{[a]} H)(Q)=\sum_{[a]P=Q} H(P) \quad(Q\ne O).
$$
To prove (2), apply the global residue theorem to $F[a_\epsilon]^*\beta$. Every point over its old logarithmic divisor is unramified for $[a_\epsilon]$; its residue is the indicated old residue multiplied by the value $F(P)$. All preimages of old polar points avoid $O$. There is no separate term at $T$, and reduction of a pole residue to zero simply gives zero contribution. The formula also holds separately for each $C_m$ with $F_m$. The square in (2) is inside the actual isogeny traces.

In fact $\Pi F$ is a canonical rational function on the original marked curve, independent of the Gaussian lifts. For any $H$ as above the other branches of $[a]^{-1}$ above $O$ are regular for $H$. Thus the entire principal part of $\operatorname{Tr}_{[a_\epsilon]}H$ at $O$ comes from replacing $Z$ by $\epsilon^{-1}Z+O(Z^{q^2})$ in the original principal part. The omitted terms cannot affect a negative coefficient since $M_{2p+1}<q^2-1$. Taking the average keeps exactly the coefficients of $Z^{-k}$ with $k\equiv1\bmod N$. Both sides are odd: field trace under an isogeny commutes with inversion. A regular odd function on the proper elliptic curve is zero in odd characteristic. These observations identify $\Pi H$ uniquely by its principal part and parity. They also give an intrinsic projector on the space of odd rational functions with this pole bound. Its image has dimension at most $2p+1$, since the putative $Z^{-1}$ coefficient must vanish by the residue theorem applied to $(\Pi H)dZ$. Thus (2) has a fixed finite set of old torsion evaluations even though its rational function varies with $p$. Neither the square before trace nor the existence of its canonical projection determines the nonvanishing of the full old weighted sum as the study prime varies.
