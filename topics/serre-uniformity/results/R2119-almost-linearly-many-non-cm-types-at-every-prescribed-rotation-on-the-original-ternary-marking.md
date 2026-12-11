# Almost linearly many distinct finite types at every prescribed rotation on the original ternary marking

**Proved.** Let $p>37$ be exceptional on a non-CM $E/\mathbf Q$, with projective image $N=N_{\rm ns}(p)$, rotations $T$ of order $n=p+1$, projective field $L$ and actual quadratic quotient $K$. Let $J=j(E)$, $M=\mathbf Q(\sqrt{-3})$, $F=M(\sqrt[3]J)$, $\delta$ the sign of the three nonzero points of $E[2]$. Use the full projective $p$-marking, with the three-pairing marking at three as in [the fixed cubic decoration theorem](R2119-a-fixed-cubic-decoration-forces-a-rankin-zero-at-every-rational-point-of-the-nonsplit-normalizer-curve.md). Optionally retain also the binary sign marking at two. Write $e=0,1$ for the absence or presence of this last marking. Let $G=\mathrm{PGL}_2(\mathbf F_p)$.

For **each** prescribed character $\nu$ of $T$, and **each** prescribed nontrivial character $\xi$ of the cyclic cubic subgroup on the ternary marking, at least
$$
                       \gg \frac{p}
                         {2^{\omega(m)}\log(2p)}
                              = p^{1-o(1)},\qquad m=\operatorname{ord}\nu,       \tag{1}
$$
different irreducible complex finite $G$-types have a nonzero actual point component at this joint label (and at the nontrivial binary sign if $e=1$). The bound is for sufficiently large $p$, uniformly in all the data. The same holds with either sign of any prescribed transposition at three in place of $\xi$, or with **any one-dimensional character of $N$** in place of $\nu$ (use $m\le2$ then). One can require that all counted types be regular principal series or cuspidal, attached to non-CM weight-two newforms of trivial nebentype and exact level $9\cdot4^e p^2$. Different embeddings are counted as different complex forms. Indeed one can require their finite inducing parameters at $p$ to have order $\ge p^{1-o(1)}$ as well.

For each such type there is a coefficient embedding of a corresponding newform factor with a nonzero component at the indicated label. Thus, for example, the invariant $N$-line already gives almost linearly many distinct types on the actual ternary point over $F$, twisted by $\delta^e$ on the binary side. This does not assert that any specified newform is among them.

There is no hypothesis on the denominator, on a contact prime, on the ramification of $F$ or on the number of prime divisors of $p+1$. The method uses the absolute gonality of the full marked curve, a uniform torsion exponent for the point differences, and short integral elements in the group ring of a cyclic group. It does not require a nonzero reduction of any specified modular differential.

## 1. Divisors on the full marking

Take the compactified modular curve $X$ of the markings above, allowing all Weil-pairing components. The auxiliary actions are $S_3$ at three (projective level three modulo the normal four group), and $C_2$ at two when used (level two modulo the order-three subgroup). Let
$$
                       \mathcal G=G\times S_3\times C_2^e .
$$
Use left deck actions. Each geometric component is a congruence modular curve with acting component subgroup
$\mathrm{PSL}_2(\mathbf F_p)\times C_3\times C_2^e$
by the Chinese remainder theorem. In particular its index in the modular group is $3\cdot2^e p(p^2-1)/2$. By D. Abramovich, [*A linear lower bound on the gonality of modular curves* (1996), Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012), the gonality of each component is at least $c p^3$ with an absolute $c>0$. A chosen original point $x$ has free deck orbit, since the only geometric automorphisms of its underlying elliptic curve are the two signs, already removed. Let $z$ generate the cubic subgroup and $b$ the binary involution if present. Write $\mathscr J$ for the product of the Jacobians of the components, with its natural rational descent, and $\mathscr A=(1-z)\mathscr J$.

We need the bound
$$
         \mathscr A\big(LF\,\mathbf Q(\sqrt{J-1728})\big)_{\rm tors}
                           \text{ has exponent dividing }54 .       \tag{2}
$$
The argument of the fixed cubic decoration theorem works before taking invariants at $p$. Here are the details of that extension. At three all the types in the image of $1-z$ are the unique two-dimensional standard representation on the three pairings. Indeed the two one-dimensional representations kill this image, and the remaining representation of $S_3$ is the indicated one. As a representation at level three this is the finite cuspidal type: the unipotent subgroup of order three has no fixed vector. Consequently the local Weil–Deligne parameters are the tame conductor-two supercuspidal parameters with inertia eigenvalues $i,-i$, as in the cited calculation. Extra deck multiplicities and changing the levels at two and $p$ do not affect this assertion: the Jacobian decomposition on full projective markings has the newform Galois representation on the arithmetic factor and the fixed finite types on the deck factors. Equivalently use all translates of the cyclic quotient at each place, together with the usual oldvectors at smaller conductor. A quadratic change of Weil-pairing component at three only exchanges the two inertia characters.

Thus $\mathscr A$ acquires good reduction after a tame extension of ramification index four by the Néron–Ogg–Shafarevich criterion, and a square of a tame generator acts on the good special fibre as $[-1]$, by faithfulness on any prime-to-three Tate module. At three $L$ has inertia dividing six with tame part at most two: $J$ is integral there, and projective inertia comes from the special-fibre elliptic automorphisms modulo sign, a subgroup of $S_3$. In $F$ inertia also divides six and the binary sign adds at most a quadratic. In the compositum the tame inertia order still divides two since a tame generator has 2-part of order at most two in each factor. The wild inertia in the compositum has order at most nine. After adjoining the good-reduction extension the absolute ramification index is thus at most **36**, not necessarily twelve. Some inertia element fixing the point field acts as $[-1]$ on the good fibre. Therefore twice any rational torsion point over that field lies in the formal group. The valuation needed for the logarithm at three is strictly greater than $1/2$. For formal coordinates of minimum valuation $v>0$, multiplication by three gives valuation at least $\min(1+v,3v)$ since the quadratic terms are divisible by three. Starting at $1/36$, three multiplications suffice, giving an absolute exponent dividing $54$.


## 2. A lower bound on the size of integral relations

For any deck polynomial $u$ in the integral group ring lying in the ideal generated by $1-z$, the divisor $u[x]$ has degree zero on each component and its class belongs to $\mathscr A$. Indeed $z$ fixes a cusp on every component: the cusp generator in the modular group has independent orders $p,3,2^e$ on the three geometric markings. Subtract such a cusp before applying $1-z$. The image is stable under all the deck actions.

Apply the ordinary Hecke correspondence $T_5$, transporting all the markings by the quotient isogeny. This is defined over $\mathbf Q$ on the union of components, commutes with the deck actions, and preserves $\mathscr A$. The six quotients of $E$ have pairwise distinct $j$-invariants. Otherwise two degree-five maps to the same target would be equal up to sign, since the geometric Hom group has rank one. They too have only scalar automorphisms. Therefore
$$
                   u\longmapsto T_5 u[x]
$$
is injective as a map from the **formal group ring** to divisors, with sum of absolute coefficients $6\|u\|_1$. In contrast the induced map into the rationalized Mordell–Weil group need not be injective. If $u\ne0$ is in its kernel, the class is torsion over the field of (2), even though its individual points of support can require a larger field. Hence $54 T_5 u[x]$ is principal on every component, with nonzero divisor on at least one. Gonality gives
$$
                           324\|u\|_1\ \ge\ c p^3.                    \tag{3}
$$
The same construction without $T_5$ has the same consequence.

## 3. Short selectors and their rational supports

For the rotation version, take a generator $t$ of $T$, write $H=\ker\nu$, and use
$$
          a=\left(\sum_{h\in H}h\right)
                \prod_{\ell\mid m,\ \ell\ {\rm prime}}(1-t^{m/\ell}).
$$
Its Fourier support consists of exactly the characters of order $m$. Its norm is at most $(n/m)2^{\omega(m)}$. In the one-dimensional $N$ version replace it by the sum over $N$ weighted by the prescribed sign, of norm $2n$.

Multiply by $2-z-z^{-1}$ and by $(1-b)^e$ (omit when $e=0$). For a requested eigenvalue $\epsilon$ of a transposition $s$, multiply also by $1+\epsilon s$. For a cubic label and $3\mid m$, use instead the additional factor
$$
              1+t^{m/3} z^\beta+(t^{m/3} z^\beta)^2 ,
              \qquad \nu(t^{m/3})\xi(z)^\beta=1,\quad \beta=\pm1.
$$
For a cubic label with $3\nmid m$ or with a one-dimensional $N$ label no extra factor is needed. All factors used together commute. Call the polynomial $A$. Its support in the specified character groups is exactly the rational conjugacy orbit $\mathcal O$ of the requested joint label. Indeed the extra condition at three, when needed, matches the reductions of cyclotomic exponents modulo three. The transposition projection is within the standard $S_3$ summand, since $2-z-z^{-1}$ is three times the central projector onto that summand. Thus $|\mathcal O|\le 2\varphi(m)$ and
$$
                      \|A\|_1\le C(n/m)2^{\omega(m)}
$$
with an absolute $C$, also for signs of $N$ with $m=1,2$.

The dimension of the span of all left translates of $A$ in the rational group ring is at least $[G:T]\varphi(m)$ in the rotation case. In each left coset use translations by $T$, which see all $\varphi(m)$ different characters, and then use disjoint supports across cosets. For $N$ the bound $[G:N]$ follows by disjointness alone. Both bounds are $\gg p^2\varphi(m)$. Consequently we can choose
$$
          R=\left\lfloor c_1 p^2\varphi(m)/2^{\omega(m)}\right\rfloor
$$
linearly independent translates, for a sufficiently small absolute $c_1>0$. The $2^R$ subset sums of their images in the rationalized Mordell–Weil group under $u\mapsto T_5 u[x]$ are distinct by (3), since $\varphi(m)\le m$.


## 4. Counting without a height upper bound

Work first with cyclotomic coefficients. For a finite irreducible $\pi$ of $G$ and label $\lambda\in\mathcal O$, denote by $P_{\pi,\lambda}$ the product of the following commuting projectors:

* the central idempotent for $\pi$ in $G$,
* the character idempotent for $T$ (or $N$),
* the central standard idempotent in $S_3$ times the requested character idempotent of $\langle z\rangle$ (or $\langle s\rangle$),
* the nontrivial sign idempotent at two if used.

The left ideal generated by $P_{\pi,\lambda}$ has dimension at most $2\dim\pi$. In the matrix algebra of the corresponding irreducible representation it cuts out a space of rank at most one, and all other blocks are zero. For the rank assertion, restriction to $T$ is multiplicity-free by the finite character table: the principal series gives the regular character there, a cuspidal gives the regular character minus the two inducing characters, and Steinberg and its twist give the regular character less a single character. The one-dimensional cases and the restriction of a sign of $N$ to $T$ are immediate. At three the standard representation has simple spectrum for either of the specified generators.

Call a pair a hit if $T_5P_{\pi,\lambda}[x]$ is nonzero in the rationalized group with cyclotomic coefficients. This is well-defined by the central standard projector. Let $P$ be the sum over all hits, and $k$ their number of distinct $\pi$ for one fixed $\lambda$. The number is independent of the choice within $\mathcal O$, by conjugating **coefficients** of rationalized points. Thus $P$ is rational, with denominator dividing $12|G|\cdot 2n$, by the character formulas and integrality of the character values. It follows that
$$
                  \dim_{\mathbf Q}\mathbf Q[\mathcal G]P
                       \le 4(p+1)\varphi(m) k .                  \tag{4}
$$
Here $A$ acts by a scalar on the range of each individual projector and vanishes off the sum of the projectors (including the nonhits). Hence
$$
                          T_5 g A[x]=T_5 g A P[x]
$$
in the rationalized group for every $g$. The $2^R$ sums considered above must therefore be distinct already as sums of **group-ring elements** $gAP$. In particular no estimate for the heights of coordinates in a Mordell–Weil basis is required.

Every coefficient of such a sum has absolute value at most $R\|A\|_1$, since $P$ is an orthogonal projection in the regular representation with its usual inner product. In a rational vector space of dimension $D$ inside a coordinate space some $D$ coordinate functions separate its points. For the space in (4) each of those coordinates on our sums has only $p^{O(1)}$ choices by the common denominator and the preceding bound. Consequently
$$
                 R\log 2\le O\big(p\varphi(m) k\log(2p)\big).
$$
This proves (1) at the level of finite types. This argument allows arbitrary entanglement of the arithmetic images: it never used surjectivity onto the product of the projective and auxiliary Galois groups.

## 5. Exact level and exclusion of CM

Discard the bounded number of one-dimensional and Steinberg types at $p$. The remaining principal series and cuspidal types have exact conductor exponent two, since their finite inducing character is regular and the central character is trivial. Likewise the finite sign at two is cuspidal for $\mathrm{GL}_2(\mathbf F_2)$, and the ternary type has already been discussed. The standard newform decomposition on full level with scalars divided out gives the asserted level and trivial central character. More explicitly the finite compact subgroups are the kernels of the projective reduction maps, with the indicated further invariant spaces at two and three. Their scalar units force trivial central character over $\mathbf Q$. The standard type classification at conductor at most two gives at a regular prime the principal series induced from inverse conductor-one characters or the unramified-quadratic depth-zero induction with regular residual character. At three only the latter contributes, and likewise at two in the sign case. This is the usual local newvector and depth-zero description, as in the fixed cubic decoration theorem. A nonzero Hecke component of a point projects nontrivially to at least one coefficient embedding in the corresponding newform decomposition up to isogeny.

If a contributing newform has CM by $k$, the conductor-discriminant formula gives $|D_k|\mid 9\cdot4^e p^2$. The prime two cannot ramify in $k$: an exponent two in the discriminant would force the inducing character to be unramified there, whereas its restriction to scalar units must be the ramified quadratic character, by trivial central character. Larger exponents are impossible. If $p$ ramifies in $k$, the local inducing character has conductor one with restriction to units the ramified quadratic, hence residual order two (the residue fields agree). The induced parameter has inertia of order at most four: wild inertia acts trivially, and the index-two inertia subgroup acts by a quadratic character. These cases account for only a bounded number of finite types at $p$. Otherwise $k$ can only be $\mathbf Q(\sqrt{-3})$, and $5$ is inert in it. But then the $T_5$ eigenvalue is zero, excluded by our definition of hit. All the retained hits therefore have non-CM witnesses.

Finally for $Y\ge1$, at most $Y(\tau(p-1)+\tau(p+1))$ regular types have inducing parameters of order at most $Y$, by the two cyclic parameter groups. Taking $Y$ to be a sufficiently small absolute multiple of the right hand side of (1) divided by this divisor-function sum proves the last assertion using the elementary subpower bounds for $\tau$ and $2^\omega$.

The gain is multiplicity of different finite types for each actual label. A nonvanishing theorem for one independently chosen form does not contradict it. A contradiction by counting would follow, for instance, from a power saving for the number of types able to support the specified actual point components.
