# The cubic ring conductor and quadratic separation of successive prime supports

**Theorem (proved).** Assume the [three-rotation case](R2119-three-binary-rotations-and-a-marked-frobenius-field-criterion-for-infinite-rank.md), so that $B=\mathbf Q(E[2])$ is an $S_3$-extension with imaginary quadratic field $K$ of odd discriminant $-d$. Put $\theta=\operatorname{Art}_{B/K}$, a cubic character after identifying its image with the cube roots of unity. Define $m$ to be the **odd part** of its ring class conductor: at each odd $l$, $v_l(m)$ is the smallest $e\ge0$ for which $\theta_l$ kills the units of $\mathbf Z_l+l^e\mathcal O_{K,l}$. This exists because $\theta$ is trivial on rational local units by conjugation and odd order. Omit also the primes dividing $m$.

For every admissible $q$ write $\operatorname{End}(E_q)=\mathbf Z+f_q\mathcal O_K$ and $\pi_q$ for Frobenius. Then
$$
       m/p^{v_p(m)}\mid f_q,\qquad
          \pi_q\in\mathbf Z+m\mathcal O_K,\qquad
           4q=a_q^2+d m^2 b^2,\quad b\ne0.                        \tag{1}
$$
If $\pi_q$ does not act trivially on the binary torsion, then $2$ is inert in $K$, $f_q$ is odd and $\theta$ ramifies at two. In particular if $2$ splits or $\theta$ is unramified at two, every admissible prime splits completely in $B$.

Take a lift in the marked disc at $q$ of conductor $q^a f_q$ with $a>0$ whose rational closed orbit is not reversal-stable. If that orbit meets either $P$ or $wP$ at a **different** remaining prime $r$ split in $K$, then
$$
 f_r=q^a f_q,\qquad 4r=a_r^2+d m^2 q^{2a}c^2,\quad c\ne0.           \tag{2}
$$
In particular $r\ge d m^2 q^{2a}/4$, and $r$ is a square modulo $m q^{2a}$, indeed modulo $m^2q^{2a}$. Thus one orbit detects at most one positive-depth split prime outside the fixed exclusions, and at all other split primes it meets only the canonical lift.

## 1. The unavoidable conductor

Let a non-reversal-stable CM orbit of field $K$ have order $\mathcal O$ of conductor $f$. Transport to the principal lattice. For each odd $l\ne p$ we claim $\theta_l(\mathcal O_l^\times)=1$. Otherwise, these order units, which preserve both CM markings and the underlying curve, would act through the full $A_3$ on $E[2]$. Choose a conjugate-linear reversing element at $p$ by the [local conjugator identity](R2119-complex-conjugation-and-simultaneous-reversal-on-all-oriented-cm-orbits.md). Choose a unit at two so the CM binary action is odd: bar already suffices for odd order discriminant, and for even discriminant use a nonidentity unit modulo two. The actual binary action is also odd since the element is conjugate-linear over $K$. The discrepancy is even, so it can be corrected by the independent component at $l$. This would identify the orbit with its reverse, a contradiction. This argument uses the simultaneous reciprocity description in [the remaining orbit test](R2119-the-remaining-binary-orbits-and-the-unique-possible-cm-field.md).

The same reasoning applies at $p$ to the order units **commuting with $T$**. If $p\nmid f$ and $p\mid m$, the CM algebra cannot commute with $T$ since otherwise the full order units at $p$ would be available for adjustment. Also $v_p(m)\le1$ since $p>37$ and principal units are pro-$p$. At a reduction $E_q$ of this field, its Frobenius at a split prime belongs both to the order and, on $p$-torsion, to the prescribed Cartan. When $p\nmid f_q$ and the two algebras differ, their intersection modulo $p$ is scalar, since a nonscalar element of either quadratic field generates it. Hence $\pi_q\in\mathbf Z+p\mathcal O_K$ in the missing case as well. If the CM algebra is split the same scalar intersection argument works with the Cartan; in the present argument the level is unramified in $K$.

For admissible $q$, choose any successful positive depth in the three-rotation test. Its conductor is $f=q^a f_q$, with $q\nmid m$. The level algebras and the actual marking are identified by specialization, so the preceding argument gives (1) by the norm formula. In particular no loss of a factor $p$ is needed in the size bound.

## 2. Binary splitting

At a split prime of $K$ the actual binary Frobenius is even. A nonidentity even action has order three. It belongs to the units of $\operatorname{End}(E_q)/2$ and these have no order three unless the algebra is $\mathbf F_4$. This requires $2$ inert and $f_q$ odd. If $\theta$ were unramified at two, then on the lifted principal lattice one could adjust the CM binary action by **all** the order units modulo two without changing the actual binary action or the $p$-marking. These units act as $A_3$. Again the two odd actions could be matched, contrary to the defining orbit distinction.

## 3. A second intersection

At another split prime $r$ any meeting is ordinary, and the same orbit distinction makes $r$ admissible by the marked ascent argument. Its local depth $b'\ge0$ satisfies
$$
                        r^{b'} f_r=q^a f_q.
$$
In particular $q^a\mid f_r$. Already $4r\ge d f_r^2\ge d q^{2a}$ by the norm formula, so $r>q$ for the retained primes. But $f_q\le2\sqrt{q/d}<q$. Thus $r$ cannot divide $q^a f_q$ and $b'=0$. This proves the conductor equality in (2). By (1) at $r$ and the divisibility $q^a\mid f_r$ the Frobenius there belongs to the order of conductor $m q^a$ since $q\nmid m$. This gives (2) including its congruence, as the modulus is odd. The word canonical refers to the whole marked lift at that prime and does not require $E$ itself to be CM.
