# A nonzero first variation form in every characteristic above 37

**Theorem (proved).** For every prime $p>37$ let $a=4$, $b=p-3$. The coefficient
$$
            \Psi_a=G_a\frac{\mathcal D G_b}{b}
                           -G_b\frac{\mathcal D G_a}{a}
$$
of [the first deformation calculation](R2119-the-full-twisted-period-spectrum-on-the-first-supersingular-deformation.md) is a nonzero level-one cusp form of weight $p+3$ in characteristic $p$. In particular for this same $a$ there is a geometric supersingular invariant different from $0,1728$ at which the coefficient does not vanish.

Use the level-one conventions $A_0=-E_4/48$, $B_0=E_6/864$ for the short coefficients and the invariant differential. They follow for example from $G_4=-A_0/15$, $G_6=-B_0/35$ and the Laurent expansion with periods normalized by $2\pi i$. The field $\mathcal D=6B_0\partial_{A_0}-4A_0^2\partial_{B_0}/3$ acts by $E_4\mapsto-E_6/3,\ E_6\mapsto-E_4^2/2$. Thus it is the graded Serre derivative. For even $4\le j\le p-3$ write
$$
          e_j=-\frac{B_j}{2j}+\sum_{m\ge1}\sigma_{j-1}(m)q^m .
$$
Here $B_j$ denotes the Bernoulli number. The classical lattice Eisenstein expansion gives $G_j=2e_j/(j-1)!$ in the normalization just specified. The multiplier is a $p$-unit and the series is integral at $p$ by the denominator theorem for the Bernoulli numbers. The constant need not be a unit.

Put $\vartheta=q\,d/dq$. Up to a $p$-unit $\Psi_a$ is the form
$$
                     a e_a\vartheta e_b-b e_b\vartheta e_a ,
$$
since the two $E_2$ contributions cancel. This also proves cuspidality. The coefficient of $q$ is $(B_b-B_a)/2$. If it vanishes, the coefficient of $q^2$ becomes
$$
        B_a(2^{a-1}-2^{b-1})+a-b
              =7-\frac1{30}(8-1/8)=\frac{539}{80}\quad\bmod p .
$$
Indeed $b=p-3$ and $2^{p-4}=2^{-3}$ in the residue field. Since $539=7^2\cdot11$, this cannot vanish. Hence the form is nonzero, without any regularity condition on $p$.

By the evaluation isomorphism of the first deformation calculation the coefficient divided by the nonzero Cartier scalar is nonzero somewhere on the geometric supersingular locus. At the two elliptic invariants when supersingular this weight-two evaluation must vanish by the extra automorphisms. This gives the stated witness. On a rational disk where $\Psi_4$ is nonzero, the divided expression $\mathcal H_4(pz)/p$ takes every residue once as $z$ ranges over $\mathbf F_p$ by the variation formula there. The existence statement about the witness is geometric, and this calculation makes no assertion of a global test requiring a zero of the divided expression.
