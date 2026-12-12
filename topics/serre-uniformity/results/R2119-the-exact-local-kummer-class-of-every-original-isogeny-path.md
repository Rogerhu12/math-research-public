# The local Kummer class of every path from one rational marking

Let $p>37$, $X=X_{\rm ns}^+(p)$ and $P\in X(\mathbf Q_p)$ be a noncuspidal marking with a potentially good supersingular elliptic representative. Use a representative over $\mathbf Q_p$ with the given normalizer orbit. This includes the actual rational marking and the local good lifts used in [the rational cuspidal subgroup computation](R2119-the-exact-rational-cuspidal-subgroup-of-the-original-normalizer-away-from-six.md). Put
$$
        e=(p-1)/2,\qquad B=p(p+2),\qquad L=\log_a\bmod e
$$
for $a$ primitive modulo $p$. Choose a finite collection of prime-to-$p$ isogenies from the representative of $P$, of **arbitrary and possibly different degrees**, and transport its marking. Composites along arbitrary prime-to-$p$ paths are allowed, including the identity. Write $P_j$ for the target markings and $E_j$ for their geometric good reductions, with $E_0$ denoting the reduction at the start. Let $Z=\sum n_j P_j$ be a degree-zero divisor defined over a finite extension $F/\mathbf Q_p$, even if the individual paths are not defined there.

**Theorem (proved).** For the [common supersingular function](R2119-one-supersingular-function-for-all-original-discriminant-ratios.md) $\Phi$, all ratios $\Phi(E_j)/\Phi(E_0)$ belong to $\mathbf F_p^\times$. Define
$$
                     z_\Phi=\sum_j n_j L(\Phi(E_j)/\Phi(E_0)).
$$
Use the Hilbert 90 class $T_0$ of [the line calculation](R2119-unconditional-line-kummer-classes-with-exact-local-powers-and-ray-relations.md), with the target convention $g_i=(\tau^iG_1)(Z)^{-1}$. Then
$$
               T_0(Z)=p^{-B z_\Phi}\ \ \text{in }F^\times/F^{\times e}.
                                                                    \tag{1}
$$
For $m=\gcd(e,\sum_{t=1}^e tL(t))_{(6)'}$ and the rational cusp generator $Q$ of order $m$ this implies
$$
               t_Q([Z])=p^{-3 z_\Phi}\ \ \text{in }F^\times/F^{\times m}.
                                                                    \tag{2}
$$
In particular for **every** prime $q\ne p$, and over $\mathbf Q_p$,
$$
         t_Q(T_qP-(q+1)P)=p^{36(q-1)L(q)}
                                  \pmod{\mathbf Q_p^{\times m}}.     \tag{3}
$$
There is no exception for $q\mid m$. The equality (3) is unchanged for any rational degree-one class in place of $P$ since evaluation on degree-zero classes is Eisenstein.

## 1. Equal valuations at the original marking

Use $C=\mathbf Q_p(\zeta_p)^+$ to denote the degree-$e$ subextension fixed by inversion, and $\tau$ given by $a$. Over a good extension with an integral generating differential, every nonzero $p$-point $R$ is formal. Write $t_R$ for its formal parameter and use $v(p)=1$. Then
$$
                            \sum_{R\ne0}v(t_R)=1,
$$
where the sum is over $p$-torsion. Indeed the $p$-series divided by the parameter has constant term $p$ and Weierstrass degree $p^2-1$ by supersingularity. The division function $\psi_{p+1}$ used in $G(R)=\Delta^B\psi_{p+1}(R)^{-12}$ is its leading term times a principal unit, as $p+1$ is a unit. Thus $v(G(R))=12Bv(t_R)$. The $e$ norm orbits in the products $G_i$ partition these points. Since $P$ is rational, the $G_i(P)$ belong to $C$ and are conjugate there. Consequently
$$
                     v(G_i(P))=12B/e\qquad\text{for every }i.
$$
For every degree $d$ prime to $p$, using multiplicative indices $i\bmod\{\pm1\}$ as in the line calculation, this gives
$$
          \overline{G_i(P)/G_{i/d}(P)}=d^{24B}.                   \tag{4}
$$
In fact the numerator is the conjugate of the denominator under $d$, and the tame action on a uniformizer of $C$ has residue multiplier $d^2$. No equality of the individual torsion parameter valuations has been assumed.

## 2. Cancellation of all degree factors

For a path to $P_j$ of total degree $d$, write $u$ for its discriminant ratio with differential transported by pullback, and $\bar u$ for its good reduction. At each transported torsion point the formal parameter has ratio one to its original value modulo the maximal ideal. The degree is prime to $p$ and compatible parameters have linear coefficient one. Thus the target-to-source ratio of $G$ at that point is a unit with residue $\bar u^B$. Restoring the Weil pairing by a Cartan element of norm $1/d$ identifies the target orbit $i$ with the transport of the original orbit $i/d$. By the orbit size $2(p+1)$ and (4),
$$
            \overline{G_i(P)/G_i(P_j)}
                  =d^{24B}\bar u^{-2(p+1)B}
                  =\left(\frac{\Phi(E_j)}{\Phi(E_0)}\right)^{-2B}.
                                                                    \tag{5}
$$
The last equality is the common function formula, composed along the path. Any isogeny in question can be factored geometrically into steps of prime degree. The ratio $\bar u$ is defined over $\mathbf F_{p^2}$ because on an $\mathbf F_p$-model of the supersingular source the square of Frobenius is scalar $-p$ and thus preserves the entire kernel. This proves the assertion about $\mathbf F_p$.

By degree zero, (5) gives $\bar g_i=a^{-2Bz_\Phi}$ for all the conjugate factors $g_i$ in the target convention, now using additive translates $\tau^iG_1$. Their product is one as the norm of the function is constant. The proof of §6 of the line calculation only uses this product and the common residue $a^{2k}$, giving $T_0=p^k$ with $k=-Bz_\Phi$. More explicitly, the weighted product $\prod_i g_i^i$ has residue $(-1)^{(e-1)k}$. For a Hilbert 90 solution $Y$ the quotient by the $k$-th power of a uniformizer $\varpi$ with $\varpi^e=(-1)^{e+1}p$ has Galois ratios reducing to one over $F$. Correcting by the principal $e$-th root of $(-1)^{(e+1)k}/\prod_i g_i^i$ gives an $e$-th root of $T_0/p^k$ over $F$ as in that proof.

The divisor computation in §2 of the rational cuspidal subgroup calculation applies to this same $g_i$ on any degree-zero target divisor. It gives (2) since $B\equiv3\bmod e$. For the divisor in (3) the product of the $\Phi$-ratios over the $q+1$ lines equals $q^{-12(q-1)}$ by the common function formula. This proves (3) with the stated sign.
