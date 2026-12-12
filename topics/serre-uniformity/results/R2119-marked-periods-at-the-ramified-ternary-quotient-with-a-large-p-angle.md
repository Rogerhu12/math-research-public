# Marked periods at the ramified ternary quotient with a large p-angle

**Theorem (proved).** Let $K$ be imaginary quadratic of discriminant $-D$, with three ramified and $p>37$ inert. Let $\theta$ be a finite ring class character of order prime to $p$, primitive conductor $pc$, $(c,3p)=1$. Its angular character on $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ has order $(p+1)/B>2$. For a multiplicative character $\alpha$ of order $(p-1)/A>2$ put
$$
 h_c=\#\operatorname{Pic}(\mathcal O_c),\qquad
 Y=\left\lfloor\min\left\{\sqrt{\frac{p}{100(A+B)h_c}},
                                        \frac{p}{2c\sqrt D}\right\}\right\rfloor .
$$
There are at least $\max(0,\lfloor Y/3\rfloor-1)$ distinct normalized complex weight-two newforms of exact level $9p^2$ and trivial central character having

* at three the finite cuspidal representation of dimension two on the three partitions of four letters modulo constants,
* at $p$ the regular principal series $V_\alpha$,
* $L(F/K,\theta,1)\ne0$.

For $\operatorname{ord}\alpha>4$ every such system, except possibly two when $p\equiv1\pmod3$, satisfies
$$
                 e_F(J_0(9p^2)(L)\otimes\mathbf C)^{\theta^{\pm1}}=0 \tag{1}
$$
for any finite Galois field $L/\mathbf Q$ containing the extension cut out by $\theta$ over $K$, at the same joint embedding. No relation of $K$ to the two-division field is assumed.

## 1. Residue marking at three

Put $M=\mathbf Q(\sqrt{-3})$, $R=\mathcal O_M+\mathcal O_M j$, $j^2=-1$, $jx=\bar xj$. This is a maximal order in the definite quaternion algebra of discriminant three. Indeed the norm is the sum of the two quadratic norms, the trace determinant has absolute value nine, and the algebra is division at three since $-1$ is not a local norm from the ramified extension (its residue is nonsquare). These facts give the assertion by the discriminant-index identity. The two hexagonal lattices each have squared covering radius $1/3$, so rounding gives Euclidean division for the reduced norm and all one-sided ideals are principal. There are twelve units, since exactly one summand of a unit is nonzero and a unit in $\mathcal O_M$. Put $H=R^\times/\{\pm1\}$, of order six.

Embed $K$ in the algebra, possible since neither ramified place splits in $K$. Choose the maximal lattice at $p$ stable under $\mathcal O_{K,p}$, conjugating the embedding if necessary. At three use the kernel of reduction of local units to
$$
             C=\mathbf F_9^\times/\mathbf F_3^\times .
$$
At $p$ use scalar reduction and elsewhere maximal level. The class set modulo the center is $H\backslash(C\times G)$, $G=\mathrm{PGL}_2(\mathbf F_p)$, by principality. Choose a faithful character $\nu$ of $C$. Locally the division group modulo the center and this unit kernel is dihedral of order eight, a uniformizer acting by inversion with square central modulo the kernel. The unique irreducible representation containing $\nu$ has dimension two, with each of $\nu,\nu^{-1}$ once. The level-zero Jacquet–Langlands correspondence gives the depth-zero cuspidal representation of exponent two on the split side with finite type associated to this conjugate pair (Bushnell–Henniart, [*Explicit functorial correspondences for level zero representations of p-adic linear groups*, 2011](https://www.sciencedirect.com/science/article/pii/S0022314X10002337)). This is the stated partition type: the two-dimensional irreducible of $S_4=\mathrm{PGL}_2(\mathbf F_3)$ inflated from $S_3$ has no invariants under an upper unipotent of order three, and the other irreducibles have dimensions $1,1,3,3$.

At three every quadratic unit reduces into $\mathbf F_3^\times$ since $K$ is ramified. Thus the stabilizing unit group is the full quadratic unit group. There is no requirement of triviality on a ramified quadratic uniformizer: the ideal it defines contributes in the base class sum with its character value.

## 2. Separation and rank

For $n\le Y$ prime to three, take locally optimal lattices of conductor $cn$, unchanged at three and $p$. The marked sum $\Theta_n$ is over $\operatorname{Pic}(\mathcal O_{pcn})$ with weights $\theta^{-1}$ pulled from conductor $pc$. All these sums are in the away Hecke span of $\Theta_1$ by [the lattice recursion](R2119-many-nonzero-periods-in-every-regular-principal-series-at-the-ramified-prime.md), now away from $3p$. At two the same argument counts lines in a free rank-two module modulo two: at the maximal order the eigenlines number $1+\chi_K(2)$, at higher conductor there is one upward line and two descending lines. The order units act transitively on descending lines by the quotient of successive unit groups, of order $2-\chi_K(2)$ at the first step and two thereafter. At a positive conductor already present in $c$ the first upward sum vanishes by primitivity. Thus the recursion includes even $n$ and arbitrary two-part of $c$.

Use $2\le n\le Y$, $3\nmid n$. In particular $\mathcal O_{cn}^\times=\{\pm1\}$. Over each base class the marked fibre is exactly $T$. As in [the ramified residue marking, §2](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md), projection to $\nu\otimes V_\alpha$ is a nonzero common scalar times $W_nv^*$, where $v$ is the angular vector at $p$ and
$$
       W_n=\sum_a e_a P_{H,\nu}\pi_\alpha(g_a)v,\qquad
       P_{H,\nu}= \frac1{6}\sum_{h\in H}\nu(h_3)\pi_\alpha(h_p).
$$
The coefficients $e_a$ are roots of unity of order prime to $p$. Here $a$ varies over the classes of the order of conductor $cn$ and $g_a$ is the $p$-marking after principalization. The residue coordinate and the toric weight both occur in $e_a$.

Apply [ordered pole separation](R2119-independent-ordered-poles-after-reducing-the-marked-angular-vectors-at-p.md) to $6W_n$. Indeed at a compatible prime above $p$ its summands have the form $u L^{-A-B}\bar L^{-A+B}$, $u$ a nonzero residue scalar. The comparison of oriented coincidences uses only optimality and the bound
$$
   p^2\mid\operatorname{nrd}(nx-my)/(mn)\in[0,Dc^2mn]
$$
for the images $x,y$ of $cm\omega,cn\omega$ in $R$, with $1,\omega$ an integral basis. Thus $m,n\le Y$ forces a global equality, and each oriented highest pole occurs just once since the base stabilizer is trivial. The denominator uses at most $6\sum_{n\le Y}h_{cn}\le6\zeta(2)h_cY^2$ summands. Clearing it gives degree $<p+1$, so the rational evaluation and highest-pole argument proves independence in characteristic zero. There are at least the stated number of indices. Each complex system contributes one dimension at the chosen residue character and angular line. Hecke span, multiplicity one, Jacquet–Langlands and Waldspurger's [*Sur les valeurs de certaines fonctions L automorphes en leur centre de symétrie*, 1985](https://www.numdam.org/item/CM_1985__54_2_173_0/) now give the count, as in the residue marking proof.

## 3. The joint rank assertion

If $\operatorname{ord}\alpha>4$, a quadratic self-twist cannot ramify at $p$: it would have to exchange $\alpha,\alpha^{-1}$, making $\alpha^2$ quadratic. At every prime outside $3p$ the form is spherical. Hence a CM field could only be $M$ (any other imaginary quadratic field ramifies at another finite prime). If $p$ is inert in $M$, induction from $M_p$ would give inertia characters exchanged by Frobenius, whereas both distinct characters of this principal series are individually fixed. If $p$ splits in $M$, there are at most two CM systems in the indicated type. Indeed fix the infinity type of the inducing algebraic Hecke character by taking a conjugate on the source field if necessary. On the two split unit groups there are just the two assignments of the prescribed inertia characters. At three the character has conductor exponent one by the conductor-discriminant formula (the discriminant exponent is one and the induced exponent two). On the residue group of order two there is just one nontrivial character. Elsewhere it is unramified. Two inducing characters with identical data thus differ by a class group character of $M$, which is trivial. In the application $K=M$ there is no such exception.

For every non-CM system apply Jan Nekovář, [*Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two* (2012), Theorem A and §0.8](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=3), with base $\mathbf Q$, central character one and the finite character $\theta$. It is trivial on rational idèles. Take the coefficient number field containing the chosen embedded Hecke eigenvalues and all values of $\theta$. The auxiliary places with (A1)–(A3) exist by Theorem A, and its nonzero-value conclusion gives vanishing of both completed Selmer spaces over $K$. Kummer, projection to the new system and invariants of the kernel of $\theta$ give (1), since extension from the joint number field to its completion is faithful on vector spaces. This also avoids imposing any disjointness of the inner twist field from the ternary extension.
