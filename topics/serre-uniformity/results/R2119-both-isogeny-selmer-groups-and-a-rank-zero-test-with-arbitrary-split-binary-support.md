# Both isogeny Selmer groups and a rank-zero test with arbitrary split binary support

**Proved.** Let $p>37,\ p\equiv5\bmod8$, with the signed level-$4p$ system and coefficient place of [the absolute binary descent](R2119-an-absolute-two-selmer-matrix-in-the-real-two-division-field-for-any-number-of-pole-primes.md). Let $Q=\prod_{j=1}^m q_j$ be an odd product of distinct primes $q_j\equiv3\bmod4,\ (q_j/p)=1$, and $R$ an odd product of distinct primes $r\ge5,\ r\equiv3\bmod4,\ (r/p)=-1$. Allow an additional product $U=\prod_{\ell\in T}\ell$ of arbitrarily many distinct primes $\ell\equiv1\bmod4,\ (\ell/p)=1$, all prime to $pQR$. Write $d=QRU,\ D=pd,\ F=\mathbf Q(\sqrt p)$. In applications the $q_j$ are odd poles, the $r$ are odd shifted contacts, and a prime of $U$ can have either origin. The true original Cartan quotient field is unrestricted.

Choose one prime $\mathfrak l$ of $F$ over each $\ell\in T$. Let $\epsilon$ denote the norm-$-1$ unit of the absolute descent, and use additive quadratic symbols. Define a symmetric $|T|$-square matrix $H$ and a $|T|$-by-$m$ matrix $L$ over $\mathbf F_2$ by
$$
 H_{\ell k}=[k/\ell]\ (\ell\ne k),\qquad
 H_{\ell\ell}=[\epsilon(D/\ell)\,/\,\mathfrak l],\qquad
 L_{\ell j}=[q_j/\ell].
$$
Set $z=\dim(\ker H\cap\ker L^{\mathsf T})$. Define vectors $v\in\mathbf F_2^m$, $w\in\mathbf F_2^{T}$ by
$$
 (-1)^{v_j}=-(q_j/p)_4\,(-1)^{s_j},\qquad
 s_j=\#\{r\mid R:(-pq_j/r)=1\},\qquad
 w_\ell=[\epsilon\sqrt p\,R/\mathfrak l].
$$
The local symbols are independent of the choice over $\ell$: for $H_{\ell\ell}$ the ratio of the two unit squareclasses is $-1$, a square, and for $w_\ell$ the norm has squareclass $p$, also square at $\ell$.

For the modular factor twisted by $\chi_D$, the two adjacent isogeny Selmer groups have dimensions $1+z$ and $2+m+z$. More precisely, apart from the independent generators $-1,p$, the second group is the solution space
$$
            H b+L c=0,\qquad
            x(b,c)=\prod_{\ell\in T}\ell^{b_\ell}\prod_{j=1}^{m}q_j^{c_j}.
$$
The Cassels row of $p$ evaluated on $x(b,c)$ is
$$
                    \langle p,x(b,c)\rangle=v\cdot c+w\cdot b.       \tag{1}
$$
Thus if $m=1,\ z=0$ and this functional is nonzero on $\ker[H\ L]$, the full two-Selmer group consists of rational torsion and the modular factor has Mordell–Weil rank zero. Its discriminant $d$ is excluded for any original point for which the signed projection forces positive rank. If $m=1,z=0$ and the functional vanishes, the full two-Selmer dimension is three. All the tests use the support of the given input and the real quadratic unit, independently of the coefficient field of the modular form.

## The local line at a new support prime

At every $\ell\in T$ both source and target have full local two-torsion. Before twisting the form has good reduction; after the ramified twist the entire local two-primary group on either side consists of its two-torsion. Thus each isogeny Kummer image has dimension one. On the source the $\psi$-Kummer class of $P_+$ has local squareclass $\epsilon D$, by the absolute descent. This is ramified. The $\phi$-image is the Hilbert-symbol orthogonal of this line, and at $\ell\equiv1\bmod4$ the Hilbert pairing on squareclasses is alternating, since $-1$ is square. The orthogonal line is therefore the very same line $\langle\epsilon D\rangle$. If a rational class has valuation parity $e$ at $\ell$, membership means that its unit part divided by $(\epsilon D/\ell)^e$ is a residue square.

The other places give exactly the earlier local constraints. At each $q_j$ the $\phi$-image is zero and the $\psi$-image is the full space; at each contact in $R$ both are unramified. At $p$ both are $\langle p\rangle$, at two the two images are $\langle p\rangle$ and the unit squareclasses, and at infinity they are respectively zero and the full space. A $\phi$-Selmer class is therefore $p^a\prod\ell^{b_\ell}$: the sign is positive and the $p$-condition excludes a factor two. Its unit squareclasses at two are automatically $1$ or $5\bmod8$. The conditions at $\ell$ give $Hb=0$, and those at $q_j$ give $L^{\mathsf T}b=0$ by reciprocity. A $\psi$-Selmer class is $(-1)^a p^{a'} x(b,c)$ with $Hb+Lc=0$: neither of the first two factors affects the tests at $\ell$. Since $H$ is symmetric, $\mathrm{rank}[H\ L]=|T|-z$, proving the dimensions.

## The distinguished row

Use the reference lift $\alpha=\epsilon\sqrt p\,R$ of $p$ from the negative twist by $\kappa_p\chi_{-R}$, as in [the pole-column theorem](R2119-the-pole-columns-of-the-distinguished-cassels-row-and-the-exact-one-pole-two-selmer-group.md). At two the full Kummer lift of $p$ is unramified in either twist. The two twists agree at $p$, and the local lift is the same at the archimedean place and at all contacts in $R$, by the unique ramified norm-squareclass calculation. At the $q_j$ the remaining unit corrections have residue symbols $v_j$. At each $\ell\in T$, $p$ is locally square. Take the zero full Kummer lift of that local class. The two components of $\alpha$ have equal unit squareclasses and therefore differ from zero by a diagonal unramified correction with residue symbol $w_\ell$. Its Hilbert pairing with $x$ is exactly $w_\ell b_\ell$. At all other good primes the lift is unramified. Summing these corrections gives (1).

For $m=1,z=0$, $S_\psi$ has dimension three, the rational torsion $-1$ belongs to its radical, and $S_\phi=\langle p\rangle$ is exhausted by the opposite kernel point. Alternation and the isogeny Cassels kernel theorem now give the two exact full-Selmer dimensions stated above. More generally, for arbitrary $m,z$, a nonzero row implies coefficient rank at most $m+2z-1$, by subtracting at least two for the rank of the alternating pairing from the two-isogeny Mordell–Weil bound.
