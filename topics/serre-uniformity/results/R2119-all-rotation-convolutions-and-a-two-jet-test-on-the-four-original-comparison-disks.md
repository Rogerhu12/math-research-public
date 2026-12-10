# All rotation convolutions and a two-jet test on the four original comparison disks

**状态：已证明。** 对每个比较素数给出有限剩余域上的充分排除判据、重数至多二的判据及实际大素指标必需同余；没有断言这些判据对所有大素数均非退化。

Use the [primitive Heegner quotient](R2119-a-primitive-heegner-quotient-with-exact-chabauty-rank-on-the-four-original-comparison-curves.md) and the [single-disk theorem](R2119-one-ramified-prime-residue-disk-for-all-original-points-in-each-fixed-full-cm-comparison.md) with all their actual markings. Thus $d=19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, $p>37$ inert in $k$ and prime to $6d$, $n=p+1$, $H/k$ the ring class field of conductor $p$ and $C=\langle\sigma\rangle$ its group. Write $A=A_d$, $X=X_A^1(6p)$ and $O=(A,\mathrm{id})$. Choose the label $U$ fixed by a complex conjugation $c$, and identify $\sigma^jU$ with $j\in\mathbf Z/n$. Write $h_j$ for the actual isogeny-neighbor maps on the binary orientation quotient $X^\circ$ with target $M:y^2=x^3+(3d)^3$. At $d$ use the good target
$$
 M_*:Y^2=X^3+27,\qquad X=x/d,\quad Y=y/(d\sqrt d).
$$
Use the invariant differential $dX/(2Y)$, writing $\log$ for its abelian logarithm. In the common source chart $y^2=x^3+a_A x+t$ with transported labels write
$$
 L_j(t)=\log h_j(t),\qquad
 u_j=L_j'(0),\quad v_j=L_j(0)/d,\quad w_j=L_j''(0)/2
$$
after the target change. Here $t_A=\sqrt d\,b_A$ and the required points have $t=\sqrt d\,b$, $b\in\mathbf Z_d$. All $u_j,v_j,w_j$ are integral in a finite unramified extension, with $u_j$ units. Form $U_1,V_0,W_2$ with these coefficients in order, e.g. $U_1=\sum_j u_j Z^j$, in the ring modulo $Z^n-1$. In its reduction over $\overline{\mathbf F}_d$ set
$$
                P=\overline{U_1 V_0},\qquad Q=\overline{U_1 W_2}.
$$
These are **cyclic products**, not entrywise products. Keep the entire ring, including nilpotents if $d\mid n$.

**Theorem.** The reference $b_A$ is a unit. Every original rational point, moved as in the single-disk theorem, satisfies either $b=b_A$ or
$$
                             P=\bar b\,\bar b_A Q.                    \tag{1}
$$
Thus if $P\notin\mathbf F_d Q$ all the original invariants equal $j(A)$. If $Q\ne0$, there is at most **one** additional parameter in $\mathbf Z_d$, so at most one additional rational invariant. The latter bound uses the exact analytic equations, not just reduction. For fixed $d$ and all sufficiently large $p$, a nontrivial perfect power $B_r=Z_0^p>1$ of [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) with large prime index $r$ requires
$$
           P=\lambda Q,\qquad \lambda\in\mathbf F_d^\times,\qquad
           \lambda^2=\bar b_A^4\, (r/n_0)^2\bmod d,                  \tag{2}
$$
where the fixed reference Mordell point is $n_0G_d$ as in [R1335](R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md); $d\nmid n_0$. In particular $P=0,\ Q\ne0$ also excludes these large prime indices. When $Q\ne0$ at most one sufficiently large positive prime index can work at this $p$. All these tests use just the first two derivatives and the constant logarithm to precision $d^2$, with no Mordell–Weil basis search in the moving field.

## A convolution before reduction, for all characters

Let $x\in X^\circ(\mathbf Q)$. Its neighbors are the conjugates of $h_0(x)\in M(H)^c$. For any finite prime, in one embedding let $L(x)$ have as coefficients the elliptic logarithms of these neighbors, in the cyclic ring of order $n$ in characteristic zero. A common change of invariant differential scales the whole array. Write $*$ for the algebra-linear involution $Z\mapsto Z^{-1}$. We have
$$
                    L(x)L(O)^*-L(O)L(x)^*=0 .                      \tag{3}
$$
Here $O$ also denotes its image in the quotient. Indeed consider a non-self-inverse character $\chi$ and its inverse. If the $\chi$-projection of $h_0(O)$ is zero in $M(H)\otimes\overline{\mathbf Q}$, both projections vanish by $c$, so both corresponding reference logarithms vanish. Otherwise the same conductor-$p$ Heegner argument used in the primitive quotient theorem gives multiplicity one at this $\chi$. In detail the actual CM neighbor under the genus-one modular quotient differs after isogeny, nonzero rational scaling and a common sign only by a constant, killed at nontrivial $\chi$. The point field is still $H$; $\mathbf Q(\zeta_3)$ is absent from $H$ and hence from $H^{\ker\chi}$. With the cyclotomic integer ring for the order of $\chi$, [J. Nekovář, *The Euler system method for CM points on Shimura curves* (2007), Theorem 3.2](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf#page=19) applies to the nonzero projection. This use requires no lower bound on character order and no assertion of nonvanishing for every imprimitive character.

The two projected algebraic points at $\chi$ are therefore proportional over $\overline{\mathbf Q}$, and the same scalar works for the inverse projection by applying $c$ to the points but not the coefficient field. Applying the logarithm linearly gives the two-coordinate determinant zero. At self-inverse characters the determinant is identically zero. This proves (3) by characteristic-zero Fourier inversion. No division by $n$ will be made on reduction.

## Good integrals and the reflection

Over the marked source chart with $t=0$ at the origin, work over the integers of a sufficiently large finite unramified extension of $\mathbf Q_d$, using the specified reduction of every prime-to-$d$ label. All the transported marks lift uniquely on the complete disk, by finite étaleness. Each $p$-quotient likewise extends, giving a good target elliptic scheme with its transported six-mark. The map to $M_*$ in this chart is integral and étale: the target coordinates are the cube root of $j$ times $-1/4$ and a square root of $1728-j$ times $1/8$. The former is obtained by the three-line partition and the latter via the binary Vandermonde and $c_6$, with only unit denominators since the discriminant is a unit and $d>3$. Equivalently over the strict henselian base they differ from these choices by fixed roots of unity. On the smooth elliptic stack the resulting map with these choices is étale: away from $0,1728$ use $j$, at $0$ use $c_4$ after fixing the nonzero short constant coefficient by scaling, and at $1728$ use $c_6$ after fixing the linear coefficient. These are local parameters and have unit factors in the indicated roots. Quotient by a specified prime-to-$d$ subgroup identifies deformation disks, using the uniquely lifted dual kernel for the inverse. Thus $dL_j/dt$ has integral power series and unit constant.

At zero the reduced source $y^2=x^3+\bar a_A x$ has trace zero over $\mathbf F_d$ (pair $x,-x$, since $d\equiv3\bmod4$). Squared Frobenius is $[-d]$ and hence fixes every $p$-line, the three-line partition and all binary labels, also after transport. The fixed square root of $-1$ used in the discriminant convention belongs to $\mathbf F_{d^2}$. Thus every reduced $h_j(0)$ on $M_*$ belongs to $M_*(\mathbf F_{d^2})$; any deck choice also does since $\mu_6$ is rational over that finite field. Its group order is $(d+1)^2-a_d^2$ where $a_d$ is the trace on $M_*$. This is prime to $d$: $(-3,0)$ gives rational two-torsion so $a_d$ is even, while $|a_d|\le2\sqrt d<d-1$ excludes $a_d\equiv\pm1\bmod d$. Multiplication by this order puts each point into the formal group over an unramified base. Its logarithm is divisible by $d$, proving the assertion on $v_j$. To know $v_j$ modulo $d$ it suffices to evaluate this multiple modulo $d^2$ and divide the linear term of its log by the order and by $d$. The higher terms are in $d^2$ by the bound $m-v_d(m)\ge2$ for $m\ge2$. The first two derivative coefficients only require reduction of the maps through order two.

There is a common reflection $j\mapsto a-j$ of the line labels such that
$$
                           L_{a-j}(-t)=-L_j(t).                      \tag{4}
$$
Indeed the isomorphism $(x,y)\mapsto(-x,i y)$, $i^2=-1$, takes the good family at $t$ to that at $-t$. Its reduction or its inverse is the action on all labels of a tame inertia generator at $d$ on the reference: scale by a fourth root of $d$ as in the single-disk theorem. The two choices have identical projective action. Inertia maps nontrivially to $\operatorname{Gal}(k/\mathbf Q)$ since $d$ ramifies, hence acts on the ring class lines by a reflection. It preserves the designated three-line partition and transposes two binary labels. These relabelings hold on the whole chart by uniqueness of étale lifts. On the quotient targets they preserve the cube root and reverse precisely the binary orientation, proving (4). The identification is with respect to the transported labels on this disk; no Galois action on the variable $t$ is used in (4).

## An integral equation on the complete disk

By (4), $L(t)^*=-Z^{-a}L(-t)$ in the cyclic ring. Put $s=\sqrt d$. There are restricted series $A(B),D(B)$ over the unramified integers in the same ring, such that
$$
 L(sb)=d A(b^2)+s b D(b^2),\quad
 A(B)\equiv V_0+B W_2,\qquad D(B)\equiv U_1\pmod d .
$$
Here $A$ denotes a series, distinct from the CM curve. To see the asserted integrality on the closed unit ball, integrate the integral derivatives term by term on the residue disk. The logarithm is this integral plus its value at zero by the formal group on the difference of two nearby points. A degree $j$ term costs at most $v_d(j)$ in the denominator. For even $j\ge4$ after division by $d$ the valuation is at least $j/2-1-v_d(j)\ge1$, and for odd $j\ge3$ after division by $s$ it is at least $(j-1)/2-v_d(j)\ge1$. Both bounds tend to infinity.

Substitute in (3) and cancel the nonzero scalar and invertible monomial. The exact resulting equation is
$$
             bD(b^2)A(b_A^2)-b_A D(b_A^2)A(b^2)=0 .                 \tag{5}
$$
Divide its left side by $b-b_A$ in restricted series, possible integrally by subtracting the value at $b_A$ monomial by monomial. The reduction of the quotient is precisely $P-\bar b\,\bar b_A Q$, as a polynomial, not only as a function on the residue field. This gives (1). If $\bar b_A Q\ne0$, take one coordinate with unit slope. Its divided difference at any two distinct integral arguments is a unit, since all nonlinear coefficients belong to $d$ times the integral ring. Thus the quotient has at most one zero on the entire disk. The original equation has at most two, including $b_A$.

## The reference unit and the actual prime index

In the good model at $t_A$, the CM endomorphism $\alpha=\sqrt{-d}$ of degree $d$ extends over a field containing the labels and a fourth root of $d$. Its reduced map is purely inseparable of degree $d$: its tangent scalar squares to $-d$, and it is an isogeny on the good fiber. In an integral formal parameter its expansion has linear coefficient of valuation $1/2$, coefficients in degrees $2,\ldots,d-1$ in the maximal ideal, and unit coefficient at $d$. Moreover one may use the good equation over the unramified base with $\sqrt d$ adjoined, without the fourth root: all CM endomorphisms of that equation are defined there, since their action on the tangent space is faithful in characteristic zero and the field contains $\sqrt{-d}$. Thus the intermediate coefficients have valuation at least $1/2$. On composing the series with itself the term of degree $d$ has valuation exactly $1/2$. Indeed the outer linear term times the inner degree-$d$ term has that valuation, and the other contributions have valuation at least one. The composite is $[-d]$. If $\bar b_A=0$, this good equation agrees modulo $d$ with the $t=0$ equation defined over the unramified base, whose supersingular formal group has zero coefficient in degree $d$ modulo $d$. This contradicts the computed coefficient in the standard Weierstrass formal parameter. Thus $b_A$ is a unit.

Now transport $M$ to $M_*$ as above. For a rational Mordell point the reduction is fixed by negation, since the change uses the ramified square root $\sqrt d$. The reference $P_A=n_0G_d$ has finite nonzero two-torsion reduction: its $X=-\sqrt[3]{j(A)}/4$ is a unit, and its $Y$ reduces to zero. By [R1335 §1](R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md), $n_0$ is odd. Thus $G_d$ and all its odd multiples have this same reduction. Subtract the unique lift $T$ of that two-torsion to the good two-torsion. On the kernel of reduction the parameter given by the function $Y$ after translating back by $T$ has unit derivative, since $3X(T)^2$ is a unit. Consequently
$$
 Y([m]G_d)/\sqrt d\equiv m\,Y(G_d)/\sqrt d\pmod{\sqrt d}
                 \qquad (m\text{ odd})
$$
in the ramified quadratic valuation ring. This is just the linear term of multiplication on the formal group; all displayed quotients are rational locally and integral. In the normalized chart a point of invariant $j(sb)$ has
$$
          Y^2=\frac{1728-j(sb)}{64}
              =\frac{27^2 d\,b^2}{4a_A^3+27d b^2}.
$$
Hence $Y(P_A)/\sqrt d$ is a unit and $d\nmid n_0$. For a sufficiently large prime index $r\ne d$ producing the perfect power in (2), R1336 and the [multiplier theorem](R2119-the-exact-local-weil-multipliers-at-the-ramified-prime-of-the-five-fixed-cm-targets.md) give a point of $X$ up to a rational twist, unchanged on $j$. Its invariant is not $j(A)$ and is given by the Mordell point $[r]G_d$. The last two formulas imply $\bar b^2/\bar b_A^2=(r/n_0)^2$. This proves (2), including its nonzero requirement. Different positive prime indices have different invariants, since equality of the rational cubes gives equal abscissas, hence equal or opposite multiples of a nontorsion generator. This proves the uniqueness assertion as well.

The two products could both vanish, or the required proportionality could hold. No uniform nondegeneracy is inferred. In particular a single successful fixed-level residue computation would not by itself prove uniformity.
