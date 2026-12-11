# Unconditional rank on the split binary quotient for real twists by squarefree products

Let $p>67$, $p\equiv2\bmod3$ and $p$ inert in $K=\mathbf Q(\Pi)$ with $\Pi^2=-2$. Write $p+1=2^aN$ with $N$ odd, $E=\mathbf Q(\zeta_{p+1})^+$. Use the binary curve $Y$, the involution $w=w_2$ and the quotient $\pi:Y\to Z=Y/w$ of [the sign comparison](R2119-opposite-steinberg-signs-and-the-ramification-module-at-two.md). Define over $\mathbf Q$
$$
                A=J_Y/(J_{\rm old,2}+\pi^*J_Z)
$$
using the sum of the connected abelian subvarieties. Let $\chi$ be a primitive character of the odd part of the projective Cartan at $p$, read as a ray character of $K$ modulo $p$. It has order $N>1$. Let $\mathfrak m$ be its induced dyadic system of good Hecke operators. The condition $\chi(\mathfrak l)\ne1$ for a split prime is independent of conjugation and of the primitive choice.

**Theorem.** Let $L$ be positive squarefree, prime to $2p$, satisfying
$$
           L\equiv3\bmod8,\qquad
           \ell\mid L\ \Longrightarrow\
           \ell=\mathfrak l\bar{\mathfrak l}\text{ in }K,\qquad
                       \chi(\mathfrak l)\ne 1\quad(\ell\mid L).
$$
There is an explicit point of the twist by $\mathbf Q(\sqrt{2L})$ such that its good Hecke span on the localized free Mordell–Weil group has nonzero reduction modulo two at $\mathfrak m$. In particular
$$
             \operatorname{rank}_{\mathbf Z} A^{(2L)}(\mathbf Q)
                               \ \ge\ [E:\mathbf Q]=\varphi(p+1)/2 .     \tag{1}
$$
Some split $2$-new fundamental orbit lifting this system has nonzero projection of the point. For $L$ prime the density of allowed primes is $(1-1/N)/4$. Products with arbitrarily many factors are allowed.

There is no slope or Eisenstein congruence hypothesis on an individual eigenform. The point is simultaneous on the indicated integral quotient. The orbit in the conclusion need not be prescribed in advance.

## 1. A nonzero integral slope on the entire component

Write $P_\infty$ for the rational CM point of discriminant $-8$, with endomorphism $\alpha$ acting on differentials by $\Pi$, binary line $\ker\alpha$ and canonical rotation marking at $p$. Use the map
$$
                      B_0(P)=[P-P_\infty]\quad\text{in }A .
$$
It satisfies $B_0(wP)=-B_0(P)$ identically since $P_\infty$ is fixed and the sum upstairs is a pullback. The new part with $w=-1$ has split toric reduction at two by the Steinberg sign, so $A$ has a split torus uniformization with constant period lattice. These properties pass through isogenies since the torus and lattice actions are already trivial on their rational spaces. Write $\mathcal X$ for its integral cocharacter lattice.

Consider the special marking $e_\infty$ given by the involution $\Pi_F$ on $C:y^2+y=x^3$ over $\mathbf F_2$. Use the coarse annulus of [the common slope calculation](R2119-a-common-slope-for-the-ramification-orbit-and-the-second-quadratic-cm-lift.md), §§1–2. That geometric construction precedes passage to any eigenform. There $U=2$ is $P_\infty$ and $U=-2$ is a different ramification point $P_*$ with reflection marking. The integral slope of $B_0$ in $U$ is a vector $h\in\mathcal X$ and the fine slope at $e_\infty$ is $2h$. The torus lift normalized at $U=2$ has value $(-1)^h$ at $U=-2$. Indeed the same coordinatewise calculation applies since $B_0$ is anti-invariant and the normalized lift has product one with its transform under $U\mapsto4/U$. The regular unit has equal values at $2,-2$ by the square and modulo-four comparison there.

We claim $h$ has nonzero image in the $\mathfrak m$-summand of $\mathcal X/2$ after unramified extension of coefficients. First take $J_Y/\pi^*J_Z$. Its two-torsion contains the even-subset ramification module $D$ by §2 of [the total slope calculation](R2119-a-total-slope-bound-for-all-embeddings-over-a-fixed-fundamental-type.md). The difference $[P_*-P_\infty]$ maps there from the pair of these points. In the nontrivial odd character space of the reflection orbit the rational point contributes zero and the delta function at $P_*$ has nonzero projection. Explicitly the orbit is the projective torus modulo its involution. Projection to the odd character on its regular permutation module gives a unit multiple of a basis vector on the remaining cyclic group of order $2^{a-1}$. Neither the even-sum constraint nor quotienting by the constant function changes this component. By §3 of the sign comparison this belongs to the system $\mathfrak m$.

Pass now to $A$. The connected kernel is the image of the old subvariety at two and its localized Tate module vanishes by [multiplicity one](R2119-multiplicity-one-at-the-dyadic-ramified-cm-system-with-binary-level.md), §1. Thus the difference remains nonzero in $A[2]_{\mathfrak m}$. Its toric expression $(-1)^h$ proves the claim by Hecke equivariance of split uniformization.

## 2. The half-sum at a product of primes

At each $\ell\mid L$ choose an eigenbasis of $\alpha$ on the CM source's $\ell$-torsion. Use only the lines of nonzero finite slope $v_\ell$ in that basis. For a tuple $\mathcal D$ of such lines let $P_{\mathcal D}$ be the marked quotient by their direct sum, transporting both labels. Put
$$
     X_L=\sum_{\mathcal D\,:\,\prod_{\ell\mid L}(\frac{v_\ell}\ell)=1}
                                                    B_0(P_{\mathcal D}).
$$
On $G_K$ the sign of the partition transforms by the product of the Legendre characters of the determinants. It is the restriction of the character of $\mathbf Q(\sqrt{-L})$ since $L\equiv3\bmod4$. Complex conjugation preserves every local sign by the antidiagonal determinant computation of [the prime twist calculation](R2119-a-positive-density-family-of-real-quadratic-twists-from-one-binary-slope.md), §1. The character on $G_{\mathbf Q}$ is therefore that of $\mathbf Q(\sqrt{2L})$. Acting simultaneously by $\alpha$ negates every slope and exchanges the halves, since the product of the symbols of $-1$ is $-1$. This operation induces $w$ on the quotients by the same commuting isogeny square as for one prime. The point $X_L$ is therefore anti-invariant and gives a rational point of the stated twist.

Let $M(e_{\mathcal D})$ be the fine slope vector at the special marking obtained by this quotient, choosing one good special identification at two throughout. The two members of each pair $\mathcal D,\alpha\mathcal D$ have equal slopes since they are related by Frobenius and the torus is split. We have the exact identity
$$
           \sum_{\mathcal D}M(e_{\mathcal D})
                       =\prod_{\ell\mid L}(T_\ell-2)\,2h .               \tag{2}
$$
Indeed without omitting any lines the sum is the product of the Hecke operators on the initial slope. This follows by the slope identity on differences of points, since the odd isogenies preserve the fine parameter up to a unit and commute with the binary correspondence. For any subset of the primes at which one requires one of the two eigenlines, apply those isogenies first. They are given by generators of the split principal primes of $K$ and return the same marked CM vertex. At all remaining primes they permute the full line sets, since the degrees are coprime. Thus the subset contributes a factor two per such prime times the unrestricted sum for the others. Inclusion-exclusion proves (2).

## 3. A valuation surviving reduction modulo two

Each summand may be evaluated over an unramified enlargement of a common local field of good models. Its toric valuation differs from $M(e_{\mathcal D})/2$ by an integral cocharacter up to periods. Indeed the original kernel has parameter valuation $1/2$ and the odd isogenies preserve it. The fine annuli and lifts are defined over unramified fields as in §1 of the total slope calculation, so the additive valuation constant is integral. The reference contributes an integral value as well.

At the ramified dyadic place of $\mathbf Q(\sqrt{2L})$, twice the valuation of a torus lift modulo $2\mathcal X$ is a well-defined homomorphism $\partial$ on local points. Lifts exist by constancy of the period lattice, and periods have integral valuations. The map is Hecke equivariant and kills twice any point since the value group is $\tfrac12\mathbf Z$. Summing over one of the two halves in (2) gives
$$
                       \partial(X_L)=\prod_{\ell\mid L}(T_\ell-2)\,h
                                                  \pmod{2\mathcal X}.
$$
At $\mathfrak m$ each factor acts invertibly, since its residue eigenvalue is $\chi(\mathfrak l)+\chi(\mathfrak l)^{-1}\ne0$ in characteristic two. Thus the displayed image is nonzero there. There is no rational two-primary torsion at this system on the twist. Indeed the two nontrivial inertia characters at $p$ exclude invariants, and twisting is invisible on two-torsion. Odd-order torsion maps to zero. Consequently the image witnesses a nonzero reduction on the free part.

Finally every characteristic-zero summand here lifting $\mathfrak m$ has the primitive nonsplit type at $p$ by §3 of the sign comparison. The odd part has exact order $N$ and the normalizer invariance forces value $-1$ on the unique torus involution, giving the full two-part. Its coefficient field contains $E$ by the inertial traces. At least one such summand has nonzero rational projection of $X_L$, and the field action gives (1). The asserted prime density is the Chebotarev calculation of §3 of the prime twist calculation. Arbitrary odd numbers of factors can be taken from that positive-density set, and one can also insert split primes $1\bmod8$ with nontrivial ray value by the same disjointness argument.
