# A nonzero tagged first tame coefficient of the original conductor source at 37

Let $E_0:y^2=x^3+1$, $K=\mathbb Q(\sqrt{-3})$, $\delta=\sqrt{-3}$ and $f=2\delta\cdot37$. Use its invariant differential $\eta=dx/(2y)$, a generator $T_1=\Omega/f$ of $E_0[f]$ and $T_b=[b]T_1$. Put $\kappa(b)=\epsilon_{37}(b)/\epsilon_0(b)$, where the ideal character on the sextic twist has $\psi_{37^j}((b))=\epsilon_0(b)\kappa(b)^j b$. Thus $\kappa$ is trivial on $\mathcal O_K^\times=\mu_6$, and $w_j(b)=\overline{\epsilon_0(b)}\kappa(b)^{-j}$ satisfies $w_j(\nu b)=\nu w_j(b)$. Set
$$
 X=x^3,\qquad
 G_j(X)=-6\sum_{b\in(\mathcal O/f)^\times/\mu_6}
       \frac{w_j(b)y(T_b)x(T_b)^2}{X-X(T_b)}.
$$
The marks and coefficients live in a fixed number field. These are the unsmoothed functions of [R1229, formula (6)](../results/R1229-four-native-coefficients-for-the-inert-plus-quadratic-term.md), all written on the same CM curve after the model change described below.

There is a single fixed polynomial $W\in\overline{\mathbb Q}[Z]$, with $W(0)=1$, such that at every sufficiently large inert prime $p$, in the true strict Lubin–Tate coordinate $Y$ and for $q=p^2$,
$$
 [Y^{q-1}]\,W(1/y(P(Y))^2)\,G_1(X(P(Y)))=c_5^q\ne0
 \quad\bmod p.
 \tag{1}
$$
Here $P(Y)$ inside $x,y$ denotes the formal point in the coordinate $Y$, and $c_5$ is a fixed nonzero algebraic number from the rank-zero curve $y^2=x^3+37^5$. The weight is regular at the identity and has poles only at the three nonidentity $2$-torsion points, just as the rational primitive in the [unweighted four-coefficient formula](2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md). The first coefficient with weight one is zero. Formula (1) identifies a nonzero coefficient on the original rank-two conductor source; the prime-dependent, unweighted four-term signed coefficient remains to be evaluated.

## Fixed differential and constant

Define $\mathcal L_j=(G_j+c_j)\eta$ by the full conductor sum of the completed Weierstrass zeta functions $\sum_b w_j(b)\mathcal E_1^*(z+T_b)$. The linear and conjugate-linear terms in the dependence on $z$ cancel because $\sum w_j(b)=0$. The addition law gives the displayed rational-function part; the constant is the sum at $O$. On the short model it has a simple pole with residue $-w_j(b)$ at each $T_b$. The ordinary conductor lattice formula at weight one identifies $c_j$ with a nonzero fixed factor times $L(E_{37^j},1)/\Omega$. In particular $c_1=c_3=0$ by the two proved rank lower bounds and the CM rank-zero theorem. For every $a$ coprime to $f$ the full distribution identity is
$$
 [a]_* \mathcal L_j=w_j(a)^{-1}\mathcal L_j.
 \tag{2}
$$
Indeed summing $\mathcal E_1^*(z+t)$ over $t\in E[a]$ gives $a\mathcal E_1^*(az)$, by summing the lattice translates, and the differential trace contributes $1/a$. Relabel the resulting $T_{ab}$. Applying (2) for one $a$ with $\bar a\ne w_j(a)^{-1}$ expresses $c_j$ algebraically in terms of the trace of $G_j\eta$.

For clarity, $c_5\ne0$ follows within the [degree-74 Yang calculation](2026-12-07-the-ordinary-katz-square-and-full-selmer-bound-for-both-rank-two-lines-at-thirty-seven.md). Take the same split test with $j=5$. The finite chirped Fourier transform is nonzero and the product with the same dyadic vector has a nonzero Fourier coefficient. Its relative norm-13 eigenvalue is the inverse of the primitive sixth-root eigenvalue for $j=1$, since only the split unit character changes. The [complete mass-kernel certificate](2026-12-07-two-rank-two-lines-at-thirty-seven-and-their-common-theta-factor.md) shows the eigenline for $j=1$ has relative eigenvalue $-\omega^2$, and that the entire kernel of evaluation and all its Hecke iterates has relative eigenvalues $1,-1,-\omega^2$. Thus evaluation on the $j=5$ eigenline, of relative eigenvalue $-\omega$, is nonzero. The weight-zero Yang square gives $L(E_{37^5},1)\ne0$. Its rational curve label is [49284.j2](https://www.lmfdb.org/EllipticCurve/Q/49284/). This argument for the constant uses the primitive bad split test and does not infer analytic rank zero from algebraic rank zero.

At good inert primes let $C$ be the absolute Cartier operator on the special fiber over a perfect residue field containing the markings. It maps a simple-pole residue $r$ to $r^{1/p}$ and commutes with separable isogeny trace (equivalently use the sum over translates after a separable pullback). Since all residues lie in $\mu_6\subset\mathbb F_{p^2}$, $C^2\mathcal L_j-\mathcal L_j$ is holomorphic. In (2) one may take $a=112-111\omega\equiv1\bmod 3\cdot37\delta$, $a\equiv\omega\bmod2$. The common eigenvalue for all the $\mathcal L_j$ is $\omega^2$ and its $p^2$-root is itself. The holomorphic line has trace eigenvalue $\bar a$. They remain distinct away from finitely many primes. Thus
$$
 C^2\mathcal L_j=\mathcal L_j.
 \tag{3}
$$

## The weight with the same dyadic pole support

Set $t=1/y^2=1/(X+1)$. The $1296$ values $t(T_b)$ for $b\in(\mathcal O/f)^\times/\mu_6$ are distinct and nonzero. Indeed $X$ is the quotient map by $\mu_6$; a primitive $f$-torsion point is neither a pole of $X$ nor a zero of $y$. Interpolate
$$
 W(0)=1,\qquad W(t(T_b))=\kappa(b)^2=w_5(b)/w_1(b)
$$
to obtain a fixed polynomial of degree at most $1296$. Exclude the finitely many primes of bad reduction of this interpolation and the previously specified data. The differential
$$
 \mathcal D=W(t)\mathcal L_1-\mathcal L_5
$$
has no poles at the conductor marks, since the simple residues cancel there. Its only other possible poles are the three nonzero points of $E[2]$. Every one has residue zero: inversion fixes the point and pulls back $\mathcal D$ to $-\mathcal D$. Their pole orders are at most $2\deg W$ (the functions $G_1,G_5$ are regular there). For $p>2\deg W$, the local coefficient description of Cartier shows that $C\mathcal D$ has no poles: below order $p$ the only polar coefficient it can retain is the residue. Supersingularity gives $C\eta=0$, whence $C^2\mathcal D=0$. By (3)
$$
 C^2(W(t)\mathcal L_1)=\mathcal L_5.
 \tag{4}
$$
On the special fiber the true strict Lubin–Tate coordinate satisfies $\eta=dY$ (differentiate the identity for its logarithm as in the rational-primitive note). Reading the constant of (4) at $O$ proves (1). The same identity holds with $W(t)-1$ in (1), because $C^2\mathcal L_1(O)=0$. This last multiplier vanishes to order at least six at $O$.

## Common inert normalization and scope

The two rank-two curves have the same conductor-marked ray and distinct sextic weights. If $u_j^6=37^j$, the model change from $E_{37^j}$ to $E_0$ identifies their conductor points and sends the original rational part on $E_{37^j}$ to $u_j G_j$ on $E_0$. For inert $p>3$ one has $6\mid p+1$, so $u_j$ can be taken in the unramified quadratic local field. The change between the two strict Lubin–Tate variables is $[u_j]_{\rm LT}$, as follows by linearizing in their common formal logarithm. One cannot generally replace it by multiplication by its linear coefficient in high jets. In the full tame/wild character sum of R1229 (3), however, writing $u_j=\omega(u_j)(1+p d_j)\bmod p^2$ permutes the tame index and translates the wild index by $d_j$. The resulting factor is $\zeta^{\operatorname{Tr}d_j}$, which equals $1$ modulo $\zeta-1$. For the rank-two source the lower two digits vanish, so this factor leaves the normalized quadratic digit unchanged after accounting for the model scalar $u_j$. An order-$q-1$ tame coefficient with $n=k(q-1)$ retains the finite character $\kappa^j$ in its classical weight $n+1$; the equality of the two cubed CM characters does not identify these particular coefficients.

The genuine first and second fixed rational-primitive powers also do not implement (4) by themselves. In the notation $U(Q)=A(Q)^p$ at a conductor point, the function $A$ has $\mu_6$-type $-1$. The residue of $C(U^k\mathcal L_1)$ divided by the character $w_5$ acquires $A(Q)^k\epsilon_0(b)^2$, which scales by $\nu^{-k-2}$ along a full unit orbit. Its direct projection onto the $w_5$ residues is zero for $k=1,2$. After starting with $C\mathcal L_1$ instead, a nonzero projection requires $k\equiv0\bmod6$. The outside powers, the complete Teichmüller projection, and the moving poles in the actual four-coefficient formula remain relevant. An identity using those actual operations to yield (1) or another fixed nonzero readout would be a further arithmetic input.
