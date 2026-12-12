# A quotient at twice the attained depth with fourth-power gonality

Let $E/\mathbf Q$ be non-CM, $p>37$ actual exceptional, $K$ the imaginary Cartan sign field. Suppose the representation normalizes the nonsplit Cartan modulo $p^n$, $n\ge1$. Fix
$$
 n\le k\le 2n,\quad k\ge2,\qquad
 C=\prod_{q:\,v_q(j)<0,\ v_p(-v_q(j))<k}q,\qquad
 b=2^{\mathbf1_{p\equiv3\bmod4}}3^{\mathbf1_{p\equiv2\bmod3}} .
$$
Let $w_K=[\mathcal O_K^\times:\{\pm1\}]$ and put
$$
 m=\frac{(p+1)p^{k-1}}{b},\quad
 t=\frac{b h_K}{w_K}\prod_{q\mid C}(q-\chi_K(q)),\quad
 \Gamma=\frac7{1600}(1-p^{-2})p^{2n+k}.
$$

**Theorem (proved).** There is a dihedral subextension $M'/\mathbf Q$ of the actual projective $p^k$-division field with $[M':K]=m$, totally ramified over $K$ at $p$. There is a connected modular curve $Y/\mathbf Q$ of geometric gonality at least $\Gamma$ with a marked CM point $y$ such that
$$
                     K(y)=H_{Cp^k}\supset M',\qquad [K(y):M']=t,
$$
where the subscript is the ring conductor. The actual marked orbit on the same quotient is abelian over $K$ via the projective diagonal, with no assumption of normalization at depths above $n$.

1. If $12t<\Gamma$ then some actual rotation character of order divisible by $p^{k-1}$ has a nonzero CM projection on a modular factor of $J(Y)$. Its two opposite point eigenspaces over the field of that character have dimension exactly one at the corresponding joint embedding.
2. For $d\mid m$, $p^{k-1}\mid d$, all primitive characters of order $d$ have this property if
$$
                         6\cdot2^{\omega(d)}(m/d)t<\Gamma.            \tag{1}
$$

In particular with all pole orders divisible by $p^{2n}$, including $j\in\mathbf Z$, one can take $k=2n$ and use $h_K=o(p^{4n})$ in the first assertion, or $h_K\le (p^n)^{4-\epsilon}$ for fixed $\epsilon>0$ to prescribe order $m$ at large $p^n$. This gives a fourth power already at $n=1$. The unquotiented full curve would have higher gonality but its actual marking need not rotate abelianly at depth $k$.

## 1. Actual Galois quotient

Use $O=\mathbf Z_{p^2}$ with conjugation $\iota$. In projective matrices modulo $p^k$ set
$$
 T=(O/p^k)^\times/(\mathbf Z/p^k)^\times,\qquad
 U=\{1+p^n z\iota:z\in O/p^{k-n}\}.
$$
Here $O/p^a$ denotes $O/p^aO$. The group $T$ is cyclic of order $(p+1)p^{k-1}$ by the residue field and principal unit logarithm. Since $2n\ge k$, $U$ is an additive subgroup of order $p^{2(k-n)}$, normalized by the full Cartan normalizer. Its elements have determinant one. The actual projective action of $G_K$ lies in $TU$, and the projection $A$ to $T$ is a character inverted by the other coset, by [R2118, the doubled character and its exact conductor](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md). Indeed the diagonal entries multiply since products of the off-diagonal entries vanish. The same calculation puts the outside coset in $T\iota U$.

Take $M'$ cut out by $A$ modulo $T[b]$. On local units at $p$ this quotient is exactly the natural projective map up to the Artin convention and orientation. To see the correction precisely, R2118 gives the Lubin–Tate character times the Teichmüller lift of the residual correction. By [R294, (294.4)–(294.5)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md), the exponent difference in the projective residue group is a multiple of $(p+1)/b$ since $12\mid b(p-1)$. Its Teichmüller lift thus belongs to $T[b]$. The local image is the whole quotient, and the Galois group over $\mathbf Q$ is dihedral since a complex conjugation gives a splitting.

At a potentially good prime away from $p$, projective inertia over $K$ has order dividing $b$ in the image: it has prime-to-$p$ order and reduction to level one gives exactly the restriction of [the common quotient theorem, §1](R2119-gonality-forces-actual-rotation-characters-in-the-ring-class-packet.md). At a pole the diagonal projection of the Tate transvection has exact order $p^{\max(0,k-v_p(-v_q(j)))}$ by R2118. Passing to projective classes does not reduce this order because the leading diagonal coefficient has trace zero and unit residue, and $p>2$. Thus the conductor away from $p$ is the product of the primes of $K$ above $C$, each with exponent one. Transfer in the dihedral group kills rational idèles. These facts give the stated ring class containment. The ring class number formula gives $t$ since $p$ is inert, and the field over $K$ of the unmarked invariant of conductor $C$ is the corresponding ring class field. In particular $5\nmid Cp$ since a pole has $q\equiv\pm1\bmod p$.

## 2. Geometry of the quotient and the two markings

Take the projective frame curve modulo $p^k$ with its two components, as in [the full-marking theorem](R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings.md). Choose $w$ of the form $z\iota$ with $z$ a unit such that $-N(z)$ is nonsquare modulo $p$. This is an involution projectively, normalizes $U$ and exchanges the components. Use the quotient by $U\rtimes\langle w\rangle$ as $Y$. Each geometric component maps onto $Y$ with group $U$. On a component the modular index in $\mathrm{PSL}_2(\mathbf Z)$ is therefore
$$
        \frac{|\mathrm{SL}_2(\mathbf Z/p^k)|}{2|U|}
                =\frac12(1-p^{-2})p^{2n+k}.
$$
Abramovich's [*A linear lower bound on the gonality of modular curves* (1996), Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012) gives the stated lower bound. At five the projective frame components have good reduction. The component group action used for this quotient has order prime to five, giving good reduction of the quotient by the tame smooth-curve quotient description (at a fixed point the stabilizer acts in a local parameter by roots of unity). Descent across the two components at five is unramified.

Take a CM lattice of order $\mathbf Z+C\mathcal O_K$ and a projective $p^k$-frame identifying the local CM units with $T$. Its stabilizer from the CM torus in the level group has scalar reduction modulo $p^k$ since
$$
                       T\cap(U\rtimes\langle w\rangle)=1 .
$$
Indeed $w$ is outside the residual Cartan, and anti-linear and linear matrices have trivial intersection projectively in $U$. The multiplier order away from $p$ is unchanged. CM reciprocity, allowing global units as in the full-marking theorem, now gives exactly $K(y)=H_{Cp^k}$. The same quotient applied to the actual frame kills its $U$ coordinate. This statement only uses the orbit of that frame: a full right action of $T$ on $Y$ is not required. More explicitly, on the intermediate curve modulo $U$ right translations by $T$ are defined over $\mathbf Q$, and images of the actual frame over $K$ are its translates by $A$. One can then apply the projection to $Y$ and trace to the desired character field.

## 3. Nonvanishing and rank

Set $D_y=\operatorname{Tr}_{H_{Cp^k}/M'} y$. Its rotations have disjoint supports by the exact field just calculated. With $\lambda$ a Frobenius lift at five in $M'$, the argument of the full-marking theorem gives
$$
                 (T_5-\lambda-5\lambda^{-1})J(Y)(M')_{\rm tors}=0.
$$
The ramification index there is at most two, the central scalar action is trivial, and the Eichler–Shimura relation applies on the good model. A descending five-isogeny on any parent in $D_y$ produces a child of conductor $5C$ with unique parent recovered by the ascending line and the dual isogeny, including the marking modulo the level group. Thus for any nonzero integral rotation operator $V$ of augmentation zero with $[VD_y]$ torsion the corresponding principal divisor is nonzero and
$$
                         \Gamma\le6t\|V\|_1 .
$$
Use $V=\sigma^{m/p}-1$, with $\sigma$ a generator, to impose full wild order, or the primitive-order operator of the full-marking theorem for (1).

Finally the Jacobian is isogenous over $\mathbf Q$ to products of simple modular factors with trivial central character and level a power of $p$ since the level contains all local scalars. The proof of [the dihedral rank theorem](R2119-rank-one-even-when-the-actual-rotation-field-contains-the-cm-field.md) applies without change to these powers: the only possible quadratic CM self-twist is still unramified outside $p$, hence distinct from $K$. The compact open has full determinant, the point is a CM point on that quotient, and all orders here satisfy $d\nmid4$. This gives exactly the claimed two point-space dimensions, independent of multiplicity on the Jacobian. The corresponding scalar logarithm injectivity on the pair follows from [the two centralizer projections, §2](R2119-all-actual-nonquadratic-weights-and-every-logarithm-in-the-cubic-range.md). Identifying their pullback on the actual moving frame additionally requires checking the angular subspace fixed by $U$.
