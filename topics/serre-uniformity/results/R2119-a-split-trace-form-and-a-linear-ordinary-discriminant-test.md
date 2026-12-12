# A split trace form of weight twice the prime plus three halves and a linear discriminant bound

Use the hypotheses of [the marked parity theorem](R2119-recover-all-ordinary-cm-traces-by-level-two-markings.md) and [the level-four moment theorem](R2119-two-level-four-moment-forms-test-all-ordinary-cm-traces.md). Thus $p>37$, $K=\overline{\mathbf F}_p$, $H$ is the Hasse invariant, $f\in S_{p-1}$ at level one, $R=f/H$, and $R(0)=R(1728)=0$. For $D>0$ with $(-D/p)=1$ let $t_D(R)$ be its imprimitive ordinary CM trace with the effective automorphism weights. Put $t_D(R)=0$ at all other indices, including invalid discriminants. Set
$$
       h=(p-1)/2,\qquad \chi=(-1)^h,\qquad
       T=\sum_{D\ge1}t_D(R)q^D,\qquad \Theta=q\frac{d}{dq}.
$$

**Theorem (proved).** Without an inert vanishing hypothesis,
$$
         \boxed{\quad \Theta T=\sum_{D\ge1} D t_D(R)q^D
              \in S^+_{2p+3/2}(\Gamma_0(4);K).\quad}              \tag{1}
$$
In particular all the split traces vanish if and only if the primitive split traces through $D\le p$ vanish. For a normalized Hecke eigenform $f$ it suffices to test the split fundamental discriminants in this same range.

## 1. All four residue classes in the theta product

For $1\le i\le h$ put $k=2i+2$ and write
$$
            Z_i^*=\sum_{m\ge1}\left(\sum_{s^2<pm}
                              s^{2i}t_{pm-s^2}(R)\right)q^m .
$$
We claim
$$
                          Z_i^*\in S_k(\Gamma_0(4);K).              \tag{2}
$$
At $m\equiv2\bmod4$ there is no term since $pm-s^2$ is then $1$ or $2$ modulo four. The terms with $4\mid m$ give the sum of the two parities of the level-four moment theorem, evaluated at $4\tau$. That sum has level one, giving level four after substitution.

For the odd part use the full ordered two-torsion marking and write $S_k(2)$ for the space on $\Gamma(2)$, identified with the level-four cusp space using the width-two expansion. Let $m=np^{a-1}$ be odd with $p\nmid n$, and $Q=p^a$. We have
$$
   \operatorname{Tr}_{S_k(2)}(\mathcal U_{p,f} T_m)
      =\operatorname{Tr}_{S_k(2)}(\mathcal U_{Q,f} T_n)
      =-3\cdot 2^{2i} [q^m] Z_i^* .                               \tag{3}
$$
Here $\mathcal U_{Q,f}g=U_Q(fg)$, with linear coefficient extraction. The first equality is the cycling of the $p$-factor in the level-four moment theorem. For the second, $T_n$ uses the actual image basis under each normalized tame quotient of degree $n$. Thus in the marked residue calculation of the marked parity theorem the matrix test is equality with the identity on two-torsion. Indeed at a contributing pair the isogeny to the $Q$-Frobenius transform transports the basis to its Frobenius transform. Composing with Verschiebung $V_Q$ gives the endomorphism $\alpha$ of norm $nQ=pm$ acting as the identity on two-torsion. Conversely this identity action gives exactly the required equality of the two markings. All the regularity and cusp calculations are unchanged, since restricting the sum to this matrix condition selects whole marked correspondences.

In particular $\operatorname{tr}(\alpha)=2s$ is even. The matrix condition is equivalent to integrality of $\gamma=(\alpha-1)/2$ in the endomorphism ring, by factorization through multiplication by two. Its discriminant is
$$
            \operatorname{disc}(\mathbf Z[\gamma])
                  =\frac{(2s)^2-4pm}{4}=-(pm-s^2).
$$
For fixed $s$ prime to $p$, the ordinary count with the indicated differential root of $\alpha$ therefore runs over the class groups of all orders containing $\mathbf Z[\gamma]$. Conversely in every such order $1+2\gamma$ has the required norm, trace and action, choosing the root with nonzero differential at $p$. This uses the same ordinary canonical lifting as in the marked parity theorem. The six choices of source marking and the two signs in the kernel count give the factor $-3$ as there. The differential weight is $(2s)^{2i}$, giving the remaining factor in (3). Elliptic terms contribute zero by assumption.

The trace series of $\mathcal U_{p,f}$ against $T_m$ belongs to the level-four cusp space by §1 of the level-four moment theorem, and its odd part does too by the translation $q\mapsto-q$. This proves (2).

## 2. Inverting a theta matrix

Let $\vartheta=\sum_{s\in\mathbf Z}q^{s^2}$. On series we have
$$
     \Theta^h T=\chi T,\qquad
     \Theta^{h+r}\vartheta=\Theta^r\vartheta\qquad(r\ge1).
$$
The first equality uses the split restriction. The operator $1-\Theta^{p-1}$ retains exactly the indices divisible by $p$, so
$$
 \begin{aligned}
 Z_i^*(q^p)&=(1-\Theta^{p-1})(T\Theta^i\vartheta)\\
    &=-2\chi\sum_{b=0}^{h-1}(-1)^b
             (\Theta^{h-b}T)\,(\Theta^{i+b}\vartheta).
 \end{aligned}                                                     \tag{4}
$$
Indeed the term with no derivative on $T$ cancels. The other Leibniz terms use $\binom{p-1}{j}=(-1)^j$ in $K$, and pairing $j$ with $j+h$, $1\le j\le h$, doubles each term by the displayed periodicities. Take $j=h-b$.

Use the meromorphic operator $L_v=\partial_v+v B/H$ in weight $v$, with $B=\partial H$ and $\partial_v$ the Serre derivative, as in [the inert trace form theorem](R2119-a-holomorphic-inert-trace-form-for-the-first-lift-direction.md). Its weight increment is two and it acts by $\Theta$ on expansions. Write $L^j$ for iteration with successive weights. Put
$$
          M_{ib}=L^{i+b}\vartheta,
                    \qquad 1\le i\le h,\quad 0\le b<h .
$$
This is a matrix of meromorphic forms on $\Gamma_0(4)$, of respective weights $1/2+2i+2b$. Its determinant has weight $h/2+2h^2$. We will show that
$$
             H^{h^2}\det M
             \text{ is regular and nowhere zero off the cusps}.    \tag{5}
$$

For the proof put $\vartheta_s=\sum_{u\equiv s\bmod p}q^{u^2}$ for $1\le s\le h$. Then
$$
       M_{ib}(q)=2\sum_{s=1}^h s^{2(i+b)}\vartheta_s.
$$
The two matrices of powers on either side of this diagonal factorization are invertible by the Vandermonde determinant at the distinct nonzero squares. Thus $\det M$ on expansions is a nonzero scalar times $\prod_{s=1}^h\vartheta_s$. Let $E(z)=\prod_{n\ge1}(1-z^n)$ and $z=q^p$. The Jacobi triple product gives
$$
 \begin{aligned}
   \vartheta_s
     &=q^{s^2} E(z^{2p})
        \prod_{n\ge1}(1+z^{(2n-1)p-2s})(1+z^{(2n-1)p+2s}),\\
   \prod_{s=1}^h\vartheta_s
     &=q^{p(p^2-1)/24} E(z^{2p})^h
          \frac{E(z^2)^2 E(z^p) E(z^{4p})}
               {E(z) E(z^4) E(z^{2p})^2}.
 \end{aligned}
$$
Indeed the exponents $(2n-1)p\pm2s$ run once over the positive odd integers prime to $p$. Reducing the product using $E(x^p)=E(x)^p$ gives
$$
            \eta(\tau)^{p(p-1)}
            \eta(2\tau)^{p(p(h-2)+2)}
            \eta(4\tau)^{p(p-1)} .                               \tag{6}
$$
The total weight here is $p^2h/2=h/2+2h^2+(p-1)h^2$. Since $H$ has expansion one, taking twenty-fourth powers identifies $(H^{h^2}\det M)^{24}$ by the expansion principle with a nonzero scalar times the corresponding product of powers of $\Delta(\tau),\Delta(2\tau),\Delta(4\tau)$. These have no zeros or poles off the cusps. This proves (5) and in particular invertibility.

## 3. A pole bound of two for the derivative

Let $Z_i^{*\sharp}$ denote the form obtained by inverse Frobenius on coefficients. In (4) use the modular left sides
$$
                E_i=\frac{(Z_i^{*\sharp})^p}{H^{2i+1}},
                           \qquad \operatorname{wt}(E_i)=p+1+2i .
$$
Their expansions are exactly $Z_i^*(q^p)$. Solving the system with $M$ now gives meromorphic forms $W_b$ of weight $p+1/2-2b$ and expansions $\Theta^{h-b}T$. Explicitly,
$$
               W_b=-\frac{(-1)^b}{2\chi}\sum_{i=1}^h(M^{-1})_{bi} E_i .
$$
The weights and theta multipliers agree term by term since every row or column increment in $M$ has even weight.

Away from cusps and supersingular points all these forms are regular by (5). At supersingular points $M_{ib}$ has pole order at most $i+b$ because $L$ increases the pole bound by at most one there. The matrix $\widetilde M_{ib}=H^{i+b}M_{ib}$ is thus regular and invertible there, its determinant being exactly the left side of (5). Consequently $(M^{-1})_{bi}=H^{i+b}(\widetilde M^{-1})_{bi}$ has order at least $i+b$. As $E_i$ has pole order at most $2i+1$, the pole bound for $W_b$ is $h+1-b$. In particular $W_{h-1}$ has weight $7/2$ and pole order at most two.

It follows that $H^2 W_{h-1}$ has weight $2p+3/2$, is regular off the cusps, and has expansion $\Theta T$. It vanishes at infinity and its support is in $0,3$ modulo four. The same two-translate argument as in §1 of the inert trace form theorem proves vanishing at all cusps. Namely the four translates by $a/4$ are in the span, as a vector indexed by $a$, of $(1)_a$ and $(\mathrm i^{3a})_a$. The entries for $a=1,3$ determine the other two. At the cusp zero those two translates vanish since $1/4,3/4$ are equivalent to infinity. This gives vanishing at zero and $1/2$ on using the common tame cover for the translates as in that theorem. This proves (1).

## 4. The finite test

A nonzero form of weight $2p+3/2$ on this level has order at infinity at most $p$ by applying the index-six valence bound to its fourth power as in the inert trace form theorem. The split coefficients have $p\nmid D$, so multiplying by $D$ loses no information. Removing square divisors in increasing order gives the equivalent primitive test.

For a normalized eigenform use the usual CM divisor relation for every prime $\ell\ne p$, also at two,
$$
       t_{D\ell^2}(R)=
          \left(\ell a_\ell(f)-\left(\frac{-D}{\ell}\right)\right)t_D(R)
                          -\ell t_{D/\ell^2}(R)
$$
at split discriminants. Here the symbol at two is Kronecker. To check the relation, write $-D$ as a fundamental discriminant $d_0$ times a square and let $a$ be the $\ell$-adic exponent of the corresponding conductor. Count in reverse by dual isogeny, which preserves the reciprocal automorphism weighting. At a fixed target with local conductor exponent $e$ the number of neighbours of exponent at most $a$ is
$$
        \mathbf1_{e\le a+1}+\left(\frac{-D}{\ell}\right)
           \mathbf1_{e\le a}+\ell\,\mathbf1_{a\ge1,\, e\le a-1}.
$$
Indeed at $e=0$ there are $1+(d_0/\ell)$ horizontal lines, the invariant lines for the maximal quadratic algebra modulo $\ell$, and the rest descend. At $e>0$ exactly one line ascends and $\ell$ descend. In a local basis $1,\ell^e\omega$ for an order with maximal basis $1,\omega$, adjoining $\ell^{e-1}\omega$ gives the ascending lattice. The other overlattices adjoin $(1+j\ell^e\omega)/\ell$ and, after rescaling by the inverse of this generator, have conductor exponent $e+1$. At $e=0$ the noninvariant lines similarly give suborders of index $\ell$ after scaling, since they are generated by units modulo $\ell$. The prime-to-$\ell$ conductor constraints are unchanged. Thus the reverse count gives the three traces on the right after moving the $\ell a_\ell$ term to the other side and reversing signs. In detail the forward count on a source has sum $\ell a_\ell(f) R$ by $H_C=H$ in normalized frames, and the reverse count is $t_{D\ell^2}+(-D/\ell)t_D+\ell t_{D/\ell^2}$ with a zero convention for invalid indices. This proves the recurrence. A vanishing fundamental trace therefore propagates through all square multiples prime to $p$.

## 5. Consequence for the inert first lift

By [the elliptic-point theorem](R2119-the-first-lift-trace-kernel-vanishes-at-both-elliptic-invariants.md) and [the linear range from the inert kernel](R2119-ordinary-cm-traces-from-the-inert-first-lift-kernel.md), if $U_f$ kills every inert CM trace then the hypotheses on $R$ hold and the split traces through $4\lfloor(p-1)/4\rfloor$ vanish. For $p\equiv1\bmod4$ this endpoint is $p-1$. For $p\equiv3\bmod4$ it is $p-3$ and neither $p-2$ nor $p-1$ is a valid index. The index $p$ is never split. Thus every split trace vanishes for **every** $p>37$, including all good Hecke translates.
