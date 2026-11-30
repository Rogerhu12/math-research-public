# The finite Miller value as a specified singular residue and a physical Bockstein

**已证明。** 对任意固定精度 $p^a$，可在同一原辅助射线上保留完整 inverse Miller 值，并以该值指定一条全域参考类在 $q$ 的奇异留数。新类在研究素数处严格为零，在 $q$ 外没有奇异支撑。其模 $p$ 的物理权四连接同态在 $q$ 读回原 Miller 留数，比例正是 $a_q(h_1)/p\bmod p$。

Let $E=E_{137}$, $A_a=E[p^a]$, $a\ge2$, $M_a=A_a(1)$ and $N_a=A_a^\vee=\operatorname{Hom}(A_a,\mathbf Z/p^a)$. Thus $N_a$ is the Cartier dual of $M_a$. Use [the original full inverse-label orbit norm](R1082-the-actual-second-division-orbit-norm-lift-and-remaining-weight-four-obstruction.md), with the fixed Weil, Gaussian and prime-to-$p$ isogeny identifications. Write $Z_a\in H^1(\mathbf Q,A_a)$ for that class. The auxiliary prime is chosen below before forming $Z_a$ and its complete two CM divisors. Set $\Sigma=\{2,137,p,\infty\}$. At $q$ let $Q_q^{(2)}$ denote the degree-two unramified extension of $\mathbf Q_q$, and use arithmetic Frobenius.

### Simultaneous control of the full old dual group

Use the notation $A_0,B$ of [the physical two-sign order and auxiliary ray](R1082-weight-four-two-sign-order-and-the-auxiliary-miller-ray.md) for the prime-to-$p$ base and the combined finite Gaussian/physical matrix field at depth $a$. Put $F=A_0(A_a,\mu_{p^a})$, so $F\subset B$. Write
$$
              Y_a=H^1(G_{\mathbf Q,\Sigma},N_a).
$$
This is finite. Choose cocycle representatives for generators and adjoin to $F$ all the corresponding affine splitting fields, obtaining $F_Y$. The translations over $F$ form a subgroup of a finite direct sum of copies of $N_a$. The conjugation action on these translations is the original linear action, since the translations themselves commute.

Choose at $p$ a tame Gaussian inertia element acting on $E[p]$ by a scalar $s$ generating $\mathbf F_p^\times$. It fixes the auxiliary prime-to-$p$-level fields unramified at $p$, and acts by $s^2$ on $\mu_p$. Take the prime-to-$p$ part of a lift in the joint finite Galois group over $A_0$, in the sense of the preceding proof (a prime-to-$p$ order lift **of the specified element on** $A_0$). On $A_a$ and on the raw physical matrix it acts exactly by the scalar Teichmüller units $[s]$ and $[s]^3$. Indeed a prime-to-$p$ order matrix reducing to a scalar has that unique scalar lift, by the simple roots of the corresponding order polynomial. It therefore acts trivially by conjugation on $\operatorname{Gal}(B/F)$, and by $[s]^{-1}$ on all translations over $F$ of the dual affine fields. Hence $F_Y\cap B=F$. In the first division field of the fixed point $P$ the translation action is $s$ instead. This component also has zero intersection over $F$ with the joint group having the other two actions. Concretely the two translation modules split under their distinct prime-to-$p$ scalar eigenspaces. In the additional prospective common quotient with $B/F$, all translations with nontrivial scalar eigenvalue map to zero. The first division group of $P$ over $F$ remains the entire $E[p]$ by the same scalar comparison with the Gaussian congruence kernel over $A_0$.

Start with the old Frobenius prescription on $A_0$ and take the prime-to-$p$ part $g_0$ of a lift in the combined finite image including all the dual cocycles. Its action squares to one on $A_a$ and $N_a$. Therefore its square on every corresponding affine representation is a $p$-power translation of prime-to-$p$ order, hence the identity. The physical trace corrections over $F$ from the preceding result extend while fixing $F_Y$, by the intersection just proved. Preserve the choices for $P$ and for the independent $7$-inertia of the two original Gaussian numbers. The dual fields add no ramification at $7$ apart from the fixed prime-to-$p$ base. Use $\tau=pu\bmod p^a$ with $u\in(\mathbf Z/p^{a-1})^\times$ in the physical trace condition. Chebotarev and the same finite torsion-translate exclusions give infinitely many admissible $q$ for this fixed $p,a,u$. On $Q_q^{(2)}$ every class of $Y_a$ has trivial unramified Frobenius evaluation. Restriction from $\mathbf Q_q$ is injective since $2$ is a unit. Thus $\operatorname{loc}_q Y_a=0$ as well.

### The global class with the actual singular residue

The full inverse Miller orbit class is unramified at $q$. Its degree-two evaluation
$$
                z_{a,q}=Z_a(\mathrm{Fr}_q^2)
$$
has exact order $p^a$ by the two exceptional signed torsion labels and the nonpower of $A_q^-$. This value is well defined on $Q_q^{(2)}$ since $\mathrm{Fr}_q^2=1$ on $A_a$. Descent of $Z_a$ makes $z_{a,q}$ fixed by $\mathrm{Fr}_q$. The map $\mu_{p^a}\to M_a$, $t\mapsto z_{a,q}\otimes t$, is consequently $G_{\mathbf Q_q}$-equivariant. Let $\delta_{a,q}$ be the image of the Kummer class of the uniformizer $q$. In the singular quotient $H^1(\mathbf Q_q,M_a)/H^1_{\rm ur}$ its residue is exactly $z_{a,q}$.

Impose the zero condition at every place in $\Sigma$ and the unramified condition elsewhere on $M_a$. Its Cartier-dual Selmer group is $Y_a$, since the dual condition on $\Sigma$ is unrestricted and unramified subgroups are exact orthogonal complements at good primes. Allow all of $H^1$ at $q$ while keeping all other conditions. The image in the singular quotient is the annihilator of the localizations of the old dual Selmer group. This is the change-of-conditions form of Poitou–Tate duality, [Mazur–Rubin, *Kolyvagin Systems*, Theorem 2.3.4](https://doi.org/10.1090/memo/0799). Since these localizations are zero, there exists
$$
        Y_{a,q}\in H^1(\mathbf Q,M_a),\qquad
        \partial_qY_{a,q}=z_{a,q}.
$$
It is strict at $\Sigma$ and unramified at every other good prime. Its class modulo the original strict Selmer group is uniquely specified by this residue. Its unramified component at $q$ is unrestricted. The global representative has exact order $p^a$. This construction changes the target by one genuine Tate twist as it changes finite evaluation to singular residue. It does not turn a translate of the original divisor into a singular class with the original coefficient.

### The physical obstruction in that precise direction

Let $y$ be the reduction of $Y_{a,q}$ and use the physical extension of $M_1$ supplied by $T_h\chi_{137}/p^2$. Write $\beta_h$ for its connecting homomorphism. Write $F=\rho_h(\mathrm{Fr}_q)$ in the following matrix calculation and $Q=q^2$. At the chosen primes $\chi_{137}(q)=-1$, $q=-1\bmod p^a$ and
$$
     F^2-1=pu F\bmod p^a .
$$
The quadratic twist squares out over $Q_q^{(2)}$. The singular residue target of the physical lattice there has Frobenius action $Q^{-1}F^2$, since the tame residue strips a Tate twist. Thus for $a\ge2$ any physical first-order lift of the singular residue must be killed by $(Q^{-1}F^2-1)/p=u\bar F$ on reduction. This matrix is invertible. More precisely, in the residue identification of local $H^2$ with residue-field $H^1$ in degree one lower,
$$
       \operatorname{resid}\bigl(\beta_h y|_{Q_q^{(2)}}\bigr)
        = u\bar F\,\bar z_{a,q}=u\,\bar z_{a,q}\ne0 .
$$
Here use the inhomogeneous connecting cocycle $(g\widetilde y(h)-\widetilde y(gh)+\widetilde y(g))/p$ and the residue convention in which an unramified class cupped on the right with the uniformizer has its Frobenius evaluation as residue. For example applying the tame relation $F_Q\sigma F_Q^{-1}=\sigma^Q$ to a lift of the cocycle produces $(Q^{-1}\rho(F_Q)-1)\widetilde z/p$ in this convention. The unramified part at $q$ contributes zero by the residue field's cohomological dimension. Finally $\bar F=\rho_{E[p]}(\mathrm{Fr}_q)\chi_{137}(q)q=\rho_{E[p]}(\mathrm{Fr}_q)$ and $\bar z_{a,q}$ is fixed by this matrix. Both halves of the original inverse-label evaluation have therefore survived in the obstructed direction. With the simultaneous opposite residue convention both displayed identifications change sign.

The reference Bockstein of $y$ vanishes by the actual global reference lift. The physical Bockstein is zero locally at $\Sigma$ because $y$ is strict. It is zero at every good place outside $q$ because the physical lattice and $y$ are both unramified. Hence its sole rational place of nonzero localization is the prescribed $q$. The result is independent of the allowed representative modulo the old strict Selmer group at depth $a$. The resulting nonzero class is a Bockstein with a prescribed singular residue; the construction supplies no identification with an original Heegner derivative satisfying its Euler relations.
