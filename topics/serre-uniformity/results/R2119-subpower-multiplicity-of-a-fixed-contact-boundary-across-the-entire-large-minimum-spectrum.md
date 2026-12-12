# Subpower multiplicity of a fixed contact boundary across the entire large-minimum spectrum

**Theorem (proved).** In the [simultaneous Mordell–Weil lift theorem](R2119-simultaneous-mordell-weil-lifts-of-the-quartic-boundaries-at-bounded-pole-count.md), fix $s_0$ and $0<c<\sqrt{8/3}$. Fix the Cartan element $u$ and hence the original quotient $A$ for the entire spectrum. Transport each bitangent difference to $A$ by the identification of its polarized quotient with the fixed $A$ in the original graph coordinates. Work on $A/\{\pm1\}$ over the same field $F$. Count only $r\ge c\sqrt p$ and nontorsion contact differences.

For each fixed sign character $\eta$ over $F$ and fixed signed pair $\{\pm\alpha\}$ in $E^\eta(F)/pE^\eta(F)$, the number of polarizations yielding this data is
$$
                             O_{c,s_0,\epsilon}(p^\epsilon)         \tag{1}
$$
for every $\epsilon>0$, uniformly in the exceptional pair. Here $\alpha$ is the actual boundary of the cited theorem. In particular for every $\epsilon>0$ the full family gives
$$
                           \gg_{c,s_0,\epsilon}p^{1/2-\epsilon}
$$
distinct pairs of data with both Mordell–Weil lifts, and at least that many distinct $F$-rational points with nontorsion lifts on the **same** Kummer quotient. This lower bound holds also if one retains just one nontorsion contact per polarization.

## 1. A bounded-rank lattice for a fixed boundary

Put $B=E^\eta$, let $\Lambda=B(F)/B(F)_{\rm tors}$, and use the Euclidean norm squared $\widehat h/H$ on it, $H=h(j(E))$. The cited theorem gives a positive lower bound on the least nonzero norm depending only on $s_0$ and no $p$-torsion. Thus $B(F)/pB(F)=\Lambda/p\Lambda$. For each class under consideration choose the lift sign giving the same fixed nonzero $\alpha$. Retain the notation $V,Z,M,\mathbf k$ in reduced coordinates from that theorem. In $\Lambda$ we have
$$
       Z=\operatorname{adj}(M)V,\qquad
       Z_i\equiv k_i\alpha\bmod p\Lambda,\qquad
       \|Z_i\|\ll_c p^{3/4},\qquad
       \langle V,\operatorname{adj}(M)V\rangle/H\ll p ,           \tag{2}
$$
where the last pairing is in the original canonical height normalization. Coordinates of $V$ are rational combinations of those of $Z$.

All coordinates $Z_i$ in the entire collection for this one datum span rank at most four for sufficiently large $p$. Otherwise take five independent ones and saturate their span in $\Lambda$, obtaining a rank-five lattice $T$. The map $T/pT\to\Lambda/p\Lambda$ is injective by saturation. Since the five vectors modulo $p$ lie on a single line, their span has index divisible by $p^4$ in $T$ by elementary divisors. Its covolume is at least a constant times $p^4$, using the lower bound on the first minimum and the fixed-dimensional volume bound for $T$. But Hadamard's inequality and (2) bound the covolume by $O_c(p^{15/4})$, a contradiction. There is no assumption on the rank of $B(F)$.

## 2. One small functional for the whole collection

Let $T$ now be the saturation of the span of all coordinates of $Z$ for this datum, of rank at most four. It contains all coordinates of $V$ as well. Also $\alpha$ belongs to $T/pT$ by (2), since some $k_i$ is a unit modulo $p$. The dual lattice contains a basis of functionals of norm bounded solely in terms of $s_0$. For instance successive-minima transference bounds the last dual minimum by a dimensional constant divided by the first primal minimum, and the fixed-dimensional lattice basis bound gives such a basis. Choose a basis functional $\ell$ nonzero on $\alpha$ modulo $p$. This single choice works for all the polarizations being counted.

The two-dimensional integral column $v=\ell(V)$ gives the positive integer
$$
                N=v^t\operatorname{adj}(M)v
                       \ll_{s_0} p .                              \tag{3}
$$
Indeed diagonalize the positive real matrix in (2) and apply the bound on the norm of $\ell$ separately to the resulting vectors. For positivity and the crucial congruence use
$$
        \operatorname{adj}(M)\equiv a_0\mathbf k\mathbf k^t\bmod p,
                  \qquad a_0^{-1}\equiv\delta\bmod p .
$$
Here $\delta=u^2$ is fixed. Relation (2) gives $a_0\mathbf k^t v\equiv\ell(\alpha)$, so
$$
                          N\equiv\delta\,\ell(\alpha)^2
                                      \not\equiv0\bmod p.          \tag{4}
$$
Thus, while $M$ varies, (3)–(4) give only a bounded number of possible positive integers $N$. Real positivity alone would not give this conclusion.

## 3. Counting the binary forms

The adjugate represents the same binary class as $M$. A positive integer $N$ can be represented by at most $\tau(N)$ proper form classes of fundamental discriminant $-8p$, with $\tau$ the divisor function. Indeed, for a form given by an integral ideal $I$ of the maximal order, representation gives an element $\xi\in I$ with $|\operatorname{Norm}\xi|=N\operatorname{Norm} I$. The integral ideal $(\xi)I^{-1}$ has norm $N$ and determines the inverse class. The number of ideals of that norm is at most $\tau(N)$ by quadratic prime factorization, including ramified primes and allowing imprimitive representations. Passing to improper classes can only decrease this count. By the [exact spectrum](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md), each improper class gives one polarization. The divisor bound proves (1).

By [the distribution of minima](R2119-the-sharp-elliptic-degree-distribution-and-a-plane-quartic-equivalence-for-uniformity.md) a positive proportion of the spectrum satisfies the chosen cutoff. Its size is $\gg_{c,\epsilon}p^{1/2-\epsilon}$ by Siegel. Each member has nontorsion contacts by the [contact count](R2119-at-least-nine-nontorsion-contact-pairs-on-every-actual-plane-quartic.md). Applying (1) with a smaller exponent yields the asserted number of different data. Finally a fixed Kummer point with nontorsion lifts determines its sign character and its boundary up to sign: use the **same** quotient by $(0,v,Uv)$ before any binary changes of coordinates. Those basis changes only change the first two slots of the kernel, leaving the parameter $v$ and the cocycle $2v_\sigma$ unchanged. The count therefore also separates Kummer points across the different polarizations. It does not show that the sign character is constant.
