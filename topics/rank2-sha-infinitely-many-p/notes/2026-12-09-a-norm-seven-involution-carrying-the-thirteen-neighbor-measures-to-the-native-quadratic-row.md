# A norm-seven involution carrying the marked thirteen-neighbor measures to the native quadratic row

Use $K=\mathbf Q(\delta)$, $\delta^2=-3$, the discriminant-three algebra $K+jK$, $j^2=-1$, $ja=\bar a j$, and the same rational definite weight-two vector $f$ of $E:y^2=x^3+225$ as in [the unmarked norm-thirteen shell](2026-12-09-the-unmarked-norm-thirteen-shell-of-the-original-definite-row-and-its-quadratic-toric-component.md). At $13$ denote the spherical root by $o$ and its fourteen neighbors by $x\in\mathbf P^1(\mathbf F_{13})$, using first coordinate divided by second. Write $v_x=R(g_x)f$ where the local element $g_x$ carries $o$ to $x$. This does not depend on its right maximal-compact factor. The original $p$-spherical root values of $v_x$ on the two axes are zero. For the six nonzero squares they equal one fixed $w\ne0$, and for the six nonsquares they equal $-w$. Nonvanishing is certified by the exact finite Hecke calculation in the cited source.

Let $\chi$ be the quadratic character of $\mathbf F_{13}^\times$, extended by zero at $0,\infty$, and set
$$
 U_\pm=\tfrac16\sum_{\chi(x)=\pm1}v_x,\qquad
 v_\chi=\sum_x\chi(x)v_x=6(U_+-U_-).
$$
The vector $v_\chi$ gives the nonzero toric period for the genuine quadratic character $\epsilon_{13}\circ N_{K/\mathbf Q}$, whose two elliptic factors are both $y^2=x^3+494325$ of rank zero. Thus $U_+$ already has a nonzero fixed root mass, and no negative weights occur in its definition. The native study-prime measure is $\Theta_f$ on the pure wild branch at a sufficiently large good split ordinary prime $p$. Write
$$
  C=[\tau]+[\tau^{-1}],\qquad a=a_{13}(E)=-7,\qquad
  \tau=\langle\lambda/\bar\lambda\rangle
$$
for a generator $\lambda$ above thirteen. The brackets denote the two true translations of principal slopes; the sum does not depend on the axis orientation.

There are exact equalities in the bounded principal Iwasawa algebra:
$$
 \Theta_{(R(q_{13})-1/6)v_\chi}
        =\frac{7C-a}{6}\Theta_f,\qquad
 \Theta_{R(q_{13})U_+}=\frac{2C+a}{18}\Theta_f,
 \qquad q=\delta+2j,\quad q^2=-7 .                                  \tag{1}
$$
Here $R(q_{13})$ acts at thirteen alone. The two multipliers have augmentations $7/2$ and $-1/6$. In particular each is a unit at the indicated study primes. The first formula removes the entire unknown reference measure with its actual coefficient. In the second formula the average of six genuine neighbors requires just one rotation. Both identify the original quadratic coefficient, including its normalization at the augmentation ideal, in a fixed, rotated reading.

## The complete finite permutation and the comparison of measures

The pure wild measure has the same value on all six $v_x$ with a fixed nonzero $\chi(x)$. Indeed the projective rotations of the two coordinates by the rational old torus units give $\mu_3$ at thirteen, and rational $\delta$ supplies the other sign, including the trivial distinguished uniformizer character at three. The combined six rotations also act at the study place by roots of unity; they leave a pure wild test invariant. This argument works on both the terminal vertex and its parent and therefore concerns the entire measure. At the two axes rational reduction by $\lambda$ or $\bar\lambda$ instead gives $[\tau]$ or $[\tau^{-1}]$ on $\Theta_f$. In particular
$$
 \Theta_{v_\infty+v_0}=C\Theta_f,\qquad
 6\Theta_{U_++U_-}=(a-C)\Theta_f.                                   \tag{2}
$$
The second identity is the genuine spherical Hecke relation of $f$ at thirteen.

For $\delta\equiv6\bmod\lambda$ the matrix of $q$ on residue lines sends $y$ to $(3y-1)/(y-3)$. It is an involution, and sends $\infty,0$ to $3,9$, respectively, both squares. For the conjugate marking it is conjugated by $y\mapsto-y$, which preserves both square classes. To determine the internal counts, evaluate the full sum
$$
      \sum_{y\in\mathbf F_{13}}\chi\bigl(y(y-3)(3y-1)\bigr)=2.
$$
The zero entries occur at $0,3,9$, the positive entries at $1,2,5,7,8,12$ and the negative entries at $4,6,10,11$. This is the product of the incoming and outgoing characters on the nonaxial part. From each square-source block two exits are axial, and from the nonsquare block there are no axial exits. The two inverse axial points are themselves squares. If $b$ counts exits from squares to squares, then there are $4-b$ mixed exits in each direction, and $2+b$ from nonsquares to nonsquares. The displayed sum equals $4b-6$, whence $b=2$. Thus for each of the following vectors the complete coefficients after $R(q_{13})$ can be replaced, **when taking the pure wild measure**, by the listed combinations:
$$
\begin{array}{c|l}
 v_\infty,\ v_0 & U_+\ \text{for each}\\
 U_+ & (v_\infty+v_0)/6+U_+/3+U_-/3\\
 U_- & U_+/3+2U_-/3 .
\end{array}                                                         \tag{3}
$$
The entries represent averages over the indicated residue classes. They do not assert equality of individual vectors in the full fourteen-neighbor representation. Subtracting the last two rows and multiplying by six gives $(v_\infty+v_0)-2U_-$ at the level of the measure. Since $v_\chi/6=U_+-U_-$, formulas (2) and (3) now give both identities (1). In particular the two different nonzero augmentations in (1) are determined on the actual fourteen edges.

## The same identities with a genuine study-prime fractional linear test

There is a rational realization that puts all non-thirteen changes in the formulas. For any vector $v$ spherical at $p$, extend the ordinary boundary measure before its restriction to the unit slopes: on the shadow of a vertex $z$ at depth $h\ge1$ the value is
$$
        \alpha^{-h}\bigl(v(z)-\alpha^{-1}v(\operatorname{parent}z)\bigr).
$$
Use the same fixed away-from-$p$ arguments in both entries, with the ordinary unit root $\alpha$ of $E$. This defines a bounded measure $\mathcal B_v$ on $\mathbf P^1(\mathbf Q_p)$ by spherical adjacency. For a continuous test $\Phi$ on the principal units write
$$
     \Phi_0(t)=\mathbf1_{\mathbf Z_p^\times}(t)\Phi(\langle t\rangle)
$$
on the whole projective line, with zero off the unit annulus. Then $\Theta_v(\Phi)=\mathcal B_v(\Phi_0)$.

The quaternion $q$ has norm seven. At $7$ its matrix has unit-slope image, and its inverse gives the same projective involution exchanging the root with that neighbor. At $2,3,5$ it is an integral unit; its action on the specified old vector is retained. For $v=U_+$ or $v_\chi$ put
$$
       v^{(q)}=R(q_2^{-1}q_3^{-1}q_5^{-1}q_7^{-1})v,\qquad
       m_q(t)=\frac{\delta t-2}{2t-\delta}.
$$
Here the subscripted elements are idelic elements supported at different primes. At thirteen $q$ is a unit, while at every other unlisted finite place $v$ is spherical. On evaluating $R(q_{13})v$ at a $p$-vertex, rational left multiplication by $q^{-1}$ removes its component at thirteen, inserts the four specified finite components and replaces that vertex by its image under $q_p^{-1}$. Weight two contributes no archimedean coefficient. The study matrix is a unit and preserves the central vertex and the parent map. Hence for **all** these tests
$$
        \Theta_{R(q_{13})v}(\Phi)=
                   \mathcal B_{v^{(q)}}(\Phi_0\circ m_q).            \tag{4}
$$
The affine denominator of $m_q$ and the full unit indicator in (4) are both required. For example, for the second moment take $\Phi(\langle t\rangle)=\log_p(t)^2$. Since the native mass and first moment vanish exactly, (1) gives in the original log coordinate
$$
 \mathcal B_{U_+^{(q)}}\bigl(\mathbf1_{m_q(t)\in\mathbf Z_p^\times}
                                  \log_p(m_q(t))^2\bigr)
                   =-\tfrac16\,\Theta_f(\log_p^2).                  \tag{5}
$$
The expression on the left is defined by zero outside the indicated clopen set. Likewise the difference of the mixed reading of $v_\chi^{(q)}$ and one sixth of the unmoved reading of $v_\chi$ equals $(7/2)\Theta_f(\log_p^2)$. This applies to the full quadratic coefficient over $\mathbf Q_p$, prior to reduction modulo $p$. The statements with the binomial-coordinate second coefficient follow from vanishing of the two lower coefficients of the respective right hand sides. Thus the criterion for the usual $p$-primary Tate–Shafarevich group from the definite comparison has an equivalent fixed mixed reading. The independent nonzero scalar $w$ is its unrotated spherical mass. Its existence does not determine the value of (5).

## Replacing the seven-neighbor insertion by its full spherical equation

One can restore a spherical input at seven and use a single specified thirteen-neighbor. Denote by $[\tau_{13}]$ the translation for $v_\infty$, and by $C_7=[\tau_7]+[\tau_7^{-1}]$ the sum of translations for the two axes above seven. In the same marking $\delta\equiv6$ modulo the chosen prime above thirteen, let $v_3,v_9$ be the actual translates belonging to the slopes $3,9$. Then
$$
\begin{aligned}
 \mathcal B_{R(q_3^{-1}q_5^{-1})v_3}(\Phi_0\circ m_q)
   &=\frac{a_7-C_7}{6}[\tau_{13}]\Theta_f(\Phi),\\
 \mathcal B_{R(q_3^{-1}q_5^{-1})v_9}(\Phi_0\circ m_q)
   &=\frac{a_7-C_7}{6}[\tau_{13}^{-1}]\Theta_f(\Phi).               \tag{6}
\end{aligned}
$$
On the right each group-ring operator acts on the measure before evaluation at $\Phi$. Under the conjugate marking take the two images of $\infty,0$ under the corresponding involution instead. Both single-edge inputs before the displayed old rotations have the nonzero spherical root value $w$. The old two-adic factor in (4) can be omitted here because $q_2=\delta+2j$ is a unit congruent to $1$ modulo two and hence acts by $+1$ in the sign type.

To prove the first equation apply $T_7$ to $v_\infty$. It is spherical at seven, with $a_7=-4$. The two axial terms give $C_7\Theta_{v_\infty}$. Indeed rational reduction by a principal generator above seven preserves the thirteen-axis lattice up to an integral torus unit, including on right translating the original spherical vector. Its other good components are spherical and its original old components act on their toric lines by one. The six remaining seven-neighbors form a single orbit of the global rotations on nonzero slopes in $\mathbf F_7$. As for (2), the $\mu_3$ from rational units and the extra sign from $\delta$ preserve the thirteen-axis, the old toric character and the pure wild test. Consequently the six associated measures have the same value on every $\Phi$. One of them is the neighbor of $q_7$, since its image has slope $\delta/2=\pm1\bmod7$. This gives
$$
   \Theta_{R(q_7)v_\infty}
       =\tfrac16(a_7-C_7)\Theta_{v_\infty}.
$$
This time rational left multiplication by $q^{-1}$ at a study-prime vertex removes the component at **seven**. At thirteen it inserts $R(q_{13}^{-1})v_\infty=v_3$, since the projective involution carries $\infty$ to $3$. The old three- and five-adic factors, the fractional linear change at $p$, and its unit indicator remain. This proves (6) for the first neighbor. The same calculation starting with $v_0$ uses $q_{13}^{-1}(0)=9$. This proves both rows while keeping all eight seven-neighbors. No auxiliary incidence is applied to the quaternion generators in (6).

The two multipliers in (6) have augmentation $(-4-2)/6=-1$. In particular either single mixed logarithmic square equals $-\Theta_f(\log_p^2)$ exactly, since the native two lower moments vanish. The unmoved $K$-period at the selected thirteen-edge and the transported period are different: the image of a thirteen-axis for $K$ is an axis for the conjugate torus, while it belongs to the square off-axis orbit for the original torus. Thus the independent mass $w$ calibrates the unmoved boundary test; a further nonvanishing input for the specific mixed kernel in (6) is still required.