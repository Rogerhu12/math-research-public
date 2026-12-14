# R3450 — A moving addition formula for the two rank-zero CM sources and the complete differential product module of the original rank-two function

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-moving-addition-formula-for-the-two-rank-zero-cm-sources-and-the-complete-differential-product-module-of-the-original-rank-two-function.md)。以下保留全部证明正文。

# A moving addition formula for the two rank-zero CM sources and the complete differential product module of the original rank-two function

Keep the actual rank-zero functions $A=G_{5625}^{[90]}$, $B=G_{32400}^{[90]}$, the original $G=G_{225}^{[90]}$ and the primitive rank-zero function $U=G_{810000}^{[45]}$ from the [fixed rank-zero product](../notes/2026-12-14-two-rank-zero-cm-functions-project-exactly-to-the-original-rank-two-source-with-a-nonzero-jacobi-factor-and-a-quadratic-height-trace-determinant.md). Use the $z-T_t$ convention, the fixed hexagonal period lattice, and write $\eta_1,\eta_2,\chi,\rho=\eta_1\eta_2/\chi$ for the respective old residue weights. The nonzero scalar in the fixed formula is denoted by $C$. Define the following explicit meromorphic function:
$$
 K(D)=C\,
  \frac{4\rho(2)U(D)-2U([2]D)}
       {(4\rho(2)-2)U(0)}.                                          \tag{1}
$$
In particular it is regular at zero with $K(0)=C$. It has a genuine simple pole at every primitive label of exact CM order $(90)$: there $U(D)$ is regular and $U([2]D)$ has a simple pole. All its poles are supported on torsion annihilated by $90$. The values refer to the same fixed rational curve with the common old period normalization.

For generic $X,Y$ the function of $z$
$$
                         A(z+X)B(z+Y)
$$
has two disjoint simple-pole sets, at $T_t-X$ and $T_t-Y$. On each set take the component of its actual residues with character $\chi$, normalizing the corresponding elliptic function to the translate of $G$ with precisely those residues. This defines the moving polar projection uniquely, killing constants and the other old residue characters. Then
$$
           \Pi_{\chi}^{\rm mov}\big(A(z+X)B(z+Y)\big)
                                =K(X-Y)\,G(z+Y).                     \tag{2}
$$
The entire contribution on the $T_t-X$ set is zero. Formula (2) extends meromorphically from the disjoint-pole locus. For a fixed common center and arbitrary derivative orders there is a simultaneous formula using genuine old CM isogeny traces. Put $\partial=d/dz$ in the invariant-differential coordinate and $C_t=\partial^t K(0)$. For all $i,j\ge0$,
$$
     \Pi_\chi\big((\partial^i A)(\partial^j B)\big)
         =\sum_{r=0}^{j}(-1)^{j-r}\binom jr
                          C_{i+j-r}\,\partial^rG.                   \tag{3}
$$
Here $\Pi_\chi$ keeps every principal-part order, takes the original character on the pole labels at each order and kills constants. The constants $C_t$ vanish precisely for $6\nmid t$. The surviving $t=0$ is the previously proved rank-zero center comparison. For positive multiples of six their nonvanishing follows from absolutely convergent Euler products.

## The two actual polar coefficients

Write $D=X-Y$ and use $z+Y$ as elliptic variable. For $D$ away from collisions, the coefficients of the two old residues in (2) are
$$
 K_B(D)=\frac1{|U_{90}|}\sum_t\bar\chi(t)\eta_2(t)A(D+T_t),\qquad
 K_A(D)=\frac1{|U_{90}|}\sum_t\bar\chi(t)\eta_1(t)B(T_t-D).
                                                                    \tag{4}
$$
Both are genuine elliptic functions of $D$. We show that the second is identically zero, including away from the order-zero specialization in the fixed result. At $\delta\mid3$ in $\mathcal O=\mathbf Z[\omega]$, the modulus is $\delta^4$. The weight $\eta_1/\chi$ has conductor at most $\delta^3$ (the cubic character of $5$), while $\eta_2$ is primitive at $\delta^4$. Extend the multiplicative weights by zero to all residue classes. The first weight is invariant under additive translation by $\delta^3$ locally. The average of the second over the additive lifts of any class modulo $\delta^3$ is zero. At a unit residue the lifts are its translates by the multiplicative group $1+\delta^3$ on which the character is nontrivial; the nonunit lifts have zero weight. Therefore the two additive convolutions have disjoint local Fourier supports, and their convolution is identically zero. Group the finite $Z$-sums defining $K_A(D)$ by the difference of the old labels. Each coefficient is such a zero convolution, so no constant survives.

For $K_B$, write $\xi=\eta_2/\chi$. Group the $Z(D-T_y)$ terms by $y=s-t$ where $s$ is the pole label from $A$. Their numerator residue is
$$
                      \sum_t \xi(t)\eta_1(t+y).                       \tag{5}
$$
On the primitive modulus $f_0=45$, scaling $y$ by a unit multiplies (5) by $\rho$ of that unit. If $y$ is a nonunit, its stabilizer has an element where $\rho$ is nontrivial, because $\rho$ is primitive at every prime of $f_0$. Thus the $f_0$-factor is a single constant times $\rho(y_0)$, extended by zero. This constant is nonzero: the corresponding Jacobi factor in the fixed product was nonzero by the conductor-four computation for $\eta_1/\rho$ at $\delta$, and the finite-field Jacobi factor at five was also nonzero. Equivalently this will follow by comparison with the known value at $D=0$ below.

At $2$, $\xi$ and $\eta_1$ are inverse nontrivial characters of $\mathbf F_4^\times$. Here (5) equals three at $y=0$, and minus one at every other $y$: as $t$ runs away from zero and $-y$, $(t+y)/t$ runs through the nonzero elements other than one. The point with old label $y_0$ and vanishing two-component has $f_0$-coordinate $y_0/2$ by Chinese remaindering. With the common nonzero factor suppressed, (5) therefore gives
$$
  \begin{split}
    K_B(D)&\ \propto\ 
       \sum_{y_0}\rho(y_0)
       \left(4Z(D-T^0_{y_0/2})
            -\sum_{V\in E[2]}Z(D-T^0_{y_0/2}-V)\right)\\
       &=4\rho(2)\,U(D)-2U([2]D),
  \end{split}                                                        \tag{6}
$$
where $T^0$ uses the $45$-labels. We used the completed zeta distribution on the full $2$-kernel. In particular $K_B$ has no pole at $D=0$. Its value there is exactly $C$: expand each $A(D+T_t)$ in its Laurent series, observe that the averaged pole coefficients sum to zero since $\rho$ is nontrivial, and use the surviving finite parts in the [Jacobi calculation](../notes/2026-12-14-two-rank-zero-cm-functions-project-exactly-to-the-original-rank-two-source-with-a-nonzero-jacobi-factor-and-a-quadratic-height-trace-determinant.md). Since $U(0)\ne0$, this fixes the proportionality constant and gives (1) and (2). The moving projection just defined is a projection of the actual two labelled sets of poles. It does not assert that an arbitrary translation in the elliptic argument fixes the prime-conductor modular symbol.

## Every principal part of every derivative product

At the common old poles, the functions $\partial^r Z(z-T_t)$ for $r\ge1$ have only their top principal part, with coefficient $(-1)^r r!$. At $r=0$ the residues of our old character sum to zero, so the corresponding sum of completed zetas is elliptic as well. Fix a nonreal $\gamma\equiv1\bmod90$ whose powers $\gamma^k$ for $1\le k\le i+j+2$ are distinct from one another and from $N\gamma$. One can use a generator of a split prime in that ray, which is not associated to its conjugate. The CM pushforwards $T_\gamma$ act on a pole-order-$k$ block by $\gamma^k$ and on constants by $N\gamma$. Lagrange interpolation selects each pole order in characteristic zero. On that order use the angular average from $a^{-k}T_a$, with $a$ running through fixed lifts of the old units and with the $\chi$ weights. Thus $\Pi_\chi$ in (3) can be constructed without prescribing nongeometric permutations of algebraic coefficients.

For a direct coefficient calculation, the highest possible pole order $i+j+2$ has residues proportional to $\eta_1(t)\eta_2(t)$. Its $\chi$ projection vanishes since $\rho$ is nontrivial. For an order $r+1$ coming from the pole of $\partial^j B$ times a regular Taylor coefficient of $\partial^i A$, necessarily $r\le j$. The Laurent coefficient is
$$
   \frac{(-1)^j j!}{(j-r)!}\eta_2(t)
       \operatorname{fp}(\partial^{\,i+j-r}A)(T_t),
$$
where $\operatorname{fp}$ takes the constant term. By (4) its projected finite-part average is $C_{i+j-r}$. Dividing the Laurent coefficient by $(-1)^r r!$ to convert it into $\partial^rG$ gives the coefficient in (3). The contribution from the pole of $\partial^i A$ contains a derivative of the identically zero $K_A$ and vanishes. The finite-part calculation is valid under differentiation: one subtracts the unique negative Laurent monomial before evaluating the regular series. Equivalently (3) has exponential generating function $K(X-Y)G(z+Y)$.

Formula (1) gives explicitly
$$
   C_t=C\,\frac{4\rho(2)-2^{\,t+1}}{4\rho(2)-2}\,
                                     \frac{U^{(t)}(0)}{U(0)}.         \tag{7}
$$
The six-unit symmetry of $U$ forces $U^{(t)}(0)=0$ when $6\nmid t$. If $6\mid t$ and $t\ge6$, termwise differentiation of the zeta series is absolutely convergent and, up to nonzero period, fixed conductor and factorial factors, gives
$$
                \sum_{\alpha\in\mathcal O\setminus\{0\}}
                         \frac{\rho(\alpha)}{\alpha^{t+1}},
$$
with the finite weight extended by zero at nonunits modulo $45$. For these indices $\rho(e)=e=e^{t+1}$ on global units; dividing the sum by six gives the absolutely convergent Hecke Euler product over ideals, nonzero since $(t+1)/2>1$. The elementary factor in (7) is also nonzero at these indices. This proves the stated precise support.

There is an exact matrix implication. For any linear functional $h$ on the derivatives, in any characteristic-zero coefficient field, the leading $m$ by $m$ matrix of (3) factors as
$$
 \left(C_{i+k}\right)_{0\le i,k<m}
 \left({\bf1}_{k\le j}(-1)^k\binom jk\,h(\partial^{j-k}G)\right)_{0\le k,j<m}.
                                                                    \tag{8}
$$
Its determinant is $(-1)^{m(m-1)/2}h(G)^m\det(C_{i+k})$. Thus the high derivatives in this *leading* determinant are all on the reference side. Using nonleading minors or finer integral lattices would require a separate argument. In (8) at varying $m,p$, characteristic-zero Lagrange projectors are not automatically integral: their denominators include the differences between the indicated eigenvalues.

For rational markings $P_i,Q_j$, translating the elliptic variable back by $-Q_j$ after (2) gives precisely $K(P_i-Q_j)G(z)$. This puts the original unshifted prime-conductor linear functional on the original factor with coefficient $K(P_i-Q_j)$. Without that recentering the factor is $G(z+Q_j)$, whose reading can have different Frobenius behavior by the [fixed-translation theorem](../notes/2026-12-14-every-fixed-rational-point-combination-that-cancels-the-mixed-frobenius-error-reduces-to-the-original-angle-and-the-cubical-miller-boundary-has-unit-constant-one.md). Equation (2) identifies the genuine complementary elliptic source for this marked matrix. The bounds for its common denominators and a cross-prime comparison giving more than one copy of the original scalar are separate arithmetic matters.
