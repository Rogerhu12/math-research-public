# A common sextic twist of two prescribed Mordell curves with two sections on each

For any $A,B\in\mathbf Q^\times$ there is a nonzero $D\in\mathbf Q^\times$, independent of every descent prime, for which both $E_{AD}:y^2=x^3+AD$ and $E_{BD}:y^2=x^3+BD$ have rank at least two. One can arrange infinitely many distinct classes of $D$ in $\mathbf Q^\times/(\mathbf Q^\times)^6$. Any fixed finite set of rational primes can also be assigned prescribed local sextic classes. This result addresses the rational-rank requirement in a possible simultaneous-twist construction. A separate comparison would have to prove a nonzero central derivative, or a bound for the full usual primary group, for infinitely many primes.

## A genus-one parameter of positive rank

Set $(a_1,a_2,a_3,a_4)=(A,A,B,B)$. Choose positive rational squares $c_i$ and put $\lambda_i=a_i/c_i^3$. Choose $c_1\ne c_2$ sufficiently large relative to $c_3$ that the nonzero distinct $\lambda_1,\lambda_2$ satisfy $|\lambda_i|<|\lambda_3|/4$. Work first with $c_4=v^2$ over $\mathbf Q(v)$. Over the open locus of distinct $\lambda_i$, consider the complete intersection $C$ in $\mathbf P^3$, with homogeneous coordinates $z_1,\dots,z_4$, defined by requiring that there are $X,Y$ with
$$
 z_i^2=c_i^3 X+a_iY\qquad(1\le i\le4).
$$
Here $X,Y$ are homogeneous linear functions of any two of the $z_i^2$ with invertible coefficient matrix. The intersection is smooth because a singular point of the two diagonal quadrics would have at least two zero coordinates; the equations and distinctness of the $\lambda_i$ would then force $X=Y=0$. Equivalently, on $t=Y/X$, the function field is the degree-eight extension of $\overline{\mathbf Q}(t)$ obtained by adjoining $\sqrt{(1+\lambda_i t)/(1+\lambda_4t)}$, $i=1,2,3$; the three squareclasses are independent from their valuations at the three separate branch points. The only four branch points each have inertia of order two. Thus $C$ is geometrically integral of genus one by Riemann–Hurwitz, and it has rational points over $t=0$ with $X=1$ and $z_i=\pm c_i^{3/2}$.

The degree-four map to the smooth projective model $C'$ of the quartic
$$
 V^2=\prod_{i=1}^4(1+\lambda_i t)
$$
is given by $V=(\prod_i z_i/c_i^{3/2})/X^2$. The two points above $t=0$ on $C'$ have rational lifts on $C$. Their difference in $\operatorname{Pic}^0(C')$ has infinite order over $\mathbf Q(v)$. To see it, specialize $v$ to a square root of $c_3$ so $\lambda_4=\lambda_3$. The special fibre is an irreducible nodal genus-one curve; the two marked sections stay in its smooth locus. The normalization is the conic $w^2=(1+\lambda_1t)(1+\lambda_2t)$, with $V=(1+\lambda_3t)w$. The node has branches at $t_0=-1/\lambda_3$, $w=\pm w_0$, where $w_0$ is the positive real root. Take the rational coordinate $T=(w-1)/t$ on this conic. At the marked points its values are $T_+=(\lambda_1+\lambda_2)/2$ and $\infty$. The multiplicative coordinate of their difference in the generalized Jacobian is the ratio of the values of $T-T_+$ at the two branches, up to inversion. This gives
$$
 \frac{C_0-w_0}{C_0+w_0},\qquad C_0=1+t_0(\lambda_1+\lambda_2)/2 .
$$
Here $C_0>0$, $w_0>0$ and $C_0^2-w_0^2=t_0^2(\lambda_1-\lambda_2)^2/4>0$. The displayed value lies strictly between zero and one. A torsion class specializing in the smooth identity component would have a root of unity for this coordinate, which is impossible. This proves the assertion.

The $j$-invariant of $C'$ varies with the cross-ratio of its four branch points, three fixed and the fourth nonconstant. By Silverman's specialization theorem, fix a rational $v$ away from the finitely many bad or bounded-height exceptional values, also requiring $c_3\ne c_4$. The specialized marked difference still has infinite order. Its lifts show that $C(\mathbf Q)$ is infinite.

## Two sections on each curve

Choose the affine chart $z_4=1$ and let $X,Y$ denote the resulting rational functions on this fixed $C$. Put $D=X^2Y$. The four rational sections
$$
 R_i=(c_iX,Xz_i)\in E_{a_iD}(\mathbf Q(C))
$$
satisfy the equations since $X^2z_i^2=c_i^3X^3+a_iD$. The function $D$ has a simple zero at any point over $t=0$: the covering to the $t$-line is unramified there and $X$ is nonzero. In particular adjoining $w$ with $w^6=D$ gives a geometrically integral cover, and both sextic twists have zero constant trace.

Over this cover the sections become maps $F_i$ into the constant curves $E_{a_i}$ with $x(F_i)=c_i X/w^2$. These are nonconstant: the cube of $X/w^2$ is $1/t$. For either pair belonging to the same curve their $x$-coordinates are proportional with ratio $c_i/c_j\ne1$. Both maps have the same degree, since the two pulled-back functions have the same pole divisor and $x:E_{a_i}\longrightarrow\mathbf P^1$ has degree two. If $mF_i=nF_j$ for integers not both zero then $m^2=n^2$ by the equality of degrees, and $F_i=\pm F_j+T$ for a constant torsion point $T$. Equality of their pole supports forces $T=O$: a point mapping to $O$ under one map does so under the other. The sign has no effect on $x$, contrary to $c_i/c_j\ne1$. Thus $R_1,R_2$ and $R_3,R_4$ are independent on their respective curves.

Apply specialization once more, now to these two positive-definite canonical height matrices on the elliptic surfaces over $C$. The surfaces have zero trace, so the determinants of the specialized matrices, divided by the square of the height of the base point, tend to their positive generic determinants for a fixed degree-one height. The rational points of $C$ have unbounded height. One rational specialization of sufficiently large height preserves both pairs and yields the asserted $D$.

In fact a fixed sextic class $D_0$ can occur only finitely often. The cover of $C$ defined by $w^6=D/D_0$ is geometrically integral and ramified over each simple zero above $t=0$, hence has genus greater than one by Riemann–Hurwitz. Faltings' theorem makes its rational points finite. This proves the assertion about infinitely many distinct sextic classes.

The diagonal-quadrics construction for four single sections is due to Jędrzejak, Top and Ulas. Here the two identical pairs of coefficients are distinguished by the four constants $c_i$, the genus-one parameter has rational points of unbounded height, and the equality of map degrees proves independence separately on each target. [Jędrzejak–Top–Ulas, §4](https://www.math.rug.nl/~top/Actadef.pdf)

## Local sextic classes and one fixed global character

Let $S$ be a fixed finite set of rational primes. Choose one of the rational points $O_0$ above $t=0$ as origin on $C$ and fix a non-torsion $R\in C(\mathbf Q)$. For each $v\in S$, use the local elliptic logarithm near $O_0$ as an additive coordinate $u_v$. Since $D$ has a simple zero, its expansion is $b_v u_v(1+O(u_v))$ with $b_v\ne0$. Choose one positive integer $N$ such that $NR$ is in a sufficiently small formal neighborhood at every $v$. This is possible since those neighborhoods are open subgroups of finite index. For every $m\in\mathbf Z\setminus\{0\}$ the class of $D([mN]R)$ in $\mathbf Q_v^\times/(\mathbf Q_v^\times)^6$ then equals the class of $m b_v u_v(NR)$. Indeed the prefactor is nonzero by injectivity of the local logarithm on this neighborhood, and the error is in the open subgroup of sixth powers, uniformly since $|m|_v\le1$. To attain any target class at $v$, take the valuation of $m$ to be a nonnegative integer in its required residue class modulo six and take its unit factor in the required open congruence class. The Chinese remainder theorem gives infinitely many $m$ meeting all these conditions. Their heights on $C$ are unbounded, so both pairs of points retain their independence. The preceding finiteness for a fixed sextic class still applies.

For the character application, let $K=\mathbf Q(\sqrt{-3})$, let $c$ denote complex conjugation, and set $\Omega_D=\psi_{aD}/\psi_a$, the finite sextic-twist character of $K$. The Kummer description of a rational sextic twist makes this independent of $a$. It is trivial on the embedded idèle classes $C_{\mathbf Q}$, because the grossencharacters of two rational CM elliptic curves have the same restriction to $\mathbf A_{\mathbf Q}^\times$ (the CM quadratic character times the same power of the norm). There is a finite order character $\gamma$ of $C_K$ such that $\gamma/\gamma^c=\Omega_D$. To prove this, the fixed part $C_K^c$ is the image of $C_{\mathbf Q}$ by idèlic invariance and Hilbert 90 on $K^\times$. The map $x\mapsto x/x^c$ has closed image since the norm-one idèle classes are compact and the positive real norm factor is fixed by $c$. The quotient by its kernel is compact, so $\Omega_D(x)$ induces a continuous character of its image by descent. The character-extension theorem for locally compact abelian groups gives a unitary character $\gamma$ on $C_K$. Its restriction to $\mathbf C^\times$ has zero angular exponent since $\gamma/\gamma^c$ has zero angular exponent. Multiplication by a conjugation-invariant power of the idèle norm removes its absolute-value exponent. The resulting character has trivial infinity type and finite conductor, hence factors through a finite ray class group.

If $D$ is a local sixth power at every $v\in S$, then $\Omega_D$ is trivial there. For the full quadratic étale algebra $K_v=K\otimes\mathbf Q_v$, the conjugation-invariant local $\gamma_v$ kills $x/x^c$. Local Hilbert 90 lets it descend to the norm image in $\mathbf Q_v^\times$. A finite-order extension to $\mathbf Q_v^\times$ exists since the norm image has index at most two. By Grunwald–Wang without a prescribed global order, there is a finite-order idèle-class character $\chi$ of $\mathbf Q$ whose local components on $S$ are the inverses of these extensions. Replacing $\gamma$ by $\gamma(\chi\circ\mathrm N)$ makes it trivial on each entire $K_v^\times$. The new $\gamma/\gamma^c$ is still $\Omega_D$. [Grunwald–Wang in the form for characters, Theorem 2.2](https://arxiv.org/pdf/1401.0389)

For a four-factor CM decomposition label the ordered underlying characters by $\lambda_0\lambda_1^{\epsilon_1}\lambda_2^{\epsilon_2}$, where each $\epsilon_i$ is identity or $c$. Multiply the three original slots by $(\Omega_D,\gamma,(\gamma^c)^{-1})$, respectively. In the order $(++,+-,-+,--)$ the four multipliers are exactly $(\Omega_D^2,\Omega_D,\Omega_D,1)$. When the four labels are rational Mordell curves $(E_R,E_A,E_B,E_C)$, the resulting labels are $(E_{RD^2},E_{AD},E_{BD},E_C)$. This preserves the last global Hecke character and gives two independent rational points on each middle factor. The weight-two slot itself is a rational sextic twist, the product of the two weight-one central characters is preserved, and every original local character in $S$ can be retained. If simultaneous distinction is needed at a particular good split prime, that prime can be included in $S$. Any resulting assertion at infinitely many other primes still requires the specified Frobenius condition to be checked in the resulting fixed finite extension.

## Two fixed characters and a reciprocal pair

Multiplying the three slots by $(1,\gamma,\gamma^{-1})$ gives the multipliers $(1,\Omega_D,\Omega_D^{-1},1)$. This keeps both diagonal global characters and gives the reciprocal pair $(E_{AD},E_{B/D})$. The common-twist theorem above imposes no rank condition on this reciprocal pair. There is an unconditional second construction if $AB=s^2$ or $AB=-27s^2$ for some nonzero $s\in\mathbf Q$. In both cases take $D=(s/A)d^3$. The first middle label is $E_{s d^3}$; the second is isomorphic over $\mathbf Q$ to the same curve in the first case, and is its rational $3$-isogenous curve with coefficient $-27s d^3$ in the second case. Here is a construction of infinitely many suitable squareclasses of $d$ for every such $s$.

In the generic quadratic twist of $E_s$ with $d_t=t^3+s$, take the point $P$ whose original $E_s$-coordinates after adjoining $\sqrt{d_t}$ are $(t,\sqrt{d_t})$. The duplication rule gives $2P=(z,c\sqrt{d_t})$, where
$$
 z=\frac{t(t^3-8s)}{4(t^3+s)},\qquad
 c=\frac{3t^2(t-z)}{2(t^3+s)}-1 .
$$
The smooth projective plane cubic $C_t:Z^3-c^2X^3=(c^2-1)sW^3$ over $\mathbf Q(t)$ contains $O=(t:z:1)$ in coordinates $(X:Z:W)$. Write $H$ for its hyperplane class. The divisor class $3O-H$ has positive geometric canonical height. Indeed after adjoining cube roots that rescale the diagonal cubic to the constant Fermat cubic, $H$ is constant and the point $O$ is nonconstant. The ratio $z^3/(c^2t^3)$ of its rescaled cubed coordinates, up to sign, has limits $-8$ at $t=0$ and $1$ at infinity. On this constant curve the class $3O-H$ therefore defines a nonconstant morphism and has positive height. Silverman's specialization theorem supplies a rational value of $t$ with $c(c^2-1)\ne0$ for which $C_t$ is a fixed smooth cubic $C_c$ possessing a rational point and positive rank.

On $C_c$ put $x=X/W$, $z'=Z/W$ and $d=x^3+s$. On the cover $w^2=d$, the two maps $(x,w)$ and $(z',cw)$ to $E_s$ give sections of its quadratic twist by $d$ over $\mathbf Q(C_c)$. The poles of $x$ and $z'$ are exactly the same three simple points at infinity. The cover is geometrically integral since $d$ has odd pole orders. Both maps are nonconstant of the same degree. As in the sextic construction, an integral relation forces equality up to sign and a constant torsion point, and their common pole support forces this translation to be zero. The coordinate functions $x$ and $z'$ are distinct on the smooth plane cubic. Thus the sections are independent. The twist has zero trace because the cover ramifies and has quadratic monodromy. Specializing at points of unbounded height on $C_c$ gives both independent points over $\mathbf Q$. Each fixed squareclass occurs finitely often by Faltings applied to its double cover of the genus-one curve ramified at the poles. This reciprocal construction does not impose the local conditions of the common-twist construction.

The existing labels in R1217 have $AB=-2$ times a square, outside the two cases just proved. In all the constructions new ramified primes may enter the global conductor. A comparison of the new test vectors and distributions at those places, and a proof of the infinitude of nonvanishing at distinct descent primes, are additional requirements for the original problem.

## What the original spherical correspondence at seven does after a common twist

Consider the original ordered pair $E_{24},E_{-3}$ of [R1211](../results/R1211-the-e24-e-minus3-pair-and-all-36-rational-labels-after-one-seven-neighbor.md). Its character ratio is the quadratic character $\tau_{-2}=\chi^{\rm Dir}_{-2}\circ\mathrm N$. Twisting both curves by the same fixed sextic parameter leaves this ratio unchanged. The following assertion applies whenever the proposed new sections are genuine unary toric eigenvectors on the common physical lattice, the new level is prime to seven, and the standard spherical correspondence is used at seven. The rank construction makes no assertion about the existence of a specified common physical realization at any newly ramified prime.

Write $W$ for the resulting actual ordered Weyl coefficient, $\lambda=2+\sqrt{-3}$, and $U_zW(v)=W(zv)$. On the old places the norm-one action associated with $\lambda/\bar\lambda$ on the matrix coefficient is given by the ratio of the two characters. The product of its local multipliers equals $\chi_{-2}^{\rm Dir}(7)=-1$, by reciprocity, just as in R1211, §1. Extra ramification coming from the common twist cancels in this ratio. Hence
$$
 U_{\bar\lambda}W=-U_\lambda W .
$$
Write $B_W^\pm(s)$ for the two ordinary weight families of [R1191](../results/R1191-the-four-real-sources-mehler-transform-and-two-cm-weight-directions.md), and put $m(W)=B_W^+(0)=B_W^-(0)=(1-V_p)\Theta_W$. Use a fixed split ray for the entire tame level. The normalized split-prime Hecke formula for the complete correspondence at weight $1+s$ is
$$
 T_7B_W^\pm(s)=B_{A_7^\pm(s)W}^\pm(s),\qquad
 A_7^+(s)=\langle\lambda\rangle^sU_\lambda+
            \langle\bar\lambda\rangle^sU_{\bar\lambda},\qquad
 A_7^-(s)=\langle\bar\lambda\rangle^sU_\lambda+
            \langle\lambda\rangle^sU_{\bar\lambda}.
$$
This is the weightwise identity before differentiation in [R1196](../results/R1196-finite-marked-cm-detection-and-the-actual-one-hecke-boundary.md), also written as the operator $A_q^\pm$ in [R1218, §4](../results/R1218-the-ordered-two-step-trace-at-37-kills-each-toric-first-derivative.md). For the present ratio both full families have a common vanishing factor:
$$
 T_7B_W^\pm(s)=\pm
 \big(\langle\lambda\rangle^s-\langle\bar\lambda\rangle^s\big)
 B_{U_\lambda W}^\pm(s).
$$
Thus every first derivative of $B_{U_\lambda W}^\pm$ has zero coefficient in the full sum at $s=0$. The derivative of the minus family minus the plus family is precisely
$$
 2\log_p(\bar\lambda/\lambda)\,m(U_\lambda W).
$$
The derivative of the weight-dependent operator itself cancels on taking this difference since the two weight-zero forms are equal. The formula holds after any fixed marked evaluation. In the Iwasawa coordinate $(1+p)^s-1$ divide by $\log_p(1+p)$.

There is a separate constraint on the contribution of a single ordered pair in a leaf. By the actual Mehler computation R1191, (3) and §4, its two evaluations have factors $F(0)J_G(s)$ and $G(0)J_F(s)$ respectively, with the specified periods and weight powers. If the two sources correspond to curves of positive rank, both masses vanish by the CM rank-zero theorem and both families vanish identically at this evaluation. In the original calculation, only $(E_{96},E_{-12})$ can supply a nonzero product in the unramified weight-zero forcing term. The four pairs of [R1217](../results/R1217-only-four-rank-zero-pairs-survive-the-original-seven-neighbor-test.md) describe the possible ordered constituents of individual neighbors. They are not four independently variable characters of a triple product. Their coefficient product has squareclass $-2$. A common rational sextic twist multiplies this product by a square. Passing to the rational $3$-isogenous curve in either slot can only further multiply the squareclass by $-3$. The resulting squareclasses $-2$ and $6$ do not meet the two special reciprocal cases above.

Consequently replacing the two ranks in an individual ordered pair cannot transfer the nonzero spherical mass to either of their first derivatives. A new linear relation on specified marked leaves with a separately evaluated right side, or a genuine non-spherical operator with such a comparison, would add information beyond this complete Hecke sum. The displayed identity determines its entire linear term even if every newly ramified local vector has been identified.
