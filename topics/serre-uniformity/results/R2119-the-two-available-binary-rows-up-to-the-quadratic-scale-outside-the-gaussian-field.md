# The two available binary rows up to the quadratic scale outside the Gaussian field

**Proved.** For any non-CM elliptic curve over $\mathbf Q$ and a sufficiently large actual exceptional $p$, let $K$ be the normalizer quotient, $\delta$ the binary sign, $F$ its field (possibly trivial), $I=\mathbf Q(i)$, $\xi=\delta\chi_K$, and $b_2$ the indicator of ramification at two. Write
$$
       D=\operatorname{cond}\delta,\qquad
       D'=D/p^{\mathbf1_{p\mid D}},\qquad d=|\operatorname{disc}K|.
$$
Assume **either** of the following two conditions, on the characters before stripping:
$$
       \delta(-1)=(-1)^{b_2(\delta)}
       \quad\text{or}\quad
       \xi(-1)=-(-1)^{b_2(\xi)}.                                    \tag{1}
$$
Then
$$
        D'\gg p/\log^3(2p),\qquad
        K\ne I\ \Longrightarrow\ D'\gg p^2/\log^6(2p).                \tag{2}
$$
There is an absolute $c>0$ such that in the second case, if $D'\le cp^2/\log^4(2p)$, then $J$ is integral, $K=F$ or $\chi_K=\delta\chi_{-4}$, $p\nmid D$, only the first row of (1) occurs, and $K=\mathbf Q(\sqrt{-m})$ with $m$ odd squarefree congruent to one modulo four, $p\equiv3\bmod4$. In particular **the second row alone with $K\ne I$ forces $D'\gg p^2/\log^4(2p)$**, as does either row with $p\equiv1\bmod4$. There is no height or pole hypothesis in any of these implications.

Even without (1) one has
$$
 K\not\subset FI\ \Longrightarrow\
 D'\gg_\epsilon\begin{cases}
 p^{4-\epsilon}&p\nmid D,\\
 p^{3-\epsilon}&p\mid D .
 \end{cases}                                                       \tag{3}
$$
The thresholds here may be ineffective.

## Proof

Apply [the simultaneous sign theorem](R2119-a-four-character-burgess-witness-for-the-actual-binary-field-with-all-poles-removed.md), (2), to this single coefficient to get (3). For the rest assume (1) and $D'\le cp^2/\log^4(2p)$ with $c$ small enough. Thus $K\subset FI$. Write $\omega=\delta$ or $\xi$ according to the chosen row, and $D_0$ for its conductor stripped of $p$. The quotient character is unramified at $p$, and away from two its ramification is contained in that of the binary sign by [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md), as used in [R2065, (13)–(14)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md). Hence $D_0,d\le 8D'$. Apply [R1947, opening theorem](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) to the chosen row. It gives
$$
                   J\in\mathbf Z,\qquad
            1+h(J)\ll p(1+D_0)\log^3(2p).
$$
For class number one, $d$ is bounded absolutely by the class-number-one theorem, so R2065 (2) gives $1+h(J)\gg p^2$, proving the first lower bound in (2). If $K\ne I$, the containment $K\subset FI$ in fact gives $\chi_K=\delta$ or $\delta\chi_{-4}$. Thus $p\nmid D$ and $D'=D\le4d$, impossible for class number one and large $p$. If $K=I$, we have already finished (2).

For class number greater than one the **integral** case of [the trace-plane theorem, (1)](R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field.md) gives $p^2\ll d\log^6(2d)$. Since $d\le8D'$ and $D'\le p^2$, this proves the stronger bound in (2) and also the first one.

Finally in the non-Gaussian containment case $\xi=1$ or $\chi_{-4}$, neither satisfying its row. If $K=F$, the first row and the imaginary sign of $K$ require ramification at two. An even squarefree radicand is excluded by [R2097, §3.1](R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md). In the other case $F$ is real and the first row requires it to have odd discriminant $m>1$, so $K=\mathbf Q(\sqrt{-m})$ with $m\equiv1\bmod4$ again. R2097 §1 forces $p\equiv3\bmod4$. At $p\equiv1\bmod4$ even the Gaussian possibility is absent since $p$ must be inert in $K$. This proves all the claimed refinements.

The exceptional Gaussian branch in (2) uses only the fixed-field integral lower bound. No elimination of arbitrary active cubic contacts at that field or of an unrestricted binary conductor is asserted.
