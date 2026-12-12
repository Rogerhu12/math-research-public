# Simultaneous Mordell–Weil lifts of the quartic boundaries at bounded pole count

**Theorem (proved).** Fix $c>0$ and $s_0\ge0$. Let $(E,p)$ be an actual sufficiently large exceptional pair, $H=h(j(E))$, with at most $s_0$ rational primes in the denominator of $j(E)$. This includes all integral $j$. Use the [quartic spectrum](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) with minimum $r\ge c\sqrt p$, and put $F=\mathbf Q(E[2])K$ with $K$ the actual Cartan sign field. This field has degree at most twelve. Let $D$ be any [nontorsion bitangent difference](R2119-at-least-nine-nontorsion-contact-pairs-on-every-actual-plane-quartic.md), transported to the polarized $A$ over the algebraic closure. Its Kummer image is $F$-rational. Denote the sign of its lift by $\eta:G_F\to\{\pm1\}$, possibly trivial.

Write $B=E^\eta$ over $F$. The trace-zero element $u$ of the actual Cartan acts on $B[p]$ over $F$ since $K\subset F$. There is a nonzero class
$$
          \alpha\in B(F)/pB(F)
          \qquad\text{with}\qquad
          u\kappa(\alpha)\in\kappa(B(F)/pB(F)),                   \tag{1}
$$
where $\kappa$ is the ordinary Kummer injection into $H^1(F,B[p])$. The two classes are independent over $\mathbf F_p$, so the **same** twist $B/F$ has rank at least two. We specify the class by the graph boundary, up to the sign of the contact difference. In particular the second lift in (1) is an actual point over $F$.

## 1. A uniform height bound for marked contacts

For the principal polarization $\lambda$ on $A$ one has
$$
                           \widehat h_\lambda(D)\ll H .             \tag{2}
$$
Here the constant is independent of the binary form. We give the height argument, since controlling a multiplication matrix in a fixed threefold model without accounting for the varying polarization would not give (2).

Use fixed genus three and an even theta level sufficiently divisible and fixed once for all, permitting a fine level and a symmetric theta embedding by a fixed multiple of the principal polarization. The theta null height satisfies
$$
            h_\Theta(A,\lambda)\ll 1+\max(0,h_F^{\rm st}(A))
                    \ll 1+H+\log p\ll H .
$$
The first estimate is the comparison of [Pazuki, *Theta height and Faltings height*](https://arxiv.org/abs/0907.1458) for fixed dimension and level. The second follows from the stable Faltings isogeny inequality applied to the degree $(2p)^2$ quotient of the geometric cube and the elliptic comparison with $h(j)$. The last uses the [actual lower bound](R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md) $H\gg p$. These are absolute logarithmic heights. One can use a further fixed finite theta marking throughout: the theta null map at sufficiently high fixed level is quasi-finite on the moduli of principally polarized abelian varieties with that marking.

Here are details of the transfer to the canonical height. A quasi-finite map of fixed quasi-projective varieties over a number field bounds the height in any fixed projective embedding of the source by $O(1+h)$ for the target height. One proof stratifies the target into affines over each of which the source is contained in a finite scheme by Zariski's main theorem. Refine by affine charts and use generators integral over the target. The monic equations give the height bound for the generators by the polynomial root estimate, and fixed rational expressions on finitely many charts preserve it. All estimates apply at algebraic points of any degree. Use this on the locus of smooth nonhyperelliptic genus-three curves with an ordered marked contact pair and a compatible fixed level marking on their Jacobian, mapping to theta moduli. This is quasi-finite by geometric Torelli, finiteness of level choices and the 28 bitangents. One may work on fine level covers to have the universal family. The difference of the two sections maps algebraically to the universal Jacobian. Thus in fixed relative projective coordinates its logarithmic height is $O(1+h_\Theta)$.

For clarity one only needs an upper estimate in passing to canonical height. On finitely many locally closed base charts choose a projectively normal complete symmetric embedding by a fixed sufficiently high even power of a theta bundle. Such bundles are available after the fixed theta marking, or one may use the pullback of the Poincaré bundle by the graph of the polarization and take a fixed high power. The theorem of the cube gives pullback by doubling equal to the fourth power fibrewise. Coordinates of doubling are quartic forms on each fibre by projective normality, with coefficients of height $O(1+h_\Theta)$: trivialize the base line factors and choose lifts in the surjective restriction of quartic sections on finitely many charts by solving on full minors. Equivalently do this over each generic point and spread out, continuing on the proper closed complement. For a point $Z$ on the fibre this gives
$$
                 h([2]Z)\le4h(Z)+O(1+h_\Theta).
$$
Iterating and dividing by $4^j$ proves (2), allowing the fixed factor from the chosen embedding. The argument is geometric, so the various quadratic descent signs do not affect the bound.

## 2. Rational small coordinates

Reduce the matrix $M$ as in the ordinary product test. Over $F$ identify the Cartan twist with $E$. After twisting all three coordinates by $\eta$, the point $D$ is rational on the corresponding quotient of $B^3$. In reduced coordinates the graph kernel is $(k_1 v,k_2 v,Uv)$ for $v\in B[n]$, $n=2p$, with $U_p=u$ and $U_2=I$. Write $\mathbf k=(k_1,k_2)^t$ for the primitive column modulo $n$ obtained from the original second coordinate by the inverse binary basis change. In particular
$$
               M\mathbf k=0\bmod n,\qquad
            \operatorname{adj}(M)\equiv a_0\mathbf k\mathbf k^t\bmod n ,
              \qquad a_0\delta\equiv1\bmod p,\quad u^2=\delta I .   \tag{3}
$$
Here $a_0$ is the first entry of the original unreduced binary matrix. Fix $u$ once for the whole spectrum.

Choose a geometric lift $(x_1,x_2,x_3)$ of $D$ and put $x=(x_1,x_2)^t$. The following points are $F$-rational and independent of the lift:
$$
                 V=Mx,\qquad Z=nx=\operatorname{adj}(M)V,
                         \qquad W=nx_3.
$$
For a column of elliptic points $P$ and a real symmetric matrix $T$, denote by $\langle P,TP\rangle$ the sum of the entries of $T$ times the corresponding Néron–Tate pairings. The pullback polarization and (2) give
$$
      \langle V,\operatorname{adj}(M)V\rangle+\widehat h(W)
                    =n\widehat h_\lambda(D)\ll pH .               \tag{4}
$$
The reduced binary matrix and its adjugate have both eigenvalues comparable to $\sqrt p$ by $r\ge c\sqrt p$ and $rt-b^2=n$, $|2b|\le r$. In particular
$$
        \widehat h(V_i)\ll_c \sqrt p\,H,\qquad
        \widehat h(Z_i)\ll_c p^{3/2}H,\qquad
        \widehat h(W)\ll pH .                                     \tag{5}
$$

## 3. Nonzero boundary in two actual point groups

For $\sigma\in G_F$ the difference of the lift and its conjugate, in the order $\sigma x-x$ on coordinates, lies in the graph and defines a cocycle $v_\sigma\in B[n]$. Let $\gamma$ be the class of $2v_\sigma$ in $H^1(F,B[p])$. Kummer theory using $2x_i$ gives
$$
                     \kappa(Z_i)=k_i\gamma,\qquad
                     \kappa(W)=u\gamma .                           \tag{6}
$$
If $\gamma=0$, all three rational points $Z_1,Z_2,W$ are $p$-multiples in $B(F)$. By Silverman, *The Arithmetic of Elliptic Curves*, VIII.9.10(a), every nontorsion point of this twist over $F$ has canonical height $\gg_{s_0} H$: the degree is at most twelve, and the number of nonintegral places of its $j$ is at most $12s_0$. Thus every nontorsion $p$-multiple costs $\gg_{s_0}p^2 H$, contrary to (5). All three points being torsion would make $D$ torsion. We conclude that $\gamma\ne0$.

At least one $k_i$ is nonzero modulo $p$. Equation (6) gives the unique $\alpha$ in (1) with $\kappa(\alpha)=\gamma$, as well as the actual lift $W$ for $u\gamma$. A dependence would give an eigenvalue of $u$ over $\mathbf F_p$, impossible since $u^2=\delta$ with $\delta$ nonsquare. Finally $B(F)[p]=0$: over an extension of degree at most $24$ trivializing the twist, a fixed nonzero $p$-point would give an orbit of lines of size at most $24$, contrary to [transitivity](R2119-every-prime-level-isogeny-star-is-transitive-for-an-original-exceptional-curve.md). This proves the rank assertion. No equality of the contact characters for different bitangents is assumed.
