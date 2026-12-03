# R61 — The original elliptic-logarithm pairing is nonzero on every even cone

Let $o$ be the actual supported Gaussian square center and $C$ a cyclic subgroup of its elliptic curve $E_o$ of order $p^n$ at a good inert $p$. Denote by $x_C$ the actual marked quotient, retaining the full tame data of a fixed R59 refinement. Use either of the fixed elliptic maps $\Phi$ of R59 and put $P_C=\Phi(x_C)\in E_d(\overline{\mathbf Q})$, $P_0=\Phi(o)$. The argument applies to each fixed nonconstant map obtained from an elliptic modular parametrization with $a_p=0$ by the indicated prime-to-$p$ cyclic degeneracies. A fixed algebraic invariant differential $\omega_d$ defines the logarithm below. For $n>0$ even write
$$ r_C=F(t_C)B(t_C)=\operatorname{Res}_{t_C}\omega $$
for the actual R37 residue on the supported disk, with all markings as there. Fix any first line $A\subset E_o[p]$ and sum over $C[p]=A$.

**Theorem.** Outside a finite set of original inert primes, simultaneously for every even $n\ge2$ and every $A$ the scalar
$$
       L_{n,A}=\sum_{C[p]=A,\ |C|=p^n}
            r_C\log_{E_d,\omega_d}(P_C-P_0) \quad\hbox{is nonzero}.          \tag{1}
$$
For fixed $p,A$ these scalars for distinct positive even $n$ are linearly independent over $\overline{\mathbf Q}$ in the chosen $p$-adic embedding. The span of the actual points on each such cone, modulo torsion and over $I=\mathbf Q(i)=\mathrm{End}^0(E_d)$, contains the full irreducible representation of the cyclic $p$-group of dimension $\varphi(p^{n-1})$. The two original elliptic maps satisfy the conclusions for the same sufficiently large $p$.

### Uniform heights of the actual quotient points

Set $e_n=(p+1)p^{n-1}$ and $l_n=p(1-p^{-n})/(p^2-1)$. The **stable** Faltings heights satisfy
$$
       h_F(E_o/C)-h_F(E_o)=(n/2-l_n)\log p .                              \tag{2}
$$
Here $E_o$ is the fixed $E_b$ of the original square, independent of $p,n$. To check (2) take a number field of definition of the arrow and enlarge it to give everywhere good reduction to both curves, possible since these CM curves have integral $j$. The isogeny pulls the invariant differential lattice of the target into that of the source. Away from $p$ the differential index is zero, since the dual composite is $[p^n]$. At every embedding into $\overline{\mathbf Q}_p$ the normalized valuation of the differential multiplier is exactly $l_n$ by the actual primitive-frame computation of R31. In detail, $E_o=E_b$ is defined over $\mathbf Q$, a field embedding maps $C$ to another cyclic subgroup of the same order, and R31 computes this valuation for **every** such subgroup. The primitive short differentials of R31 are Néron generators there: the square short model and its target have unit discriminants at the good $p$ (the latter discriminant differs from the square constant by the unit $1-z_b(t_C)$). Changes to integral minimal frames are units. The assertion therefore applies to every prime above $p$ in the auxiliary field. The index of the inclusion, in log norm divided by the degree of that field, is $l_n\log p$. On complex fibers the $L^2$-norm of the pulled-back differential is $p^{n/2}$ times the target norm, by the degree of the isogeny. Substitution into the Arakelov degree of the Hodge lattice gives (2), with the finite index subtracted and the archimedean half-log-degree added.

In particular, uniformly for $n\ge1$ and large $p$,
$$                     h(j(E_o/C))\asymp n\log p .                           \tag{3}
$$
For clarity Silverman's comparison, in the everywhere semistable model, is $|h(j)/12-h_F|\le\tfrac12\log(1+h(j))+O(1)$ with an absolute constant for the chosen metric. One can also see the needed inequalities from the fundamental domain: since $j$ is integral, its height is the average of $\log^+|j(\tau)|$ at the archimedean embeddings. With everywhere good reduction $12h_F$ is the average of $-\log(|\Delta(\tau)|(\operatorname{Im}\tau)^6)$ up to a single constant. The sum $\log^+|j(\tau)|+\log|\Delta(\tau)|$ is bounded there by compactness away from the cusp and the leading $q^{-1},q$ terms at the cusp. Also $\operatorname{Im}\tau\ge\sqrt3/2$ and $\operatorname{Im}\tau\ll 1+\log^+|j(\tau)|$, so Jensen's inequality bounds the average of its logarithm by $O(1)+\log(1+h(j))$. Finally $l_n\le p/(p^2-1)$, which proves (3) with constants independent of the line, depth, and large prime. [Löbrich, Proposition 3.1, quoting Silverman's Proposition 2.1](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.980.pdf).

The two positive-degree bundles $j^*\mathcal O(1)$ and $\Phi^*\mathcal L$ on the fixed compact connected modular curve give comparable heights with additive constants; $\mathcal L$ is any symmetric ample bundle defining a Néron–Tate height on $E_d$. Indeed sufficiently large tensor powers of either bundle divided by the other have positive degree and so are ample; the associated heights are bounded below, and the height machine is functorial and additive up to a bounded term. The finitely many components and their scalar transports cause no uniformity issue. There are consequently constants $c,C>0$ independent of $p,n,C'$ such that for all large $p$, all $n\ge1$ and all cyclic $C'$ of order $p^n$,
$$       c n\log p \ \le\ \widehat h(P_{C'})\ \le\ C n\log p .              \tag{4}
$$
The lower estimate uses nonconstancy of $\Phi$. At depth zero there are only the fixed centers with bounded height.

### The top cyclic constituent really occurs in the elliptic points

Fix a number field $D$ containing the original tame data, all chosen maps and the endomorphisms of both elliptic curves. Exclude primes ramified in $D$. At the chosen place above an inert $p$, CM Lubin–Tate inertia on $T_pE_o$ has the full image $\mathcal O_{I_p}^\times$, as used and proved in R38; extension of the base by unramified tame data does not shrink inertia. Under $T_pE_o\simeq\mathcal O_{I_p}$, primitive cyclic subgroups of order $p^n$ are primitive generators modulo $(\mathbf Z/p^n)^\times$. The free transitive directional action has quotient
$$ \mathcal O_{I_p}^\times/\bigl(\mathbf Z_p^\times(1+p^n\mathcal O_{I_p})\bigr).
$$
Its map to first lines has kernel $G_n$ cyclic of order $p^{n-1}$: applying the logarithm on principal units identifies this quotient part with $p\mathcal O_{I_p}/(p\mathbf Z_p+p^n\mathcal O_{I_p})$. Thus the $A$-cone is a $G_n$-torsor. The last subgroup $J_n=\ker(G_n\to G_{n-1})$ has order $p$ for $n\ge2$ and runs exactly through the $p$ siblings of a prefix. All root tame marks and $P_0$ are fixed by this action. On the orbit of points $P_C$ the action is induced by genuine Galois action; different lifts in inertia give the same point since they carry the cyclic subgroup and the root tame labels in the same way. It is $I$-linear on the point span modulo torsion since $D$ contains the endomorphisms. This Galois action is on the points, not on formal coefficients in a later extension of scalars.

The group image of a nonreturn sum at any intermediate vertex is minus the image of the genuine return, since the full $p$-sum is the zero morphism into $E_d$ and scalar returns preserve its cyclic tame data, as in R59. Hence for the $p$ children $C$ of any given odd prefix the points satisfy
$$                      \sum_{\rm siblings} P_C=-P_{\rm grandparent}.        \tag{5}
$$
If the top constituent of the cone point map were zero, then $P_C$ would be fixed by $J_n$ modulo torsion. All siblings would have the same class, and (5) would imply $pP_C=-P_{\rm grandparent}$ modulo torsion. This is impossible by (4) and quadraticity of $\widehat h$, using $p^2c n>C(n-2)$ for $n\ge4$ and using the fixed root at $n=2$. The inequalities hold simultaneously for all even $n$ for all sufficiently large $p$.

More explicitly, use the permutation basis of $U_n=I[\{C:C[p]=A,\ |C|=p^n\}]$ and map $[C]\mapsto P_C-P_0$ into $E_d(\overline{\mathbf Q})\otimes_{\mathbf Z}\mathbf Q$, an $I$-vector space. After any choice of one base vertex the module is the regular $I[G_n]$. The idempotent $e=1-|J_n|^{-1}\sum_{h\in J_n}h$ picks out exactly its characters of order $p^{n-1}$. Its image over $I$ is irreducible, as $\mathbf Q(i)\cap\mathbf Q(\mu_{p^{n-1}})=\mathbf Q$: the respective extensions are ramified at disjoint sets of finite primes, and the quadratic subfield $I$ ramifies at $2$. Equation (5) and (4) show the map on this irreducible module is nonzero, and therefore injective. This proves the stated rank bound. The choice of $P_C-P_0$ or $P_C$ is immaterial on this constituent.

### The actual algebraic coefficients and the logarithms

Every $r_C$ is algebraic, as in R38: on even depth $n=2h$ it equals $(-p)^{-h}\lambda_C F(t_C)$ in the actual isogeny frame. It is nonzero with
$$ v_p(r_C)=l_n-n/2+4/e_n .                                                    \tag{6}$$
The original residue identity on each forward branch is $\sum_{\rm siblings}r_C=-r_{\rm grandparent}$ by R37. The coefficient vector $r=\sum r_C[C]\in U_n\otimes_I\overline{\mathbf Q}$ has $er\ne0$. Indeed $er=0$ would make its coordinates constant on all siblings. At $n=2$ their sum is zero since the root residue vanishes; (6) excludes a zero child. At $n\ge4$ equality to $-r_{\rm grandparent}/p$ is excluded by the valuation difference
$$
 \left(l_n-n/2+4/e_n\right)-
 \left(l_{n-2}-n/2+4/e_{n-2}\right)
        =\frac{p+1-4(p^2-1)}{e_n}\ne0 .
$$
This is a coefficient computation in a permutation basis, without treating the $r_C$ as fixed by their actual number-field Galois automorphisms.

The injectivity on $eU_n$ survives extension of coefficients from $I$ to $\overline{\mathbf Q}$, using the embedding of $I$ given by the action on the invariant differential. The $1-e$ part maps to $J_n$-fixed points in the scalar-extended representation and cannot cancel a nonzero $e$ part. Finally, on the finite-dimensional $I$-span of the indicated algebraic points modulo torsion, elliptic logarithms introduce no further $\overline{\mathbf Q}$-linear relations. Indeed choose an $I$-basis of that span represented after clearing denominators by algebraic points, and multiply by one integer putting them into the formal exponential range at $p$. Their logarithms are linearly independent over $I$ by the torsion kernel of the logarithm and the endomorphism action. Fuchs–Pham, Theorem 2.2, makes them independent over $\operatorname{End}_{\overline{\mathbf Q}}(\operatorname{Lie}E_d)=\overline{\mathbf Q}$. Undo the common integer and use $\overline{\mathbf Q}$-linearity. This proves (1). [Fuchs–Pham, *Some applications of the $p$-adic analytic subgroup theorem*, Theorem 2.2](https://hrcak.srce.hr/file/250856).

For a relation across finitely many even levels in a fixed cone take the largest level with nonzero scalar. Regard lower-level points inside the action lifted from $G_n$ on all levels. The subgroup $J_n$ fixes them all. Its top idempotent annihilates those point vectors after formal extension of scalars, while the largest-level term has the nonzero component just proved. The same logarithm argument rules out the relation.

The elliptic primitive $\log_{E_d,\omega_d}(\Phi(y)-P_0)$ is regular at the even nodes and is normalized as in R59. The local double index with the logarithmic primitive of $\omega$ there is $-r_C\log_{E_d,\omega_d}(P_C-P_0)$. Thus (1) is the actual contribution of that cone to the even part of this global elliptic test, with this sign. A complete-shell sum also includes the other first cones; their point vectors can be related by the prime-to-$p$ angular subgroup. The cone proof does not remove that possible cancellation or determine the outer boundary of the original $I_*$.