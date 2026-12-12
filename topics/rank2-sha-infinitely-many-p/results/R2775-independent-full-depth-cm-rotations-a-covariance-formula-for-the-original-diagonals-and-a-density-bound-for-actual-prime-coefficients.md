# R2775 — Independent full-depth CM rotations, a covariance formula for the original diagonals, and a density bound for actual prime coefficients

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-independent-full-depth-cm-rotations-a-covariance-formula-for-the-original-diagonals-and-a-density-bound-for-actual-prime-coefficients.md)。以下保留全部证明正文。

# Independent full-depth CM rotations, a covariance formula for the original diagonals, and a density bound for actual prime coefficients

Let $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$, $B=E_{2025}$. Use the fixed old level $N$, strong regular pairs $(q,t)$, and the common field $M_0$ of all their $t$-adic $q$-new systems and all roots of unity from [the simultaneous cubic projection](../notes/2026-12-12-one-absolute-galois-element-projects-every-regular-tame-fold-onto-its-original-diagonal-across-all-large-study-primes.md). Fix the finite Galois old field $F$ containing $K$, the old ray and the finite twists in the progression projector. Define
$$
 E=M_0F\big(x^{1/t^a}:x\in F^\times,\ a\ge1,\ t\text{ retained}\big),
 \qquad T_t=\{v\in(\mathcal O_K\otimes\mathbf Z_t)^\times:v\bar v=1\}.
$$
For all sufficiently large study primes simultaneously, the image of $G_E$ on the original CM Tate modules contains
$$
                              \prod_{t\gg1} T_t^4.                         \tag{1}
$$
One can prescribe the fourth powers independently, at all depths, while fixing every constituent in the common new spectrum. In particular there is no loss of any principal-unit direction.

For a regular strong row $q$ at depth $m=t^h\mid q-1$ write
$$
        b_q=-\frac{a_q(B)}{(q+1)^2-a_q(B)^2}\,\ell_q(Q_q)\pmod m .
$$
This is the first Fourier coefficient of the integral old component of $F_q$. For any finite set of rows at the same $t$, a cubic orbit through **any** Frobenius $g$ over $F$ gives three good-prime readings $X_{i,k}$ of $F_{q_i}$, for $0\le k\le2$. The orbit can start with any prescribed good prime splitting in $F$ and a chosen prolongation. Put $U_i=\sum_k X_{i,k}/3$. Then
$$
 \boxed{\quad \frac13\sum_{k=0}^2 (X_{i,k}-U_i)(X_{j,k}-U_j)
                  =2\det(\rho_B(g))\, b_{q_i} b_{q_j}\pmod {t^h}.\quad}   \tag{2}
$$
The determinant is a known unit, equal to the base prime modulo $m$ when $g$ is its arithmetic Frobenius. Only true good-prime Fourier coefficients occur in the left side. The linear analogue with the three corresponding actual $B$-traces in place of the second centered factor yields $2\det(\rho_B(g)) b_{q_i}$ with its sign.

There is also a pointwise bound on how often new-spectrum and external radical data can determine these readings. Choose one regular row at each of finitely many distinct retained $t$, with $e_t=v_t(b_q)<h_t$, and put $k_t=h_t-e_t$. Choose any nonempty finite Frobenius condition in $E$ over the strong field $F$, and any prescribed value for each row depending on a finite quotient from that field. For marked primes, equivalently degree-one primes of $F$, the relative density on this condition for which **all** the actual $a_s(F_q)$ equal their respective prescribed values modulo $t^{h_t}$ is at most
$$
 \prod_t \min\left(1,\
  \frac{2\gcd(4,t-\epsilon_t)t^{\lfloor k_t/2\rfloor}}
       {(t-\epsilon_t)t^{k_t-1}}\right),
       \qquad \epsilon_t=\left(\frac{-3}{t}\right).                       \tag{3}
$$
Use conjugacy-invariant conditions for unmarked prime densities; the same bound holds on the corresponding rational strong primes when the conditions and prescribed values descend. At the first visible digit this is at most $8/(t-\epsilon_t)$ for each study prime. At every depth it is $O(t^{-\lceil k_t/2\rceil})$ per prime. If the proposed trace value has nonzero quadratic discriminant modulo $t$ after the fixed new contribution and the factor $b_q$ have been removed, the numerator in its factor is at most $2\gcd(4,t-\epsilon_t)$, without the power $t^{\lfloor k_t/2\rfloor}$. At the self-regular rows of [the triangular matrix](../notes/2026-12-12-an-infinite-triangular-matrix-of-actual-angular-coefficients-with-every-diagonal-equal-to-the-original-coefficient.md) one has $b_q=c(t)/3$. Thus the number of digits in (3) is measured from the actual original coefficient at those rows.

## No quadratic anticyclotomic constituent in the new congruence kernels

Write $\chi_K$ for the quadratic character of $K$. We first prove that this one-dimensional character does not occur as a composition factor of the congruence kernels, in the characteristic $l$ of any of the large study systems used to define $M_0$. Discard finitely many small $l$ from the definition at the outset, as in the common projection.

For an absolutely irreducible residual regular new system the projective image is $\operatorname{PSL}_2(k)$ or $\operatorname{PGL}_2(k)$ in characteristic $l>5$: its inertia at the level prime contains an element of projective order $l$ by optimal level and weight and the old regularity test. Over the algebraic closure the endomorphism representation restricted to the special linear subgroup has the scalar line and its irreducible three-dimensional traceless complement. For instance the three weight vectors in $\mathfrak{sl}_2$ are linked by the two elementary unipotent subgroups, and the diagonal weights are distinct for $|k|\ge7$. The scalar line is trivial globally. Restriction of coefficient scalars gives Frobenius twists of these same factors. Thus $\chi_K$ does not occur.

For a reducible residual system write $\chi_1,\chi_2$ for its global semisimple characters. They restrict on inertia at $l$, in some order, to $1,\omega_l$, with $\omega_l$ the residual cyclotomic character. Indeed the system is finite flat of weight two at $l$, as the level is prime to $l$. Its two global characters have niveau one on inertia: Frobenius fixes the tame inertia value for a one-dimensional character of the decomposition group. The finite-flat weight-two inertia weights are zero or one, and the determinant is cyclotomic on inertia, giving precisely the indicated pair. This also follows from the ordinary and niveau-two alternatives of the weight theorem. [Edixhoven, The weight in Serre's conjectures on modular forms](https://websites.math.leidenuniv.nl/edixhoven/public_html_rennes/publications/weight.html). The factors of the endomorphism module are two trivial characters and the ratios $\chi_1/\chi_2$, $\chi_2/\chi_1$. Each ratio is ramified at $l$, while $\chi_K$ is unramified there. This reasoning applies also to a nonsplit triangular reduction.

Take any finite combination of finite representation levels and a finite cyclotomic level in $M_0$. Keep the cyclotomic factor throughout. From full reduction modulo a coefficient uniformizer to the residual semisimplification the possible triangular kernels have composition factors belonging to one of the two ratios above. Above full reduction, the successive kernels modulo powers of the uniformizer embed, by $1+\varpi^n X\mapsto X\bmod\varpi$, into the additive residual endomorphism modules, with conjugation the residual conjugation. For a subdirect product impose these finite filtrations successively, one constituent at a time. Their intersections and projections are submodules, so all the resulting elementary abelian layers in characteristic $l$ have no $\chi_K$ factor. This argument is valid with ramified coefficient fields and with different study characteristics in one finite compositum.

## The full rotation image

Over $K$ use the actual residue and $l$-adic CM character $\alpha_l$ of $B$ and form the anti-invariant ratio $\alpha_l/\bar\alpha_l$. At every retained $l$ the local units above $l$ give the whole of $T_l$ under this ratio. In the split case take the two components; in the unramified quadratic case the image of units under $v/\bar v$ is the norm-one group by Hilbert 90, adjusting the valuation of a preimage by a rational uniformizer. At other good study characteristics inertia over $l$ acts trivially. CM reciprocity and compactness therefore give the joint image $\prod_l T_l$. Its field $L/K$ is Galois over $\mathbf Q$, with complex conjugation acting by inversion.

Let a finite Galois common subfield of $L$ and $M_0$ containing $K$ have relative group $D$ over $K$. It is abelian, and the action of $G_{\mathbf Q}$ on it is through $\chi_K$, by inversion outside $K$. In any finite-level realization on the $M_0$ side, the kernels towards the residual semisimple and cyclotomic fields fix $K$ (include $K$ in the cyclotomic factor). Their image lies in $D$. A nonzero elementary abelian layer in its image would give a $\chi_K$ composition factor in that characteristic: filter the image by the images of the same normal kernels and take a nonzero successive quotient. The previous section excludes this in every characteristic that occurs. Hence the finite common quotient already factors through the residual semisimple and cyclotomic fields.

Every solvable quotient at this last stage has commutator of exponent at most two. To recall the group argument, take the subgroup fixing all abelian coordinates and landing in the special linear groups in the large coordinates. The quotient by this subgroup is abelian and it projects onto each special linear group, since it contains the commutator. Modulo its intersection with the product of scalar centers it is a subdirect product of nonabelian simple groups, hence a product of diagonal simple blocks. Its stable derived subgroup surjects onto those blocks and the remaining center has exponent two. This argument at the residual semisimple stage places no restriction on the primes dividing the order of a solvable quotient. In the common quotient the squares of all elements of $D$ are commutators with complex conjugation. Thus $D$ has exponent dividing four.

It follows that the simultaneous ratio image over $M_0$ contains $\prod T_l^4$. Adding $F$ reduces that image by finite index. Its intersection with the product of fourth powers is open in that product, so it contains the whole product of fourth powers outside a finite list of coordinates, with the identity at the omitted ones. On $G_{M_0F}$ the true CM scalars have norm one, since their determinants are cyclotomic. There the ratio is their square. The group of actual scalars contains its squares, so it contains the stated product as well.

Finally put $B_0=M_0F$. Its compositum with the full CM tower and its compositum with the stated radical tower are disjoint over $B_0$. Both are Galois over $F$. On the relative CM group conjugation by $G_F$ is trivial, by restriction to the CM tower abelian over $F$. The relative radical group is abelian with its $t$-primary component acted on by the cyclotomic character: the radicands are in $F$ and all roots of unity are in $B_0$. At every sufficiently large $t$ there is an element of $G_F$ with cyclotomic character different from one modulo $t$. A nonzero finite common quotient in that component is therefore impossible. Taking finite stages proves the disjointness and (1).

## A calculation on any old Frobenius fiber

Fix a finite number of rows and their depths. For a strong Frobenius $g\in G_F$ write $u=\alpha_t(g)$ and $n=u\bar u=\det\rho_B(g)$ at the study prime in question. Lift $F_q$ modulo $m$ using the integral old and new decomposition. On the progression projector $f^*$ all old twists have the same trace as $B$ on $G_F$. Its first coefficient is one and that of $V_q f^*$ is zero. The trace of any Galois element on each new constituent defines the usual good Hecke operator after taking sufficiently deep finite quotients to absorb the fixed eigenbasis denominators. Thus for any lift of a relative rotation $\eta\in T_t^4$ in (1),
$$
           a_1(\mathcal T(\eta g)F_q)
                    =U_q(g)+b_q(\eta u+\eta^{-1}\bar u)\pmod m,          \tag{4}
$$
where $U_q(g)$ is the new first-coefficient reading and is constant on this entire fiber. Here $\mathcal T$ uses a group lift of $\eta$ on the left. Choosing deep enough finite quotients makes (4) an identity of actual good-prime readings by Chebotarev; the lift need not be a rational Frobenius at infinite level. Any finite Frobenius conditions and predicted values from $E$ persist throughout the rotations.

Take for $\eta$ the three cubic roots of unity, all fourth powers. Their sum and the sum of their squares vanish. The three traces in parentheses therefore have mean zero and mean square $2n$. This proves (2) and the signed linear assertion, with no division by $t$. An arbitrary base prime good for the chosen levels can serve for $k=0$; Chebotarev provides the two companion prime readings at every required finite precision.

For (3) apply (4) over each fixed finite-quotient fiber by Haar measure, conditioning first on restriction to $E$ and allowing independent rotations at the retained study primes. Equivalently average over the uniform finite product of the fourth-power rotation groups at the needed precision before averaging over the ambient group. All conditions and predictions in the statement are constant under these translations. Once a target value has passed the necessary congruence modulo $t^{e_t}$, division by $b_q$ after removing its $t^{e_t}$ factor leaves a prescribed trace modulo $t^{k_t}$. The fourth-power group at this depth has order
$$
       (t-\epsilon_t)t^{k_t-1}/\gcd(4,t-\epsilon_t),
$$
since the norm-one group is cyclic at each split or unramified inert odd prime power. In a split torus read its first component, and in the inert case work in the unramified quadratic ring. The scalar $x=\eta u$ has fixed norm $n$. For any one solution $x_0$ to the trace condition, every other has
$$
                     (x-x_0)(x-\bar x_0)=0\bmod t^{k_t},
$$
using a common norm and trace modulo this power. In the split case the statement is read in the first component. Hence $x$ agrees with $x_0$ or $\bar x_0$ modulo $t^{\lceil k_t/2\rceil}$. A specified point on a norm coset at that depth has at most $t^{\lfloor k_t/2\rfloor}$ lifts in the same coset, also in the inert case since the principal norm-one group has rank one. If the two roots are distinct modulo $t$, one of the factors is a unit and there are at most two solutions at full depth. Dividing by the rotation group order and using independent rotations proves (3). Haar probabilities for the resulting finite conjugacy conditions are the claimed prime densities.

The covariance and the density loss quantify exactly the variation furnished by a nonzero original coefficient on a calibrated row. They do not establish such variation unconditionally at infinitely many study primes.
