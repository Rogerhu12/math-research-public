# Short correspondences for a bounded Artin quotient

**Theorem (proved).** Use the marking, type $\tau$, point, chart, group $G$ and first-frequency projector $u$ of [the short correspondence theorem](R2119-a-short-integral-correspondence-for-many-matched-regular-types-at-a-composite-level.md). Let $H\subseteq G$ contain the actual marking image and let $e\in\mathbf Q[H]$ be a central orthogonal idempotent. Assume that the action of the actual Galois group by left multiplication on $e\mathbf Q[H]$ factors through a Galois extension $B/\mathbf Q$ of degree $\le b$. Write $U$ for this rational representation of $\operatorname{Gal}(B/\mathbf Q)$. Suppose
$$
                 \operatorname{tr}_\tau(u e)\ge\kappa>0.
$$
For at least $t$ distinct complex systems of the prescribed type, assume
$$
       \operatorname{Hom}_{\operatorname{Gal}(B/\mathbf Q)}
                      (U,A_f(B)\otimes_{\mathbf Z}\mathbf Q)=0.       \tag{1}
$$
Then
$$
        \log^+|J|\ll_{b,\epsilon} n\left(n^{1+\epsilon}/t
                              +\log(2n/\kappa)\right).              \tag{2}
$$

**Proof.** We specify the changes to §§1–3 of the cited proof. Mark a system good by (1), a property invariant under coefficient conjugation since it is defined on the rational isogeny class. Use the same orbit projector and separating Hecke combination $V$. In particular $V$ kills all bad systems and all cusp terms, by the cuspidal finite factor, and it is nonzero on a good system of the original type. Its logarithmic norm is $O((s/t)\log(2n))$ with $s\ll_\epsilon n^{1+\epsilon}$ as there.

Take the integral group-algebra element $|H|e=\sum_h c_h h$. Indeed the irreducible character formula for a central idempotent gives algebraic-integer coefficients after multiplication by $|H|$, hence integers by rationality. Also $|c_h|\le |H|$ by the regular representation and orthogonal projection. Use
$$
                     D=\sum_h c_h [Ph-Ch]
$$
where $C$ is the cusp and $P$ the original marking. Sending an element of the left ideal $|H|e\mathbf Z[H]$ to its corresponding combination after applying $V$ gives a Galois-equivariant map, since right marking translation is rational, Galois acts on the initial marking by the actual image on the left of the index $h$, and $V$ annihilates the cusp terms. Each difference has degree zero on every component. In particular $VD$ is defined over $B$, and the map after rationalization is zero by (1) and the rational isogeny decomposition on the good spectrum. Thus $VD$ is torsion.

Let $l>b+2$ be a prime not dividing $n$, of size $O_b(n)$ by Bertrand's postulate. Put $m=b!$, $S_0=2,S_1=T_l$, $S_{j+2}=T_l S_{j+1}-l S_j$. Now
$$
                   W=(S_m-1-l^m)V,\qquad WD=0 .
$$
Indeed the residue degree divides $m$ and reduction on torsion is injective by the formal group since ramification is at most $b<l-1$. On the good reduction of the selected factors, Eichler–Shimura gives $T_l=F_l+l F_l^{-1}$ as endomorphisms up to isogeny, where $l F_l^{-1}$ is Verschiebung. Thus $S_m=F_l^m+(l F_l^{-1})^m$ there. The equality for the composed integral endomorphisms after $V$ holds integrally by torsion-freeness of endomorphism groups. Equivalently the composition $(S_m-1-l^m)V$ reduces to $(1-(lF_l^{-1})^m)(F_l^m-1)V$. This kills the reduction of $D$. No selected eigenvalue is lost since $2l^{m/2}<1+l^m$.

The cost in logarithmic norm is $O_b(\log(2n))$. The sum of the absolute coefficients of $|H|e$ is at most $|G|^2$, polynomial in $n$. In the disk argument of §3 the path integral is now averaged with this element. Project the translated normalized differential by $e u$; its first coefficient is $\operatorname{tr}_\tau(u e)$, since $u$ has rank one. Applying the averaging operator once more just multiplies by $|H|$. All lower bounds for nonzero periods and all polynomial upper bounds on the boundary circle in that argument are unchanged up to absolute polynomial factors. This gives (2).

## Application to the actual nonabelian ternary constituent

In the hypotheses of [the ternary integrality theorem](R2119-integrality-from-the-actual-ternary-artin-quotient.md),
$$
                            h(J)\ll_\epsilon p^{2+\epsilon}
$$
for sufficiently large $p$ in terms of the fixed saving $\delta$. Indeed use $n=3p$, $H=S_4\times N_p$, and the product of the central idempotent of the two-dimensional ternary type with the trivial idempotent on the nonsplit normalizer. The resulting $U$ is a sum of copies of the actual standard representation with $B=\mathbf Q(\sqrt{-3},\sqrt[3]{J})$. At the actual complex cusp take an even principal pair of order $(p-1)/2$ with squared first-frequency overlap $\gg1/p$, by [R1947 §1](R1947-short-integral-hecke-operators-and-near-linear-original-height.md). The entire ternary type contributes trace one on its frequency line. The [prescribed first moment](R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type.md) supplies a non-CM form at this pair and [the ordinary prime argument](R2119-an-ordinary-prime-for-the-actual-artin-rank-zero-implication-at-overlapping-level.md) gives (1). Use $t=1$ and the integrality of $J$. If $t$ matching systems are available at that same type, the sharper bound is $O_\epsilon(p^{2+\epsilon}/t+p\log(2p))$.
