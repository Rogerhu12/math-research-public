# Disjoint Hecke support and an automatic-vanishing criterion for the shallow symbols

Let $p>37$ and work over $k=\overline{\mathbf F}_p$. Put $D=k[\mathscr S]$ on the geometric supersingular invariants with the usual Brandt operator $B_\ell[x]=\sum_{|C|=\ell}[E_x/C]$ for primes $\ell\ne p$. Write $P$ for the restricted even period polynomial space of weight $p-1$ with the normalization of [the modular symbol calculation](R2119-the-exact-parabolic-symbol-of-the-shallow-hilbert-determinants.md). Let $J$ be [its injection into nonsplit normalizer cohomology](R2119-a-corrected-shallow-symbol-on-the-original-nonsplit-normalizer-curve.md). On $JP$ the operator $T_\ell^N$ corresponds to $\ell T_\ell$ on $P$.

**Theorem (proved).** The modules $(D,B_\ell)$ and $(JP,T_\ell^N)$ have no common simultaneous eigencharacter, even with any finite set of primes omitted. This includes all composition factors. On $D^\vee$ the simultaneous eigenspace with $B_\ell^\vee=\ell+1$ away from any finite set consists exactly of constant functions.

In particular let $F:D\to P$ be any linear map killing a divisor of degree prime to $p$. Suppose that for every prime $n$ outside a finite set and for all primes $\ell$ outside a finite set allowed to depend on $n$,
$$
      T_\ell^N J F\big((n+1)-B_n\big)
                   =J F\big((n+1)-B_n\big) B_\ell .                \tag{1}
$$
Then $F=0$. For [the actual determinant map](R2119-a-supersingular-symbol-annihilating-every-inert-cm-orbit.md) the degree condition holds: for instance take any inert imaginary quadratic field at $p$ with class number prime to $p$, as justified below. This criterion does not assume semisimplicity modulo $p$. The identity (1) itself is a separate requirement.

## 1. The full supersingular function module in weight $p+1$

Write $M_j,S_j$ for the usual level-one modular and cusp forms of weight $j$ over $k$, with weights four and six generators $E_4,E_6$. Use $q$ for the expansion variable. Write $A$ for the Hasse invariant of weight $p-1$, with $q$-expansion one. Its zeros on the smooth elliptic locus with differential are simple and exactly supersingular. For example this follows on imposing a basis of two-torsion from the separable Legendre Hasse polynomial, and the cover by such markings is étale. In the polynomial model the assertion is on the framed locus, including the two elliptic invariants.

Use the models of the determinant map with $p^2$-Frobenius $[-p]$ and the Cartier coefficient $\beta_x\ne0$. There is an isomorphism
$$
 M_{p+1}\ \longrightarrow\ D^\vee,\qquad
                  g\longmapsto\big(x\mapsto g(E_x,\omega_x)/\beta_x\big).
                                                                    \tag{2}
$$
Indeed the equal weight rules cancel. A form vanishing at all these points vanishes on every framed supersingular curve by homogeneity, so is divisible by $A$. One can divide on the smooth modular stack, with no cusp pole since $A$ is a unit there. Equivalently divide in the graded polynomial ring localized at the discriminant, and use coprimality to the discriminant. The quotient has weight two, where there are no forms. The dimensions agree: writing $p-1=12r+4i+6j$ with $i,j\in\{0,1\}$, the supersingular count is $r+i+j$ by the Legendre count of the modular symbol calculation, and the number of monomials of weight $p+1$ in $E_4,E_6$ is the same.

Take the quotient differential so that the isogeny pulls it back to the given differential. The target Cartier coefficient is $\ell\beta_x$ by the Cartier and Vélu formula. The classical operator on forms is $1/\ell$ times the sum with these transported differentials. This normalization follows directly from the Tate curve: the multiplicative subgroup gives the $\ell^j g(q^\ell)$ term before division in weight $j$, and the other subgroups give the $\ell$ translates in $q^{1/\ell}$. Thus (2) sends $T_\ell$ to $B_\ell^\vee$. In particular the full module, including its constant functions, is accounted for.

## 2. Passing between eigencharacters and forms

We spell out why omissions of finitely many good primes are harmless. Every system in $P$ is the reduction of a characteristic-zero system on $S_{p-1}$, and every system in $D$ is the reduction of one on $M_{p+1}$. Here we can first extend a character on the smaller Hecke algebra to one on the full algebra acting on the module, by simultaneous triangularization over $k$. The transpose action has the same composition characters.

For the polynomial assertion the integral lattice of restricted even solutions of the period relations over $\mathbf Z_p$ is saturated, being defined by integral linear equations. In characteristic zero its dimension is $\dim S_{p-1}=\lfloor p/12\rfloor$ by the classical Eichler–Shimura period isomorphism, with the even boundary line removed. See also D. Zagier, [*Periods of modular forms and Jacobi theta functions* (1991), §1](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF01245085/fulltext.pdf). The Hecke normalization follows by changing variables in the integral of $f(z)(X-zY)^{p-3}\,dz$ along the paths, as in the injection calculation. The dimension modulo $p$ is exactly the same by the polynomial theorem, so reduction is onto. The symbols and operators are integral at $p$: the paths are integral sums of unimodular edges, the determinant-$\ell$ matrices act by polynomial substitution, and the boundary normalization subtracts the leading coefficient times $X^{p-3}-Y^{p-3}$. For modular forms use the standard integral lattices over $\mathbf Z_p$ from the level-one presentation. In each case the Hecke algebra on the lattice is finite torsion-free over $\mathbf Z_p$, embedded after tensoring with $\mathbf Q_p$ in a product of number field completions by the characteristic-zero eigenform decomposition. Every maximal ideal above $p$ lifts to one of the integer rings of this product by integrality and lying over. This proves the assertions about systems.

For a normalized eigenform use the residual Galois representation with Frobenius traces $a_\ell$ away from $p$ (P. Deligne, [*Formes modulaires et représentations $\ell$-adiques*, Séminaire Bourbaki 355 (1969)](https://www.numdam.org/item/SB_1968-1969__11__139_0/)). In the Eisenstein case take the two characters $1,\chi_{\rm cyc}^{j-1}$ for weight $j$. If two trace systems, with a possible cyclotomic twist on one side, agree away from finitely many primes, they agree at **every** prime away from $p$: the traces are class functions on a common finite Galois group, and each conjugacy class occurs outside the omitted set by Chebotarev. No assertion at $p$ is needed.

## 3. The weight obstruction

For clarity use the Serre derivative
$$
        \partial_j f=q\,df/dq-(j/12)E_2 f,\qquad
        \Theta_j f=A\partial_j f-\frac{j}{p-1}f\partial_{p-1} A .
$$
The first is modular of weight $j+2$ by the Ramanujan identities on the two generators. The second has weight $j+p+1$ and expansion $q\,df/dq$. The form $\partial_{p-1}A$ is nonzero at every supersingular point: in framed coordinates the derivation is given by $\partial E_4=-E_6/3,\ \partial E_6=-E_4^2/2$. Together with the weight field $(4E_4,6E_6)$ this spans the tangent plane where $E_4^3-E_6^2\ne0$. The weight field kills $A$ at a zero and the zero is simple. Therefore if $p\nmid j$ and $\Theta_j f$ vanishes on the supersingular locus, then $A\mid f$.

Suppose there were a common system. By §2 choose normalized reductions $f$ cuspidal of weight $p-1$ and $g$ of weight $p+1$, allowing a normalized Eisenstein series for $g$, such that $a_\ell(g)=\ell a_\ell(f)$ for every $\ell\ne p$. In the Eisenstein case one can use the integral normalized expansion with positive coefficients $\sigma_p(m)$ at index $m$, since the constant is $p$-integral. Alternatively the Eisenstein trace system already agrees with that of $\partial_{p-1} A$ normalized to first coefficient one, whose positive coefficients are $\sigma_1(m)=\sigma_p(m)$ in $k$. The Hecke recursions give
$$
                    a_m(g)=m a_m(f)\qquad (p\nmid m)
$$
since the determinant terms in the recursion differ by $\ell^2$. We can deal with both cases at once, including the possibly nonzero constant. Put $u=\Theta_{p-1}f-Ag\in M_{2p}$. Its positive coefficients outside $p\mathbf Z$ are zero. Hence $\Theta_{2p}u=0$ by the expansion principle. To see that the constant of $u$ must also vanish, use the polynomial ring in $E_4,E_6$. In weight $2p$ the identity is $\partial_{2p}u=0$. On the open framed locus the weight field kills $u$ as well, because $2p=0$ in $k$. By the tangent-plane calculation this makes both ordinary partial derivatives zero identically. Thus $u$ is a $p$th power of a polynomial of weight two, forcing $u=0$. Now $\Theta_{p-1} f=Ag$ implies $A\mid f$. But $f$ is a cusp form of weight $p-1$ with first coefficient one, and the only multiples in that weight are constants times $A$, which has constant term one. This contradiction gives the disjointness.

## 4. Constants and the conclusion

No cusp form of weight $p+1$ has the system $\ell+1$ outside a finite set. Otherwise by §2 a normalized cuspidal reduction $g$ would have $a_m(g)=\sigma_1(m)$ for $p\nmid m$. Put $g_0=\partial_{p-1}A/(2(p-1))$. Its positive coefficients are exactly $\sigma_1(m)$ and its constant term is $-1/24$. Then $\Theta_{p+1}(g-g_0)=0$, so $A\mid g-g_0$. The quotient has weight two and hence vanishes, contradicting the constants. Since $S_{p+1}$ has codimension one in $M_{p+1}$, the simultaneous eigenspace for $\ell+1$ has dimension at most one. The constants in $D^\vee$ realize it.

Now (1) factors through two modules with disjoint systems, so the map in (1) is zero: any nonzero image would have a common simple constituent. Consequently $F B_n=(n+1)F$ for almost all $n$ by injectivity of $J$. Applying any linear functional on $P$ now gives a constant function on $\mathscr S$. The degree hypothesis forces this constant to vanish.

For the actual map choose a positive integer $d<p$ such that $-d$ is a quadratic nonresidue modulo $p$, replacing $d$ by its squarefree part. The imaginary quadratic field $\mathbf Q(\sqrt{-d})$ is inert at $p$ and has absolute discriminant at most $4(p-1)$. By the imaginary quadratic Minkowski bound every class contains an integral ideal of norm $\le X=4\sqrt{p-1}/\pi$. There are at most $\sum_{m\le X}\tau(m)\le X(1+\log X)<p$ such ideals, since the last inequality holds at $41$ and the ratio to $p$ decreases thereafter. Its maximal-order CM trace therefore has nonzero degree modulo $p$ and is killed by the actual map by the inert CM calculation. This verifies the last hypothesis without a uniform class number assumption.
