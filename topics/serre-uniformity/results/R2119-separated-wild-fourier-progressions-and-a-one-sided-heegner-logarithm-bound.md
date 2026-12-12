# Separated Fourier progressions for a single Heegner comparison

Take $k=2n$ in [the fourth-power theorem](R2119-a-quartic-class-number-range-for-the-diagonal-at-twice-the-attained-depth.md), put $M=p^n$, $L=M^2$, and use its projective groups $T,U$ and quotient $Y$. Denote $T U$ by $B$. Fix a character $\theta$ of the actual cyclic quotient $M'/K$ with full wild order $p^{2n-1}$ and a nonzero CM projection at a joint Hecke embedding on a simple factor $A_g$. Such a pair exists unconditionally in the indicated class number range of that theorem. Use a $c$-fixed reference seed and its rotation packet $Z$ on this factor, where $c$ is complex conjugation, as in [the paired logarithm construction](R2119-simple-cusp-zeros-for-actual-full-markings-including-small-inertia-and-inner-twists.md). The comparison seed is fixed independently of the moving frame. Opposite Fourier sums of its scalar logarithms at a finite place will be denoted $B_+(Z),B_-(Z)$, using the same weights as for the corresponding actual packet.

**Theorem (proved).** This system has exact new level $p^{4n}$. The actual projective frame satisfies a paired logarithm equation nonconstant on every disk of each geometric component. At any specified cusp one may choose a joint conjugate of the system so the two angular differentials have Fourier indices restricted respectively to $1,-1\bmod M$, and the first has nonzero linear primitive coefficient. Thus the equation has a simple zero there. At an actual true pole $q$, in this joint embedding and sign convention,
$$
     v_q(B_-(Z))-v_q(B_+(Z))
                 \ \ge\ (M-2)\frac{-v_q(j(E))}{M^2}.                 \tag{1}
$$
Here $v_q(q)=1$. Both individual logarithms are nonzero. In particular the tested difference is strictly positive. The estimate includes $q=2M-1$ and order of pole $M$. No determinant of two possibly cancelling leading logarithms occurs on the left.

## 1. Forcing the precise local representation

On the two-component projective frame curve take the pullback $v$ of the eigendifferential under the detecting rational Hecke map through $Y$. Use the convention $(h v)(y)=v(yh)$ for pullbacks, with the differential of translation understood. It is fixed by $U$. Fix the CM frame identifying the CM torus with $T$. Inertia on the CM lattice at $p$ gives the full projective units, modulo the global units preserving the point. Here the prime-to-$p$ CM conductor is allowed to be the pole product $C$ in the fourth-power theorem. At $p$ the local order is maximal and the action is still the projective unit action by CM reciprocity. On $M'$ it is exactly the projection modulo $T[b]$ by the doubled character. Thus one may inflate the indicated weight to a character $\lambda$ of $T$, primitive at the last step, and extend it trivially on $U$ to $\widetilde\lambda$ on $B$.

As in the inertia argument of the paired logarithm theorem, nonzero CM projection implies that $v$ has a nonzero projection to the corresponding $T$-weight. Indeed sum first on the inertia subgroup of the ring class group and then over its cosets. A zero Fourier differential would give a zero sum of the maps at the selected coefficient embedding modulo constant cusp corrections, by the rational Hom injection proved there. The global units cause only a repetition of the inertia sum. Since $T$ normalizes $U$, this gives a nonzero $\widetilde\lambda$-line on principal-kernel invariants.

Apply [the matched character theorem, §§2–4](R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit.md). More explicitly the local infinite representation contains the extended inducing character on the inverse image of $B$ times the center, with scalar action trivial. Frobenius reciprocity gives a nonzero map from its irreducible compact induction, hence an isomorphism. This gives exact conductor exponent $4n$. Its principal-kernel invariants are the single monomial representation
$$
                 V=\operatorname{Ind}_B^{\operatorname{PGL}_2(\mathbf Z/L)}
                                            \widetilde\lambda.
$$
The eigenlines for $\widetilde\lambda$ and its inverse are distinct and are interchanged by the projective action $w$ of $c$, which lies in the reversing coset of $B$. Here $w^2=1$.

## 2. The actual packet

Let $\alpha$ be the actual frame in the lifted Cartan coordinates and let $r$ generate $T$. Let $\sigma$ be the corresponding generator of $M'/K$. For $h\in T$ use the sum of the two maps from $yr^ih$ and $yr^iwh$ to $A_g$ as $P_i(y)$, based using cusp divisors in rational coefficients. At $y=\alpha$ these maps give a rotation packet for the full diagonal action, with $c$-fixed seed. In detail $U$ is killed on both maps because all the intervening operators normalize it. The actual diagonal image contains a generator: its residual image is full by the full mod-$p$ normalizer, and its image contains the full wild part by the inertia comparison. The packet can therefore be indexed by all $|T|$ rotations, with $\theta$ inflated. The $\theta$ sums of this packet descend to the character field by invariance under the kernel. On $Z$ use the same length, repeating as necessary.

The two Fourier differentials are $e_\pm(1+w)hv$ where $e_\pm$ sum the powers of $r$ weighted by $\theta(\sigma)^{\pm i}$. Choose $h$ so they are nonzero. Indeed one projection of $v$ is nonzero, and under translation the two possible contributions to that projection vary by opposite characters. They cannot cancel for every $h$. Write the resulting vectors as $\Omega_\pm$. They are interchanged by $w$. The one-dimensional point spaces of the fourth-power theorem give the actual equation
$$
                 B_+(P(y)) B_-(Z)-B_-(P(y)) B_+(Z)=0               \tag{2}
$$
at $y=\alpha$: the proportionality scalar of the projected points is the same in both directions by applying $c$ on the points alone. The fixed two logarithms are algebraically linearly independent by [the scalar injection on the opposite spaces](R2119-all-actual-nonquadratic-weights-and-every-logarithm-in-the-cubic-range.md). On the two-component union each differential is a rotation eigenvector, hence nonzero on both components since $r$ exchanges them. On each component they have distinct $r^2$ weights. Thus the differential of (2) is nonzero on each component, giving diskwise nonconstancy. Cusp values of the primitives are zero by Manin–Drinfeld.

## 3. Both coefficient normalizations at one cusp

Fix a full-level Tate cusp parameter $x$ with underlying Tate parameter $x^L$. Use the basis and the split diagonal fixed vector $v_0$ of [the rational detection theorem, §§1 and 3](R2119-every-matched-wild-type-detects-a-true-pole-on-the-original-rational-quotient.md). Its expansion is $\sum_{j\ge1} a_j(g)x^{j-1}dx$, with $a_1=1$. For the upper translations let $E_s$ project to additive digit $s$ measured by the action on $x$. Thus $E_s v_0$ keeps exactly the terms of index $s\bmod L$.

In the monomial basis of $V$ every coordinate vector has additive support exactly one progression of units modulo $M$. More precisely the upper translations have orbits of size $M$ on the basis lines and the orbit of each line spans those $M$ digits over a fixed residue modulo $M$. Different orbits give different residues by multiplicity one. The two lines here have opposite residues, by their inverse characters on the upper translations of depth $n$. Choose a joint coefficient conjugate so the positive residue is one, keeping the measuring root fixed as in §3 of the matched character theorem. This is possible by primitivity and the Chinese remainder theorem.

We need the **same** scaling on the two vectors. In the basis $E_s v_0$ each has coefficients on its support equal up to roots of unity, and the two scales also differ by a root of unity. For detail, the split diagonal group permutes the $E_s v_0$ transitively and exactly. Upper translations act on them by roots of unity. Within a single monomial line the subgroup of split diagonal matrices congruent to one modulo $M$ preserves that line by the principal-kernel weight description, acting by roots of unity and permuting its digits transitively. To compare two monomial lines, first match progressions by a split diagonal matrix, then match lines within that progression by an upper translation. This product and $w$ take the positive line to the same negative line. Their quotient acts on the original line by a root of unity, since the group is finite. This proves the common scaling assertion.

After dividing by a single constant the expansions therefore have the form
$$
 \Omega_\pm=\sum_{j\equiv\pm1\bmod M,\ j\ge1}
                   u_{\pm,j} a_j(g) x^{j-1}dx,\qquad u_{\pm,j}\in\mu_\infty.
$$
In particular the linear coefficient of the primitive in (2) is nonzero at this cusp. The choice of joint conjugate may depend on the cusp.

## 4. Valuations

At a true pole $v_q(x)=u=-v_q(j)/M^2\ge1/M$ and $q\ge2M-1$ by the actual Tate congruence. Good reduction and the formal logarithm at this prime-to-level cusp integrate the displayed series with zero constants. Every term of index $j$ has valuation at least $ju-v_q(j)$ after the common scaling. The first term in the positive series has valuation $u$. For $j>1$ in its progression the valuation is strictly greater: if $q\nmid j$ this is immediate, and if $q\mid j$ then $(j-1)/M>v_q(j)$ by $j\ge q^{v_q(j)}$ and $q\ge2M-1$. For the negative series every term has valuation at least $(M-1)u$. Indeed $j\ge M-1$, and for $q\mid j$ we have $j-(M-1)\ge M v_q(j)$, including equality allowed at $j=q=2M-1$. Applying (2) gives (1). The argument does not replace a logarithm of one sign by a congruent value from a different place or embedding.
