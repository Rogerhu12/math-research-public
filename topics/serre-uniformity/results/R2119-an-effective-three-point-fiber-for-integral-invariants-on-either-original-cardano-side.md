# An effective finite fiber for integral invariants on either original Cardano side

**Proved.** Let $p>37$ be inert in $M=\mathbf Q(\sqrt{-3})$. The construction below depends only on $p$. It produces a smooth projective connected modular curve $Y_0/\overline{\mathbf Q}$, its usual $j$-map, and one nonconstant algebraic morphism
$$
                         D_p:Y_0\longrightarrow A_1,\qquad A_1:y^2=x^3+1 .
$$
Put $T=(0,1)$, $\mathcal T_3=\{O,T,-T\}$ and
$$
          \mathcal T_{18}=(A_1[2]+\mathcal T_3)\ \cup\ A_1[3].
$$
The subscripts are the exact cardinalities. Both $j(D_p^{-1}\mathcal T_{18})\cap\mathbf Q$ and $j(D_p^{-1}\mathcal T_3)\cap\mathbf Q$ are effectively computable finite lists. The construction does not take a Cartan representation, a rational invariant, a growing cubic parameter or an elliptic rank as input. Choices among the finitely specified group characters and among constructible morphisms can be fixed as below.

Suppose $E/\mathbf Q$ is non-CM with an actual nonsplit-normalizer prime $p$ whose Cartan field and two-division sign field both equal $M$. Write $J=j(E)=1728-3w^2,\ U=8+w/3,\ V=8-w/3$, and $A_c:y^2=x^3+c^2$. Use the oriented cubic comparison $b$ and the original $p$-extension $H/M$ of [the double-depth CM character](R2119-a-specific-Mordell-curve-from-the-original-double-depth-character.md). Its definition and conductor proof apply also when there are no poles: it is the $p$-part of the character $a/(\psi_0\bmod p^2)$, with $a$ the [doubled character](R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md) and $\psi_0$ that of $A_1$. Therefore $H=M$ whenever all pole orders are divisible by $p^2$, including every integral $J$.

If $H=M$ and at least one of the two *actual* curves $A_{b/U},A_{b/V}$ has rational rank zero, then
$$
                           J\in j(D_p^{-1}\mathcal T_{18})\cap\mathbf Q.       \tag{1}
$$
If a side of rank zero has cubic class $c=b/U$ or $b/V$ other than $1,4$ in $\mathbf Q^\times/\mathbf Q^{\times3}$, the same inclusion holds with $\mathcal T_3$ in place of $\mathcal T_{18}$. For example it applies whenever $c=4r$ in cube classes for an odd prime $r\equiv2,5\bmod9$, without a bound on $r$, by the classical rank-zero Fermat cubic of parameter $r$. The [two Cardano sides theorem](R2119-both-cardano-sides-in-the-original-double-depth-cm-comparison.md) already excludes nonintegral $J$ under the all-deep rank-zero hypothesis, so the new consumer is for integral $J$. It includes the original mixed low side which is nontrivial at two and three and trivial at $p$. Thus for integral invariants outside the three-point list both actual sides whose classes differ from $1,4$ have positive rational rank. The list may contain non-CM invariants and no uniform upper bound on its size in $p$ is asserted.

## A fixed map with exact descent on points

Let $N=6p^2$ and take the full arithmetic moduli curve with all Weil-pairing components. At three fix the choice of the primitive Weil pairing over $M$, and retain all $p^2$ components. Quotient by the subgroup $Q_8$ at level three which is the kernel of $\mathrm{SL}_2(\mathbf F_3)\twoheadrightarrow C_3$. It is normal in $\mathrm{GL}_2(\mathbf F_3)$; projectively it is the four group in $A_4$. Denote the resulting component union by $Y$, and the right action of a generator of this $C_3$ by $s$. All right marking transformations used below are taken on the arithmetic union. The original $\rho_{E,3}(G_M)$ has determinant one and consequently commutes with $s$ on $Y$. Actions at the other places commute as well.

Here are the standard data defining the nonzero eigenmap that we use. They require no nonintegral invariant. In the oriented model $\mathcal O=\mathbf Z_{p^2}$ fix the nonsplit multiplication algebra. Put $C=(\mathcal O/p^2)^\times,\ K_1=1+pM_2(\mathbf F_p)$, $B=CK_1$, and use the tamely ramified and wild characters $\chi=\xi\eta,\ \Xi=\chi(\psi_0\bmod p^2)$ from the double-depth CM theorem. In particular $\xi$ has order $3^{v_3(p+1)}$ and is inversion on $\mu_3$, while $\eta$ is any nontrivial character of the order-$p$ principal-unit quotient modulo rational scalars. On $B$ the map $g:z\mapsto a_gz+b_g\bar z\mapsto a_g$ is multiplicative modulo $p^2$ since $b_g\in p\mathcal O$. The high physical line has right-marking character $\chi(a_g)$. Fix one nontrivial character of the alternating order-three group at two. At three use the right-marking character of the cube root of $j$ on $G_M$, the **positive** sign of the width-$6p^2$ CRT computation. Its value at $s$ is a primitive third root.

The weight-two CM series $\operatorname{AI}_{M/\mathbf Q}(\Psi_0\Xi)$ has conductor $9p^4$, spherical type at two, the genuine standard $S_4/V_4$ type at three, and the strong type $\operatorname{Ind}_{B}^{\mathrm{GL}_2(\mathbf Z/p^2)}\Lambda$ at $p$. Its split-degeneracy translates on full level contain a nonzero homomorphism eigenvector $\Phi$ to $A_1$, in the postcomposition CM embedding, with precisely these right-marking characters and with arithmetic $G_M$-character $\Xi^{-1}$. For the arithmetic character, restrict the inducing representation to $G_M$: on the corresponding Tate line the source character is $\psi_{0,\ell}\Xi$, the target character $\psi_{0,\ell}$, and Faltings's homomorphism theorem realizes their intertwiner after trivializing $\Xi$. The physical two-place input is the standard summand of the permutation representation on three points; each nontrivial $C_3$ character occurs. The true three-place and positive-level type assertions and their global realization are proved in the two cited modular proofs. The nonzero line may be chosen on a fixed geometric $p^2$-pairing component $Y_0$: choose a standard cusp and a compatible $\eta$ giving the unit first coefficient there as in the two-sides proof. Equivalently one can inspect the finitely many components for a nonzero restriction. These choices use the standard marking, independent of $E$.

All these maps factor rationally through the quotient $Y$. Indeed for the projection $\pi$ from full level, $\pi^*\pi_*=\sum_{u\in Q_8}u$ on the Jacobian and $\Phi$ is $Q_8$-invariant. Thus the descended eigenvector is obtained from $\Phi\pi^*$ without losing a nonzero map. Continue to write $\Phi$ for it. Use
$$
   \operatorname{Hom}_{\overline{\mathbf Q}}(J_Y,A_1)\otimes_{\,\mathcal O_M,\iota}
            \overline{\mathbf Q}
$$
with external coefficient scalars fixed by $G_M$, and take the product of the Jacobians on the component union. Expanding a nonzero eigenvector in an $M$-linearly independent set of coefficient scalars and clearing a common integer gives
$$
                        \Phi=\sum_i\alpha_i h_i,                    \tag{2}
$$
where the $h_i$ are actual integral homomorphisms. Each is defined over $F=M(A_1[p^2])$: on $G_F$ the character $\Xi$ is trivial, and comparison of the independent coefficients in the homomorphism space fixes each $h_i$. Homomorphism groups are torsion free. The relation at $s$ gives $h_i\circ s=[\zeta_3^{\,e}]h_i$ for every $i$ with a common sign $e=\pm1$, since that eigenvalue already lies in $M$.

Choose one $h_i$ nonzero on $J_{Y_0}$, and put
$$
                         D_p(y)=h_i([y-ys])\quad (y\in Y_0).
$$
This morphism is nonconstant: differences of two such divisors induce $1-s$ on the generating Abel–Jacobi differences of the curve, and $h_i(1-s)=(1-[\zeta_3^e])h_i\ne0$ on this component. The degree-zero input involves only this three-fold marking action.

Now give the actual $E$ a full marking whose $p$ part gives the stipulated oriented Cartan and whose pairing component is $Y_0$. This is possible since the determinant of multiplication by $(\mathcal O/p^2)^\times$ is the surjective unramified unit norm. At three take the stipulated pairing. At two either orientation of the alternating character is obtainable by interchanging two labels; these choices concern independent levels. Choose the two-labeling to use the side $c$ of rank zero. Let $y$ be the resulting point of $Y$, so $\sigma y=y\rho_E(\sigma)$. The right-marking characters of the specified eigenline on $G_M$, including the arithmetic map character, multiply to
$$
              \Xi^{-1}\chi(a)\,\kappa_J\,\kappa_{U/V}^{\pm1}
                    =\kappa_c\,\eta(\nu_p)=\kappa_c.
$$
The middle equality is precisely the computation $J(U/V)^{\pm1}=U^2$ or $V^2$ in rational cube classes; the last equality uses $H=M$. This is an equality on **homomorphisms**. Substitution in (2), using that $\kappa_c(\sigma)\in M$, gives for each $i$
$$
       (\sigma h_i)\circ R_{\rho_E(\sigma)}
                  =[\kappa_c(\sigma)]h_i
             \quad\text{on }J_Y, \qquad \sigma\in G_M.             \tag{3}
$$
There is no torsion ambiguity in (3) by torsion freeness of Hom and integrality after clearing once. As $s$ commutes on $Y$ with every such marking, the **individual** point $P=D_p(y)$ consequently satisfies $\sigma P=[\kappa_c(\sigma)]P$. Scaling the coordinates by $((\sqrt[3]c)^2,(\sqrt[3]c)^3)$ identifies this line of actual points with $A_c(M)$. The ranks over $\mathbf Q$ of $A_c$ and its quadratic twist by $-3$ agree, by the rational three-isogeny, so rational rank zero implies rank zero over $M$. In particular $P$ is a torsion point, defined over $M(\sqrt[3]c)$. This integral descent is stronger than simply concluding that a tensor sum of point values is zero modulo torsion.

## The three and the eighteen points

Let $L=M(\sqrt[3]c)$ for any nonzero rational $c$. Its residue fields at five and eleven are $\mathbf F_{25}$ and $\mathbf F_{121}$, respectively. Indeed every unit of $\mathbf Q_\ell$ at either prime is a cube by reduction and Hensel. After removing a cube, the remaining extension over the unramified quadratic $M_\ell$ is either trivial or the totally ramified cubic given by a cube root of a uniformizer or its square. The good curve $A_1$ has trace zero at each prime because cubing is a permutation of $\mathbf F_\ell$. Hence its $\ell$-Frobenius satisfies $\pi_\ell^2=[-\ell]$, so the group over the indicated quadratic residue field is killed by $\ell+1$. Good reduction at five kills every prime-to-five torsion point of $A_1(L)$ by six, and good reduction at eleven excludes a five-part. Thus every point of $A_1(L)_{\rm tors}$ is killed by six.

The two-division group is rational over $M$, and $[\zeta_3]$ permutes its three nonzero elements. Thus the two-part of a point obeying (3) is zero unless $c$ is a cube. On $A_1[3]$ the action of $G_M$ is exactly the endomorphism $[\kappa_4]$. Indeed $(0,1)$ is fixed and a second independent three-torsion point is $(-\sqrt[3]{4},\sqrt{-3})$, by the three-division polynomial $3x(x^3+4)$. Its conjugates have the stated action; the convention $[u](x,y)=(u^{-2}x,u^{-3}y)$ gives $[\zeta_3](x,y)=(\zeta_3 x,y)$. Unless $c=4$ in rational cube classes, comparison with (3) therefore forces the three-part into $\ker[1-\zeta_3]=\mathcal T_3$. Equality of the two Kummer characters over $M$ is equivalent to equality of the rational cube classes by norm and $[M:\mathbf Q]=2$. When $c=4$ the two-part is zero. When $c=1$ the possible group is $A_1[2]+\mathcal T_3$. Thus $\mathcal T_{18}$ has size $12+9-3=18$ and the sharper three-point conclusion follows.

## Effectivity

There is a terminating construction even without a height bound for a modular parametrization. Form $F$, the connected components of the full modular curve and the quotient $Y$ by finite group operations: division polynomials for a universal elliptic equation over $\mathbf Q(j)$, symplectic markings and normalization give their function fields, and invariants under $Q_8$ give the finite quotient. For the full modular curve, the marking above a generic invariant is taken up to the central sign; equivalently take the ordered torsion bases modulo the generic automorphisms before normalization. The Weil-pairing components and cusps split over $F$, which contains $\mu_{6p^2}$ by the Weil pairing on $A_1[p^2]$ and $M=\mathbf Q(\mu_3)$.

Enumerate finite tuples of morphisms from the components of $Y_F$ to $A_1$ and finite tuples of algebraic-number coefficients. Rational functions over $F$ satisfying the Weierstrass identity on the function field give all such morphisms, extended by properness; common translations are ignored in passing from a curve map to its homomorphism on the Jacobian. Equalities of the resulting homomorphisms can be checked by applying the elliptic group law to the maps and testing constancy in the function field. For the externally weighted finite tuples, expand over $M$ in a number-field basis and clear denominators. Impose the finite linear identities of the stated physical right characters at two, three and $p^2$, and the arithmetic identity $\sigma\Phi=\Xi(\sigma)^{-1}\Phi$ for generators of $\operatorname{Gal}(F/M)$. These are effective finite tests. A nonconstant restriction on the selected component is also decidable. The proven CM eigenmap supplies a successful tuple; enumeration can be dovetailed by height and degree. Decompose it as (2), choose $h_i$ and form $D_p$ with the elliptic group law. Computing the zero-dimensional fibers over the eighteen or the three fixed algebraic points, applying $j$, and retaining the finite rational values finishes the algorithm. It yields a list of possible invariants; deciding which remaining entries are exceptional is a separate finite verification. No local trace computation or rank test on original inputs is used to terminate this construction.

