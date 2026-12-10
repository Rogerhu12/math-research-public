# At every principal cusp type, the original binary standard representation and a degree-eight central zero

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)$ nonintegral, and $n=p^h$ an attained nonsplit-normalizer level for $p>37$. Suppose $E[2]$ has full group $S_3$. This is the remaining case for sufficiently large $p$ by the original rational-isogeny and square-discriminant exclusions. Write $k$ for its quadratic field, $T_E$ for the standard two-dimensional representation on the three nonzero binary points, $\varepsilon$ for the actual orientation character, $M=\mathbf Q(\mu_3)$ and $\alpha=\kappa_J$ on $G_M$. Write $V_J=\operatorname{Ind}_M^{\mathbf Q}\alpha$.

For **each** inverse pair of characters $\lambda$ of $(\mathbf Z/n)^\times$ whose reduction $\eta$ at three has order greater than four, put $p^a=\operatorname{cond}\lambda$ and put $\chi=1$ or $\varepsilon$ according as $\lambda(-1)=1$ or $-1$. The following systems $f$ are non-CM weight-two trivial-character newforms of level $9p^{2a}$ or $18p^{2a}$, with principal inertia pair $\{\lambda,\lambda^{-1}\}$ at $p$, cuspidal order-four type at 3 and the residual representation of [the principal lift theorem](R2119-every-principal-series-lift-of-a-nonselfdual-residual-cusp-character-on-the-original-three-pairings.md). **If $\eta(2)\ne\pm1$, the level is exactly $9p^{2a}$.** All occurrences are Mordell–Weil projections of the same original marking, with the same fields as in the statement; the forms within a given type need not be unique.

* If $k\ne M$ and $J$ is not a cube, some such $f$ carries $\chi\otimes T_E\otimes V_J$. If $k$ is imaginary then
$$
                    L(f\otimes\chi\otimes T_E\otimes V_J,1)=0.                  \tag{1}
$$
  This is degree eight. If $\eta(2)\ne\pm1$ and $J\in\mathbf Q_3^{\times3}$, it has sign $+1$ and vanishing order at least two. The central zero assertion here does not require $\eta(2)\ne\pm1$.
* If $k\ne M$ and $J$ is a cube, some such $f$ carries $\chi\otimes T_E$, with $L(f\otimes\chi\otimes T_E,1)=0$ when $k$ is imaginary.
* If $k=M$, let $\beta$ be either cubic character of $G_M$ on the binary splitting field. For **both** $j=\pm1$, there is such an $f$ with
$$
              L(f/M,\,\chi|_{G_M}\cdot\alpha\beta^j,1)=0.                      \tag{2}
$$
  On the Mordell–Weil space over an abelian extension of $M$ the corresponding character or its inverse occurs, even if $\alpha\beta^j$ is trivial. At $\eta(2)\ne\pm1$ each of (2) has positive sign precisely when its cubic character is trivial locally at three. These are separate assertions for the two binary orientations, not a choice of one unspecified orientation.

The zeros hold at every complex coefficient conjugate. In the first case with real $k$ only the Mordell–Weil assertion is made. The argument for the analytic implication uses the totally imaginary extension of the real quadratic subfield of $kM$.

## 1. Three actual labels over the same cusp

Use the oriented $n$-Cartan curve with a full binary frame, and then add the pairing label $u^3=j$. Work on this reference cubic curve in its Jacobian modulo pullback of the base without the pairing. All three markings are projective. Write $s$ for the Cartan orientation switch, $\rho$ for the right action of a three-cycle on the binary frame, and $\tau:u\mapsto\zeta_3u$. They commute.

The cusp set of the base is $A\times\{1,2,3\}$ with $A=(\mathbf Z/n)^\times$, with the cyclotomic translations on $A$ and the three rational cusps of $X(2)$ as second coordinate. Indeed primitive cusp columns on the determinant-one component are independent by the Chinese remainder theorem; the first label is the norm of the column at $p^h$, and a nonzero binary column gives the second. The width is $2n$, hence every one of these labels is totally ramified in the cubic cover. The binary switch $\rho$ acts regularly on the second labels and $s$ translates by $-1$ on the first. The description and the branch-divisor relation of [the three-pairing theorem, §§1–2](R2119-the-original-three-pairings-on-linear-rank-hecke-components-at-a-pole-or-gaussian-ramification-prime.md) therefore apply here: only the single global branch-weight relation is possible in the sum-zero space modulo three, and its coefficients at all these labels are constant.

Let $P'$ have the actual frame and orientation and $u=\sqrt[3]J$ real. For a branch cusp $c$ form
$$
        D=3(1+\eta(-1)s)R[P'-c],\qquad
 R=\begin{cases}1-\rho & k\ne M,\\
                  (1-\rho)(1-\rho\tau^b),\quad b=1,-1 & k=M .
    \end{cases}
$$
Here $\eta(-1)$ denotes the integral sign. The $3[P'-c]$ construction is independent of the branch base point. In the second case use each $R$ separately. The Hecke operators at primes $l\equiv1\bmod3$ away from the level commute with all these operations.

At any actual pole $q$ one has $q\ge2p-1$. The original point reduces to a branch cusp $y$. Its orientation is unramified there; the binary frame needs at most quadratic ramification by Tate uniformization and the cubic label at most cubic ramification. The good-reduction formal kernel over ramification index at most six is torsion-free. Consequently if an integral Hecke element $t$ kills $D$ modulo torsion then
$$
                  t(1+\eta(-1)s)R[P'-y]=0.
$$
Indeed the left side is torsion by the order-three branch relations and has zero reduction. Conjugate by $G_H$ for $H=K_p M(\sqrt[3]J)\mathbf Q(E[2])$. These operations commute with this group, and $P'$ is fixed. All square translations on $A$ occur in $G_H$. To see this, the Galois group of $H$ embeds in a product of quadratic and $S_3$ groups and the image on the product of their sign groups has elementary binary exponent. The kernel is contained in a product of order-three groups. A quotient of order three could only come from a trivial character quotient of that kernel. But the conjugation action on each ambient order-three factor is a nontrivial sign since the corresponding $S_3$ projection is onto, and restriction to the common sign image is semisimple in characteristic three. Thus there is no such quotient. The maximal abelian subextension has exponent at most two. This handles a possible quadratic intersection at $p$ without asserting unramifiedness of $E[2]$ there.

In characteristic three on cusp vectors, $\tau$ is trivial and $\rho$ permutes the three binary labels. In the first case $R$ gives a nonzero difference of two labels. In the second it gives the nonzero vector $(1,1,1)$ since $(1-\rho)^2=1+\rho+\rho^2$ modulo three. This is why the two characteristic-zero choices can be recovered **separately** from a single cusp. On the $\eta$ block of the prime-to-three part of $A$ the global branch relation is absent, and the differences by square translations span the full block since $\eta^2\ne1$. The appropriate orientation projector is a unit up to its sign on this block.

## 2. Lifting and level at two

On these cusp vectors $T_l$ acts by translation by $l$ plus translation by $l^{-1}$, fixing all three binary labels. Over a splitting residue field the surviving block for each chosen vector is the full group ring of the three-part of $A$. Thus §§1–2 of the principal lift theorem apply without loss: for a generator $g$ of $A$ the trace at the corresponding inertia element acts on the block as
$$
        \eta(g)(1+u)+\eta(g)^{-1}(1+u)^{-1},
        \qquad u^{3^{v_3(|A|)}}=0.
$$
The linear term is a unit, so the nilpotence length after subtraction of the constant term forces all compatible characteristic-zero inertia traces. Each comes from a full system with nonzero projection of this $D$. As there, non-self-inverse residual characters force the principal pair of conductor $p^a$, the cubic quotient forces the type at three, and order $>4$ excludes a CM self-twist by the ratio of the two residual characters.

At two the factor $1-\rho$ removes the trivial and sign representations of the finite $S_3$, leaving only its standard representation. The local unramified principal series on first principal invariants contains this representation (along with the trivial one); the Steinberg representation up to unramified twist contains it alone. These exhaust the alternatives, since $\mathbf F_2^\times$ is trivial and the finite cuspidal type is sign. For a Steinberg factor the trace at a lift of arithmetic Frobenius at two is $\pm(2+1)$ in the 3-adic representation. On the residual semisimplification the trace is $\pm(\eta(2)-\eta(2)^{-1})$. This excludes Steinberg whenever $\eta(2)\ne\pm1$, proving the exact-level assertion. There is no inference that the binary standard component always comes from a 2-new form.

## 3. The precise Galois inputs

On the reference quotient the points $3[P'-c]$ with varied binary frame and varied pairing are indexed by $S_3$ and the three roots, with left Galois action on frames, usual Galois action on roots, and the commuting right frame changes. The sum over the three roots vanishes in the quotient using $1+\tau+\tau^2=0$. Projection by $1+\eta(-1)s$ contributes the scalar character $\chi$. These descriptions are surjections from permutation modules, so no independence of the full sets of points is presumed.

If $k\ne M$, the binary field and the root splitting field are linearly disjoint: a common nontrivial Galois subextension would identify the quadratic fields. Right multiplication by $1-\rho$ on the regular binary module leaves only copies of the left standard representation. Thus for $J$ not a cube the remaining constituents are copies of $\chi\otimes T_E\otimes V_J$, irreducible by the direct product. For a cube the chosen real root is fixed by the full group, so only $\chi\otimes T_E$ is needed. A full Hecke projection is Galois equivariant, and it is nonzero on the indicated $D$ for the chosen system.

If $k=M$, choose the convention for $\beta$ so that a Galois element of $G_M$ carrying the actual binary frame by $\rho^r$ has character value $\zeta_3^r$. On the cyclic translates of this frame write the $\rho,\tau$ eigenvalues as $\zeta_3^v,\zeta_3^w$. On $R$ both exponents are nonzero and $v+bw\ne0\bmod3$, so $v=bw$. The action on the chosen classes over $G_M$ is therefore through $\chi|_{G_M}(\alpha\beta^b)^{\pm1}$. This computation is before full projection; projecting may destroy a deck eigenline but is $G_M$-equivariant. The nonzero image consequently supplies at least one of these two characters, which suffice for the same central value. The argument makes no disjointness assumption between the two cubic extensions of $M$.

## 4. The degree-eight implication

Assume $k\ne M$ imaginary and $J$ not a cube. Put $L=kM$ and let $F$ be its real quadratic subfield. Let $\beta$ be a cubic character of $G_k$ cutting out the binary splitting field. Tensor induction for the two distinct index-two subgroups gives
$$
          \chi\otimes T_E\otimes V_J
             =\operatorname{Ind}_{L}^{\mathbf Q}\phi,\qquad
          \phi=\chi|_{G_L}\cdot\alpha|_{G_L}\cdot\beta|_{G_L}.
$$
Indeed the two subgroups have one double coset. Complex conjugation over $F$ inverts both cubic characters as both defining quadratic fields are imaginary. Their product restricts trivially to the idèles of $F$ by odd order. The rational quadratic factor is also trivial there by the norm. This is the required anticyclotomic condition over the totally real base, even with shared ramification.

Take cyclic base change $f_F$ to $F$; it is cuspidal, parallel weight two and non-CM, with trivial central character. Here one may use the standard quadratic base change theorem of Langlands and the large-image theorem for non-CM newforms (Ribet–Momose): restriction to a finite-index subgroup preserves the nonabelian connected derived image, ruling out both reducibility and dihedral type. The compatible systems of $f_F$ are the restrictions, by the unramified Hecke formula and Chebotarev. Thus (1) is the value at one of $L(f_F/L,\phi,s)$.

Apply [Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two*, Theorem A and §§0.4–0.10](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=3) to the form over $F$, using an auxiliary coefficient prime supplied by that theorem. We use its Selmer version, so no equality between the coefficient fields of the base change and the rational form is required.
Nonvanishing kills the Bloch–Kato spaces over $L$ of the restricted two-dimensional system twisted by $\phi$ and by its conjugate over $F$. After coefficient extension these are the spaces for the corresponding coefficient summand of the Tate module of $A_f$ by the compatibility just recalled. The rational points over the field cut out by $\phi$ on that summand inject by Kummer into the indicated Selmer spaces in the inverse character, which contradicts §3 and Frobenius reciprocity. Equivalently, take the $\phi$ and $\phi^{-1}$ pieces of the Kummer map after the finite Galois extension, and descend using restriction and corestriction in characteristic zero. The representation in §3 is rational and the full projected Mordell–Weil module is defined over the Hecke field; nonzero multiplicity of this rational representation persists at each embedding. Thus the same argument applies to every conjugate and at every required extension of the auxiliary coefficient embedding. In the cube case use the identical argument with quadratic extension $k/\mathbf Q$ and character $\beta\chi|_{G_k}$. For (2) use $M/\mathbf Q$ and the characters of §3. Neither of these last two applications requires real quadratic base change.

## 5. A positive sign

Assume the level is $9p^{2a}$ and $J$ is a cube in $\mathbf Q_3$. In (1) the Artin tensor $W=\chi\otimes T_E\otimes V_J$ is self-dual of determinant one. At each finite place except 3 the modular parameter is a pair of dual characters, so the local root number is one by the determinant formula for the pair tensored with $W$, including when the twists ramify. At infinity the four sign choices on the weight-two parameter likewise give product one. At three $V_J$ is locally $1\oplus\chi_{-3}$, and twisting the order-four cuspidal parameter by $\chi_{-3}$ preserves it: the residue norm character interchanges the two fourth-order characters of $\mathbf F_9^\times$ and an unramified quadratic twist is a self-twist. Thus the local tensor is two copies of a self-dual representation of determinant one, again giving sign one. The sign assertion for (2) is precisely the local calculation in §4 of the principal lift theorem, which applies to every cubic character inverted by conjugation, including a trivial one.
