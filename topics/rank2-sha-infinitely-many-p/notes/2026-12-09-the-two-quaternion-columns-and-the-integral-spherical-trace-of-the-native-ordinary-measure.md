# The two quaternion columns give an exact integral trace and an ordinary projection at every wild conductor

Let $g=\sum a_N Q^N$ be the normalized weight-two newform of $E:y^2=x^3+225$, and $f$ its original marked definite quaternionic vector. Use $K=\mathbf Q(\sqrt{-3})$, the split study place of a sufficiently large ordinary $p=\pi\bar\pi$, and the full old normal ray of [the three norm-one shells](2026-12-09-recovering-the-complete-native-ordinary-measure-from-three-norm-one-shells.md). The primitive table $W(x,y)$ is extended by zero at norms divisible by $2,3,5$. It includes all twelve generators per right ideal. Simultaneous conjugation and interchange preserve it. Multiplication on the right by either $\pi$ or $\bar\pi$ and their inverses preserves every old evaluation on this ray. We use rational $p$ trivial on the fixed old diamonds. Put $\alpha+\beta=a_p$, $\alpha\beta=p$, with $\alpha$ the ordinary unit. Fix an integral scale of $W$ away from finitely many primes.

Write $\Gamma=1+p\mathbf Z_p$, $\langle t\rangle$ for the principal part of a $p$-adic unit, and $\Lambda=\mathbf Z_p[[\Gamma]]$. The following series uses the two entries of just the first quaternion column:
$$
 \mathcal F(Q)=\sum_{\substack{x,y\in\mathcal O_K\\
                       x,y\in\mathbf Z_p^\times\ {\rm at}\ \pi}}
       W(x,y)[\langle x/y\rangle]Q^{Nx+Ny}.
$$
The conjugate coordinates at $\pi$ range over the full integer ring. In particular they may be nonunits. Write $U(\sum d_nQ^n)=\sum d_{pn}Q^n$, $Vg=g(Q^p)$, $g_\alpha=g-\beta Vg$. Write $\Theta_f$ for the original bounded ordinary measure with its terminal and parent and its trivial tame character. In the topology of coefficientwise weak convergence of bounded measures one has
$$
 \lim_{k\to\infty}(1+U)U^{k!}\mathcal F
       = \frac{12\alpha^2}{\alpha-\beta}\,\Theta_f\,g_\alpha.        \tag{1}
$$
The scalar is independent of the wild conductor and is a $p$-unit. There is also an exact finite-level integral modular trace. Let $\chi$ have exact conductor $p^a$, $a\ge2$, and be purely wild. Set $F_\chi=\chi(\mathcal F)$ and
$$
 P_a(\chi)=\sum_{t\in(\mathbf Z/p^a)^\times}\chi(t)f(v_{a,t})
           =\alpha^a\Theta_f(\chi).
$$
With the original tame section on both sides, the unnormalized sum over the compact cosets of level $K_0(p^a)$ satisfies
$$
 \operatorname{Tr}_{K_0(p^a)}^{\mathrm{GL}_2(\mathbf Z_p)}
                   F_\chi=12P_a(\chi)\,g.                            \tag{2}
$$
In particular the probability-projected coefficient of $g$ is
$12P_a(\chi)/((p+1)p^{a-1})$. If this coefficient is nonzero the probability normalization loses exactly $a-1$ digits relative to $P_a$. Both the level and the trace differ from those of [the four-unit norm-one theta product](2026-12-09-the-spherical-trace-of-the-weight-two-norm-one-theta-product-and-its-conductor-dependent-denominator.md).

## The exact identity of finitely supported measures

For $p\nmid M$ and $n\ge0$ let $C_{M,n}=[Q^{Mp^n}]\mathcal F$. For $n\ge1$ define $D_{M,n}$ using all the primitive $p$-image lattices of norm $Mp^n$ on a unit slope. At primes dividing $M$ allow every index lattice, including central multiples. At each of the twelve generators of such a lattice choose the algebraic lift $x/y$ of the slope when $x,y$ are units, and otherwise use $-\bar y/\bar x$. Keep the full old weight $W$ in the sum of the resulting atoms. Then in $\Lambda$, before reducing either atom to a finite character, one has
$$
                       D_{M,n}=C_{M,n}+C_{M,n-1}.                    \tag{3}
$$
Indeed the determinant is $Nx+Ny$ and the two columns are $(x,y)$ and $(-\bar y,\bar x)$. A matrix of positive $p$-depth giving a cyclic image on a unit slope has a primitive column with both entries units. Both entries of its other column are units or both vanish modulo $p$. Conversely the first-column unit condition at this positive depth already guarantees the required primitive image. This accounts exactly for $C_{M,n}$ with the choice of first lift. In the remaining generators, both first entries are divisible by the global $\pi$ and both second entries are units. Divide on the right by $\pi$ **once**. The quaternion obtained has norm $Mp^{n-1}$ and second entries units, with arbitrary first entries. This is a bijection including when $n=1$ and the reduced norm is $M$. The quotient preserves the second slope and its old weight. Interchanging and conjugating the two coordinates turns that second slope into the first, up to a sign killed by the true principal-part map. Its whole sum is therefore $C_{M,n-1}$. No choice of representative of a cyclic line changes (3), as all generators are included with their specified lifts.

At a finite character of conductor $p^a$ and $n\ge a$, each selected lift is read modulo $p^n$ and hence only the unit image line enters. The independent spherical operators away from $p$ act by $a_M$. Each image lattice contributes its twelve generators. Consequently
$$
 D_{M,n}(\chi)=12a_M P_a(\chi)\,
           \frac{\alpha^{n+1-a}-\beta^{n+1-a}}{\alpha-\beta}
                                     \qquad (n\ge a).                \tag{4}
$$
For the first step from $a$ to $a+1$, the excluded return edge has zero character sum on each parent by primitivity. At subsequent depths the excluded return, summed with multiplicity, gives $p$ times the previous depth. Starting with $P_a$ this is precisely the recurrence for $a_{p^j}$. The same primitive cancellation gives the displayed equality between $P_a$ and the stabilized measure. At indices divisible by a tame bad prime all coefficients here are zero; $g$ has additive reduction at $2,3,5$.

By (3), $D_{M,n+1}(\chi)$ is the coefficient of $Q^{Mp^n}$ in $(U+1)F_\chi$. For every fixed $M$ and extra $p$-power $p^i$, apply (4) at $n+1=k!+i+1$. The $\beta$-power tends to zero and $\alpha^{k!}\to1$. The limit is $12a_M\alpha^i\alpha^2\Theta_f(\chi)/(\alpha-\beta)$, as required in (1) since $[Q^{Mp^i}]g_\alpha=a_M\alpha^i$. This holds at every nontrivial finite wild character. All original coefficients are bounded integral measures with one common denominator, preserved by $U+1$ and every power of $U$. Their sequences at a fixed $Q$-index have cluster points in the compact inverse limit of finite integral group rings. If a bounded integral measure vanishes at all nontrivial finite characters, each of its finite projections is constant on the entire finite group, by Fourier inversion. The constant at a coarser level is the number of descendants times the constant at a finer level, so boundedness forces it to be zero. Thus every cluster point equals the coefficient in (1). Compactness and metrizability of the bounded lattice give convergence and the identity including mass. This does not require an operator on a varying-level space obtained by interchanging two analytic limits.

## Fricke on precisely one primitive column

For nontrivial $\chi$, the coefficients define a cuspidal weight-two theta product. Separating the fixed old table into congruence pairs gives products of binary theta series with characters $\chi$ and $\chi^{-1}$ on the chosen split prime, both unramified on the other split prime. As in the four-unit calculation, one may divide off the fixed ideal content of each residue class and decompose its primitive residue into finite ray characters, summing over associates. No local character at the conjugate split prime is imposed. Each resulting inducing character is distinguished from its conjugate by the ramification at the two split primes, so its binary weight-one form is cuspidal. The tame levels of the products are fixed. Let $F^\leftarrow_\chi$ be the series obtained from the second column alone. Interchange and simultaneous conjugation of the actual old table give $F^\leftarrow_\chi=F_\chi$.

Here is the local verification of level and Fricke, also covering odd $a$. In the split quadratic space of $Nx+Ny$ with self-dual Haar measure the Fourier pairing exchanges $x,\bar x$ and $y,\bar y$. The transforms of the unit characters $\chi,\chi^{-1}$ are supported at units times $p^{-a}$ and have factors $p^{-a}\tau(\chi),p^{-a}\tau(\chi^{-1})$. Their product is $p^{-a}$ since the inverse Gauss sums multiply to $p^a$ and $\chi(-1)=1$. The transforms of the two full integer lattices are their own indicators. Thus the transformed factor has $x,y\in\mathbf Z_p$, $v_p(\bar x)=v_p(\bar y)=-a$ and character $\chi(\bar y/\bar x)$, with net factor $p^{-a}$. The split Weil index is one. This support has norm in $p^{-a}\mathbf Z_p$. The lower unipotents with entry divisible by $p^a$ act trivially, and the original support gives invariance under integral upper unipotents. Integral diagonal units act trivially on the ratio, including the unit-determinant similitude extension: on the quadratic space use right multiplication by the split torus element with two coordinates $(u,1)$ for determinant $u\in\mathbf Z_p^\times$. This rescales both entries of a column together and preserves both support and character. The vector has $K_0(p^a)$ level and trivial local central character.

Choose $L=2b$ the smallest even integer $\ge a$, so $e=L-a$ is zero or one. Apply the local Fricke $W_{p^L}$ by the determinant-one Weyl matrix and dilation $\operatorname{diag}(p^{-b},p^b)$, modulo the trivial central scalar. In dimension four the dilation contributes $p^{2b}$. The two first coordinates now belong to $p^b\mathbf Z_p$ and the conjugate coordinates have valuation $b-a$. The net factor is $p^e$. Remove the common right scalar $(\pi/\bar\pi)^{a-b}$ from the two global coordinates. It has norm one, preserves the archimedean Gaussian and all remaining finite factors, and leaves the ratio invariant. This gives first entries in $p^e\mathbf Z_p$, second entries units. If $e=1$ remove $\pi$ from both global coordinates. This preserves the second slope and the old marks and divides the norm by $p$. Therefore in the full fixed tame frame
$$
               F_\chi|W_{p^L}=p^e V^e F^\leftarrow_\chi
                              =p^e V^e F_\chi.                      \tag{5}
$$
The power of the norm-one scalar works for both parities: $b-(a-b)=e$ and $(b-a)+(a-b)=0$. This derivation only uses an even determinant exponent for the normalized local special-linear Weil operator.

Let $P_K$ denote the probability projection onto the full maximal compact at $p$. The weight-two normalized slash operation applies Fricke first and then $U^L$. The $p^L$ terms have products
$$
 \begin{pmatrix}0&-1\\p^L&0\end{pmatrix}
 \begin{pmatrix}1&u\\0&p^L\end{pmatrix}
    =p^L\begin{pmatrix}0&-1\\1&u\end{pmatrix},
       \qquad u\bmod p^L .
$$
Every right matrix is compact. Combining (5) with $UV=1$ gives
$$
                 p^a P_KF_\chi=P_K U^a F_\chi.                      \tag{6}
$$

## Computing the whole finite trace

Set $g_\beta=g-\alpha Vg$. For $n\ge a$, (3) and (4), applied at $n+1$, give
$$
 [Q^{Mp^n}]F_\chi
  =a_M(A\alpha^n+B\beta^n)+C_M(-1)^n,\quad
 A=\frac{12P_a(\chi)\alpha^{2-a}}{(\alpha+1)(\alpha-\beta)},\quad
 B=\frac{12P_a(\chi)\beta^{2-a}}{(\beta+1)(\beta-\alpha)} .
$$
Indeed addition of consecutive coefficients gives (4) and leaves only the indicated alternating homogeneous solution. Thus $U^aF_\chi=A\alpha^a g_\alpha+B\beta^a g_\beta+G$ where $UG=-G$. Any cuspidal spherical constituent at weight two has $U$ eigenvalues equal to its two good Frobenius roots of complex absolute value $\sqrt p$, or zero on further old shifts. Hence $P_KG=0$. Meanwhile $P_K(pVg)=s g$, $s=(\alpha+\beta)/(p+1)$, by the spherical adjacency relation. The right side of (6) is thus
$$
 \left(A\alpha^a(1-s/\alpha)+B\beta^a(1-s/\beta)\right)g
        =\frac{12pP_a(\chi)}{p+1}\,g.
$$
For the last equality use $1-s/\alpha=\beta(\alpha-1)(\alpha+1)/((p+1)\alpha)$ and its conjugate. Multiplication of $P_KF_\chi$ by the true compact index $(p+1)p^{a-1}$ proves (2).

For example at norm thirteen the vector before projection is the true first-column series and its exact squared logarithmic moment is $54W(1,2\delta)\log_p(3)\log_p(16/3)$, nonzero by [the original sphere certificate](2026-12-09-the-unmarked-norm-thirteen-shell-of-the-original-definite-row-and-its-quadratic-toric-component.md). This example uses $p$ outside the finitely many primes of the fixed coordinates. Formula (1) gives a bounded projection and (2) fixes the entire conductor dependence. The second moment of the original measure also requires the projected component of this nonzero coefficient. The two identities do not show its nonvanishing for infinitely many study primes.
