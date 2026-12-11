# Exact local inertia and fewer global division inputs at a supersingular fixed target

Use [the exact span](R2119-the-exact-local-span-of-one-high-layer-including-ramified-directions-and-anomalous-residue.md) and [the small input construction](R2119-a-small-subset-of-one-original-layer-gives-a-base-of-controlled-degree-and-full-depth-on-every-remaining-direction.md) for $A=X_0(r)$ at $r=17$ or $19$. Suppose in addition that **$A$ has supersingular reduction at the original prime $p$**. Write $K_0=\mathbf Q_{p^2}$, $O=\mathcal O_{K_0}$, $F=K_0(p^{1/e})$ for the common local completion of the projective $r$-tower at $p$ and $e\in\{1,2,3\}$. For $i>0$ use the ramified depth $\delta$ of the span theorem. Put
$$
            m_0=0,\qquad m_i=\lfloor i\delta\rfloor\quad(1\le i<e).
$$
In particular each $m_i$ for $i>0$ is positive.

**Local theorem.** At any sufficiently high level take the field obtained by adjoining the $p^n$-division points of its undivided sibling markings $B_H$ to $F(A[p^n])$. Its whole relative Galois group is inertia and, as an abstract $O$-module, is
$$
                 \bigoplus_{0\le i<e} p^{m_i}A[p^n].              \tag{1}
$$
It is unchanged upon including the markings of every other level. This describes the local extension at each one of the original $p$-places individually. In particular the first layer has degree $p^2$ in all three cases, and at depth $n$ its degree is $p^{2\sum_i(n-m_i)^+}$.

**Global consequence.** In the small input theorem at a high layer $b$ replace its number of chosen integer combinations by
$$
     d=\min\left(d_b,\ e+\left\lfloor\log_{p^2}
                          \frac{D_b}{2e(1-p^{-2})}\right\rfloor\right).
                                                                    \tag{2}
$$
All assertions on degrees and the ordinary quotient there continue to hold with this improvement. For depths $1\le n\le l$ only, one may replace the first $e$ in the sum on the right by $\#\{i:m_i<l\}$. Thus for $l=1$ that term is one. These inputs are still integral combinations of actual global points, although the saving uses a local endomorphism action.

## 1. The integral local action

By the [two cyclic blocks calculation, §1](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md), applied locally to the good supersingular curve $A/\mathbf Q_p$, inertia acts on $T_p A$ by all units of the unramified quadratic order. The action over $K_0$ commutes with that order, and $T_pA$ is free of rank one over it. Recall that the argument uses the crystalline unramified quadratic self-twist for trace zero, an integral primitive intertwiner and the valuations of primitive formal torsion points. By [Tate, *p-Divisible Groups*, Theorem 4](https://math.bu.edu/people/jsweinst/AWS/Files/TatePDivisibleGroups.pdf) this action of the order on the generic $p$-divisible group over $K_0$ acts on the integral $p$-divisible group. Supersingularity identifies this connected group with the formal group of the elliptic curve. The action on the logarithm of the formal group is by the tangent embedding, an isomorphism from that order onto $O$ (the two embeddings differ by Frobenius). We use this identification throughout. These are local endomorphisms, not global endomorphisms of $A$.

Over $F$ the residue group has order $(p+1)^2$ prime to $p$. Thus the $p$-completion of $A(F)$ identifies with the formal subgroup by removing the prime-to-$p$ residue contribution. The formal logarithm identifies it with
$$
             \mathfrak m_F=pO\oplus\bigoplus_{1\le i<e}p^{i/e}O
$$
since $e<p-1$. Kummer translation at each depth respects the $O$-action after restricting to a group fixing the corresponding torsion. Indeed a formal point has formal division points since the special curve has no geometric $p$-torsion, and applying any of the integral formal endomorphisms to the division equation gives the required compatibility. Prime-to-$p$ torsion contributes nothing.

By the span theorem the local $\mathbf Z_p$-span of the points at any high layer is already the $O$-submodule
$$
                         N=pO\oplus\bigoplus_{1\le i<e}p^{i\delta}O .
$$
The fractional parts of $i\delta$ permute the nonzero fractions with denominator $e$. Consequently in a reordered $O$-basis of $\mathfrak m_F$ the elementary exponents of $N$ are exactly $m_i$.

## 2. Translation on the absolute inertia kernel

Let $I_F$ be the absolute inertia group over $F$, and let $I_\infty$ be the subgroup fixing $A[p^\infty]$. For an $O$-basis of the completed point group, Kummer translation on $I_\infty$ has image the full product of $e$ copies of $T_pA$. We give the injectivity and independence details.

First $A[p]^{I_F}=0$ since the residual scalar group over $F$ has index at most $e$ in $\mathbf F_{p^2}^\times$. Hence restriction from $H^1(F,A[p])$ to $I_F$ is injective. Restriction further to $I_\infty$ on these classes is injective by inflation-restriction: the abelian quotient $I_F/I_\infty$ contains a scalar whose difference from one is invertible on $A[p]$, so its first cohomology vanishes. Thus no nonzero residual combination of basis points over $O/p$ has zero translation there. The combined image is stable by the residual inertia scalars, which generate $\mathbf F_{p^2}$ as an algebra since their order is at least $(p^2-1)/3>p-1$. It is a vector space over that field, and if proper it would be annihilated by a nonzero linear functional, contrary to injectivity and local $O$-linearity. The closed integral translation image is a $\mathbf Z_p$-module and Nakayama gives the assertion at every depth.

On taking inputs in $N$ the elementary exponents now give exactly (1) already on $I_\infty$. More explicitly the translations on a basis of $N$ determine all marked translations by $O$-linearity, and conversely those on the marks determine the basis translations by $\mathbf Z_p$-linearity. On the absolute group fixing $A[p^n]$ they cannot exceed (1) since the basis points of $N$ are the prescribed multiples of an ambient basis. Thus the whole finite extension is generated by inertia. This argument also proves the assertion on adjoining further marked layers by the upper inclusion in the span theorem.

## 3. Compressing with the local coefficient field

At each of the $D_b/(2e)$ places at the chosen layer take the quotient $N/pN$ of dimension $e$ over $\mathbf F_{p^2}$. For a finite range through depth $l$ one can instead use
$$
                 (N+p^l\mathfrak m_F)/(pN+p^l\mathfrak m_F),
$$
of dimension $\#\{i:m_i<l\}$. The original global input space modulo $p$ maps **onto its underlying additive space** by the exact local span. Thus a random integral combination with coefficients uniform modulo $p$ gives a uniform vector there. The probability that $d$ independent samples miss the full coefficient span at one place is at most
$$
             \frac{p^{2e}-1}{p^2-1}p^{-2d}
$$
in the unrestricted case, and similarly with the smaller dimension in the finite case. The hyperplane count and union bound of the small input theorem over this larger field give (2), using the entire basis if that is smaller. As there, replace the samples by a basis of their global $\mathbf F_p$-span and extend to $d$ independent inputs.

Locally the selected points now generate by **$O$-linear** combinations to the required depths. Over the local field with target torsion adjoined, any Galois element fixing their divisions therefore fixes the divisions of all the marked points by the formal Kummer compatibility in §1. No global multiplication by a nonrational coefficient is needed. Thus the splitting proof of the small input theorem applies everywhere over $p$, and the global independence, exact degree and class group arguments of that theorem apply unchanged.
