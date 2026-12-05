# The Hamilton involution on both integral packets and the native first-layer interpolation

**Proved intermediate result.** Use the two fixed definite vectors and the exact original comparison of [R36](R36-fixed-definite-form-and-integer-potentials-for-the-original-series.md), its old neighbors, and compatible $G_j=\mathbf Z/p^{j-1}\mathbf Z$ of the definite packet comparison. In this note $p$ is a sufficiently large split study prime, $d$ is $137$ or $219$, and $\Theta_j\in\mathbf Z[G_j]$ is the actual unstabilized fixed-vector class sum. The ordinary stabilized series is $\theta$; its second coefficient is $s=[T^2]\theta$. The letter $J$ denotes the quaternion generator perpendicular to $i$ in the Hamilton algebra, with $J^2=-1,\ Ji=-iJ$; it does not denote a central value. All local choices for the moving place are taken identically in the two rows.

### One common reflection of the two complete integer packets

In a split integral eigenbasis for the Gaussian torus at $p$, $J=\left(\begin{smallmatrix}0&a\\ b&0\end{smallmatrix}\right)$ with $a,b\in\mathbf Z_p^\times$ and $ab=-1$. This follows from $Ji=-iJ$ and the fact that $J$ is a Hurwitz unit. On the vertices $x_j(u)=\mathbf Z_p(u,1)+p^j\mathbf Z_p^2$, up to homothety, it sends $u$ to $\kappa_p/u$, $\kappa_p=a/b=-a^2$. Put $h=\ell(\kappa_p)$, taking its image in each $G_j$. Then at every $j$ and in both rows the integer coefficients satisfy
$$
                  \Theta_j(k)=\Theta_j(h-k).                          \tag{1}
$$

Here are the old-place factors, including their common sign. Let $U_d$ be the product of the local unit quotients at the marked odd places (order $136$ or $288$), and $V_d(x)=\sum_{t\in U_d}\tau_d(t)\Phi_d(x\,t\,g_d)$, as in R16. Representatives in $t$ have trivial component at $p$, and $\Phi_d$ includes its fixed dyadic toric vector. The order here is $V_d(g)=\sum_t\tau_d(t)\Phi_d(g\,t_{\rm old}\,g_d)$: an old state $c$ lies to the left of $t_{\rm old}$. Thus left transport by a rational quaternion sends that state to $\alpha^{-1}c$ and retains the old translates in their original order. An arbitrary finite value $V_d(cg_p)$ is not being identified with a complete toric period; only the specified unweighted sums below have that interpretation. The class-number-one presentation of the packet gives
$$
 \Theta_j(k)=\frac12
    \sum_{\substack{u\in(\mathbf Z/p^j)^\times\\\ell(u)=k}}V_d(x_j(u)).
                                                                    \tag{2}
$$
The common global Gaussian-unit quotient has order two. Use left invariance by the rational quaternion $J$. At all unmarked finite places away from $p$, $J$ fixes the spherical vector, and at infinity the definite weight is zero. In the dyadic division representation $J$ normalizes the chosen one-dimensional $\tau_2^{-1}$-eigenspace: it conjugates the torus character to itself since the character is quadratic and trivial on the center. It acts on that line by a sign as $J^2=-1$ is central. At every old odd place, conjugation carries a variable torus unit to its inverse modulo center. It thus preserves its weight $\tau_d(t)$. The image of the chosen old neighbor is another torus translate of it. At a split old place $q=137,73$ the ratio of the correction for a unit slope $s_0$ is $-a_q^2/s_0^2$ by the same antidiagonal computation. The old ramified quadratic on these units is the Legendre symbol, and $q\equiv1\bmod4$, so this correction has sign $+1$. At $3$ the torus units modulo the center act transitively on the four neighbors; the correction is a fixed unit class, independent of $p,j$. The sign resulting from all places except $p$ is therefore fixed in each row.

For the $137$ row its dyadic place is identical to that of the untwisted rank-zero reference $E_1$ since $137\equiv1\bmod8$, while the additional split correction is $+1$. For $219$ compare the rank-zero $E_3$: the dyadic character is identical since $73\equiv1\bmod8$, and the old character on the units at $3$ and its chosen genuine neighbor are identical; the additional split $73$ correction is $+1$. Take the same dyadic vector and old neighbor in each reference comparison. In the reference packet before adding any moving prime, the unweighted toric period is nonzero. Its global value by the Waldspurger formula has the nonzero factor $L(E_1,1)^2$ or $L(E_3,1)^2$; both rank-zero central values are the fixed reference values used in the original comparisons. At $2$ the vector lies in its prescribed toric line, at $3$ when present the factor for this nontrivial unit character and its genuine neighbor is $(1-\phi_2)/4>0$ before fixed normalizations, and all remaining spherical and archimedean factors are nonzero. Applying the rational $J$ to this nonzero reference period shows that its common old sign is positive. This proves (1) for both original rows, regardless of their own central vanishing.

Consequently $\widetilde\Theta_j=[-h/2]\Theta_j$ is invariant under inversion as an ordinary integer group element; multiplication by two is bijective on $G_j$. This is a common compatible half-translation for both rows, and commutes with the two stabilized old distributions. For a primitive principal character $\chi$ of conductor $p^j$, the actual algebraic integer $Z_j(\chi)=16B_d^2p^jJ_d(\chi)J_d(\chi^{-1})$ in the real cyclotomic field equals
$$
                    Z_j(\chi)=b_d^2\widetilde\Theta_j(\chi)^2.        \tag{3}
$$
Indeed the value of the integer symmetric vector is real at every complex embedding; its absolute square is unchanged by the translation and is the one in the definite packet formula. In particular $b_d\widetilde\Theta_j(\chi)$ is itself a real algebraic integer, by the integrality of its square, and every corresponding global rational norm is an ordinary perfect square. The parity of the one-variable $\lambda$ invariant also follows from the earlier signed square of [421b R49 (6)](../../Astra-TwoSha-421b40c0-20261203/results/R49-ordinary-serre-tate-measure-and-the-original-signed-square.md) and its R62 comparison; the content of (1)–(3) is the literal common reflection of these global integer class sums. An additional consequence for the integer potentials of the definite packet formula is that each primitive energy $t_{d,p,j}/b_d^2$ is even. Center $\Theta_j$ by this translation. For any integer solution $\Delta Y_j=\widetilde\Theta_j$, the difference $Y_j^\#-Y_j$ is a constant vector and changes sign under inversion, so it is zero. In the sum over unordered pairs of children within each parent, reflection pairs all summands except those on an inversion-stable pair; the latter has identical values at its two entries.

### The actual first digit from norm-$p$ quaternions

In the coordinates fixing the two torus axes, set
$$
 g_u=\begin{pmatrix}p&u\\0&1\end{pmatrix},\quad
 q_p(a)=\frac{a^{p-1}-1}{p}\bmod p,\quad
 W_i(x)=\sum_{t\in\mathbf F_p}t^i V_d(xg_t)\quad(i=0,1,2).
$$
Use $a=1,\dots,p-1$, $t=0,\dots,p-1$ as ordinary integer lifts. The product $g_ag_t$ reaches exactly the vertex $x_2(a+pt)$, and
$\ell(a+pt)\equiv t/a-q_p(a)\bmod p$, by the binomial expansion of the $(p-1)$-st power and $\ell(1+p)=1$. The true first moment vanishes modulo $p$, since $\theta\in T^2$ and $\theta_2=\bar\pi^{-2}\Theta_2$. Thus $2[T^2]\Theta_2=\sum k^2\Theta_2(k)\bmod p$. The factor of two in (2) accounts for the remaining normalization. At each parent all $p$ neighbors except the original base vertex are its children, so $W_0(g_a)=a_p(E_1)V_d(g_a)-V_d(1)$ by the spherical Hecke equation. Here $V_d(1)=0$: it is a nonzero constant times the unweighted old toric period, whose central factor $L(E_d,1)^2$ is zero. In particular
$$
 4\bar\pi^2s\equiv\sum_{a=1}^{p-1}
       \left(a^{-2}W_2(g_a)-2q_p(a)a^{-1}W_1(g_a)
                        +q_p(a)^2 a_p(E_1)V_d(g_a)\right)\pmod p.     \tag{4}
$$

The $p^2-p$ child evaluations in this formula can all be removed. For each $a$, choose a norm-$p$ Hurwitz quaternion $\alpha_a$ with local image lattice $g_a\mathbf Z_p^2$. To see existence, the integral quaternions mapping into that local lattice form a right ideal of index $p^2$, trivial at other primes. The Hurwitz norm-Euclidean property gives a generator, and its norm is $p$ by that index. Consequently $u_a=\alpha_{a,p}^{-1}g_a\in{\rm GL}_2(\mathbf Z_p)$. Transferring $\alpha_a^{-1}$ across the left rational quotient replaces all factors away from $p$ by one fixed-level state $c_a$. Explicitly its components there are those of $\alpha_a^{-1}$, units since its norm is $p$, with the fixed old function $V_d$ retained. Outside the fixed finite level they act trivially; at the fixed level the possible right cosets in the product of local compact unit groups modulo the open stabilizer of $V_d$ form a finite set independent of $p$. At infinity the representation is trivial. For each such state tabulate all first neighbors $B_c(b)=V_d(c\,x_1(b))$ for $b\in\mathbf P^1(\mathbf F_p)$, where $x_1(\infty)$ is the line at infinity. Computing this whole finite family takes only the same $p+1$ norm-$p$ generators and the fixed level actions.

For a given $a$, $u_a\bmod p$ maps the child label $t$ bijectively to $b\ne b_a=u_a\infty$. The local label map is the ordinary fractional linear action. Choose the standard chart if $b_a$ is finite, and the chart obtained by inversion otherwise, so the omitted $b_a$ is finite. Use the associated chart for the $B_c$ table as well, requiring at most two tables per state. The inverse transformation on the complement has the form
$$
                          t=A_a+\frac{L_a}{b-b_a},\qquad
                          L_a\ne0;
$$
at infinity the rational term is zero. Let $P_c(X)\in\mathbf F_p[X]$, of degree at most $p-1$, be the interpolation polynomial for the finite entries of this table. The finite rational identity
$$
 \sum_{b\in\mathbf F_p}\frac{B_c(b)}{X-b}=-\frac{P_c(X)}{X^p-X}
$$
follows from its residues and its vanishing at infinity. At $X=b_a+z$ the right side is $P_c(b_a+z)/(z(1-z^{p-1}))$. Its constant and linear coefficients are $P_c'(b_a)$ and $P_c''(b_a)/2$ for $p>3$. Thus for the denominator convention $b-b_a$ the two sums of $B_c(b)/(b-b_a)^r$, over $b\ne b_a$, are $-P_c'(b_a)$, $-P_c''(b_a)/2$, respectively; the point at infinity contributes zero to them. The desired complete reading is
$$
 \boxed{\quad 4\bar\pi^{2}s\equiv
 \sum_{a=1}^{p-1}\left(
       h_a^2\,a_p(E_1)V_d(g_a)
       -2h_a l_a P_{c_a}'(b_a)
       -\frac{l_a^2}{2}P_{c_a}''(b_a)
                          \right)\pmod p,\quad}                       \tag{5}
$$
with $h_a=A_a/a-q_p(a)$ and $l_a=L_a/a$. Formula (5) uses just the first-neighbor packet, at the fixed list of old states, and ordinary first and second derivatives of its interpolation polynomials. Every normalization in (4) is retained. Changing a Hurwitz generator changes its coordinate chart and old state together and leaves (4), hence the sum in (5), unchanged.

The fixed spherical eigenvalue supplies the zeroth term of (5). The degree bound on $P_c$ here is $p-1$; lower derivative order does not bound its degree independently of $p$. The local calculation recovers all children without new norm-$p^2$ quaternions. It does not prove that (5) is nonzero at infinitely many study primes.

### Primary generators and conjugate parents

One can make the points and both jet weights in (5) explicit with a single chart. Choose the split realization of the Hamilton quaternions and the Gaussian axis as
$$
 z+wJ\longmapsto
 \begin{pmatrix}z_+&w_+\\-w_-&z_-\end{pmatrix}.
$$
This is obtained by an integral rescaling of one of the two Gaussian eigenvectors if initially $J$ has antidiagonal entries $a,b$ with $ab=-1$. Changing that choice scales every unit-slope coordinate by the same unit, and hence translates $\Theta_j$ by a single principal group element. Since its constant and linear coefficients vanish, its second coefficient is unchanged. Use these standard coordinates in what follows.

For each of the $p+1$ parent right ideals of norm $p$ there is a unique Lipschitz quaternion generator whose real coordinate is $1\bmod4$ and whose other three coordinates are even. Here is the normalization directly. Hurwitz right generators form an orbit under the 24 units of the Hurwitz order. For an integral generator of odd norm exactly 8 of its unit translates are integral: the eight integral units preserve integrality, while multiplication by any of the sixteen half-integral units gives four half-integral entries, since the sum of its coordinates is odd. An initially half-integral generator has an integral translate: write its doubled coordinates as four odd integers $r_i$; choose a half-unit with doubled coordinates $s_i=\pm1$ such that its quaternion is congruent coordinatewise to twice the conjugate of the given generator modulo 4. Their product has doubled-numerator product congruent to $\sum r_i^2=0\bmod4$ in its real component and zero in the imaginary components. Dividing by four gives an integral quaternion. An integral quaternion of norm $p\equiv1\bmod4$ has precisely one odd coordinate, by reduction modulo four. An integral unit moves that coordinate to the real place and its sign is determined by the congruence $1\bmod4$. This proves the uniqueness.

Write this generator as $\alpha_a=z+wJ$, and denote its matrix entries by $A,B,C,D$ in row order. For a nonaxis parent $a\in\mathbf F_p^\times$, both Gaussian integers $z,w$ are nonzero: otherwise the image line is a Gaussian eigendirection. Their positive norms sum to $p$. Therefore all four entries are $p$-adic units. With fixed integral representative $a$, $A/C\equiv B/D\equiv a\bmod p$, and
$$
 u_a=\begin{pmatrix}
 D&(Da-B)/p\\
 -C&(A-Ca)/p
 \end{pmatrix},\qquad
 b_a=-D/C\bmod p,\quad
 h_a=\ell(A/C)\bmod p,\quad l_a=-1/(AC)\bmod p.                    \tag{6}
$$
Indeed, inverting its fractional linear action gives
$t=(A-Ca)/(pC)-C^{-2}/(b+D/C)$. The first constant divided by $a$, minus $q_p(a)$, is $\ell(A/C)\bmod p$. All omitted $b_a$ are finite nonzero, so only the standard interpolation chart is needed.

The integral adjoint $\alpha_a^\dagger$ is primary by the same normalization, with matrix $\left(\begin{smallmatrix}D&-B\\-C&A\end{smallmatrix}\right)$. Its image modulo $p$ is the line $a^*=b_a=-D/C$. Thus $a\mapsto a^*$ permutes the nonaxis parents by an involution, and $\alpha_{a^*}=\alpha_a^\dagger$. The two away-from-$p$ compact transports are inverse modulo the rational center since $\alpha_a\alpha_{a^*}=p$. In particular $P_{c_a}(a^*)=V_d(1)=0$; the derivatives in (5) are always taken at actual zeros of those first-neighbor interpolation polynomials. For the angles in (6) one has
$$
 h_a-h_{a^*}=\ell(z_+/z_-),\qquad
 h_a+h_{a^*}=\ell(w_+/w_-)-N(w)^{-1}\pmod p.                       \tag{7}
$$
The first follows from $\ell(-1)=0$. For the second, divide $N(z)=p-N(w)$ by $-N(w)$ and use $\ell(1-p/N(w))\equiv-N(w)^{-1}\bmod p$. In particular the adjoint involution leaves a specified rational correction in the sum of these true principal $p^2$-digits.