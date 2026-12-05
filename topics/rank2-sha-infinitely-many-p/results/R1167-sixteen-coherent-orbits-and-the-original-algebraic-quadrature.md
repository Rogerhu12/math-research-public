# R1167 — Sixteen coherent evaluation kernels give a strict quadratic complex-place saving for the original theta Toda polynomial

Use the actual section $S$ of R297, $d=34$, the physical lattice $\Lambda$ of area $A$, $\gamma=\pi d/(2A)$ and $H=N(N-1)/2$. Let $A_N=7^N\sigma^{-34N}\det(S^{(i+j)})_{i,j<N}$ as in R1149 and R1153. Then
$$
 \log\|A_N\|_{\mathrm{coeff}}
 \le H\log(4\gamma)+\sum_{j<N}\log(j!)
       -H\left(\frac1{16}-\log\frac{17}{16}\right)+O(N^{3/2}).
 \tag{1}
$$
The positive saving comes from a signed identity for this very section. Its reproducing-kernel expansion uses exactly sixteen translates of one fixed planar Gaussian frequency lattice. The density of these frequencies is $16/17$ of the unconstrained Gaussian equilibrium density. No estimate about a different determinant or an unproved Selmer condition enters (1).

## 1. The Hermitian functional and a divisor of degree sixteen

Work first on $E_1:y^2=x^3+1$, using the homothety in R297 to return to $b=17$. Write $\mathcal L_k=H^0(E,\mathcal O(k[O]))$ in the usual sigma trivialization. Use the invariant Hermitian norm with density $e^{-2\gamma|z|^2}\,dA(z)$ on $\mathcal L_{34}$. The torus integral of $F\bar G$ defines the inner product, taken linear in $F$. The original projection in [R348, (11)](R348-complete-three-auxiliary-source-and-original-cm13-projection.md) gives
$$
 (17496)\,\frac{\langle F,S\rangle}{\langle S,S\rangle}
     =\sum_{j=0}^5 L_j f_j,\qquad
 (L_0,\ldots,L_5)=(-329,14,112,-616,7168,-15232),
 \tag{2}
$$
for $F=\sigma^{34}\sum f_j x^{2+3j}$. To verify the Hermitian interpretation, [R297, Sections 3–4](R297-jzero-actual-cm13-mass-kernel-cm7-product-and-angular-source.md) identifies its trace operator $M=[\Gamma]_*[\bar\Gamma]^*$ as a nonzero intertwiner of the full irreducible finite Heisenberg module. In the indicated metric the unitary lift of translation by $t\in E[34]$ is $F(z)\mapsto e^{-2\gamma\bar t z-\gamma|t|^2}F(z+t)$ up to a unit complex scalar. The covariance is unitary: pullback by an isogeny $\alpha$ sends the translated argument to the lift at $t/\alpha$ in degree $34\,\mathrm N\alpha$, with the displayed Gaussian exactly respected. The trace is the degree times the adjoint of this pullback, as follows by summing over the fibers in the torus integral. Use a common lift $u\in E[34]$ with $\bar\Gamma u=t$, since $13$ is prime to $34$; the changes between representatives have unit modulus. Thus $M^\dagger M$ commutes with all translations and is scalar by irreducibility. The nonzero $M$ is normal. Consequently its spectral projector onto the specified simple eigenline is the orthogonal projection on that eigenspace in the invariant six-dimensional subspace. The sixth-root action on the entire space is also unitary, so all nontrivial angular types are orthogonal to $S$. This proves (2) and its use outside that subspace by first taking the invariant part.

Put $X=x^3$ and take the section
$$
                   B=\sigma^{16} y(X^2+14X+4)\in\mathcal L_{16}.
 \tag{3}
$$
For every $V\in\mathcal L_{18}$, $\langle BV,S\rangle=0$. In the Weierstrass basis only $V=\sigma^{18}yx^j$ with $j=2,5$ can contribute, by parity and the sixth-order action. Multiplication by $y^2=X+1$ replaces the coefficient functional by $L_i+L_{i+1}$. In units of $63$ these five numbers are $(-5,2,-8,104,-128)$. The two required dot products with $(4,14,1)$ are zero. The zero divisor $D$ of $B$ consists of $O$, the three nonzero two-torsion points, and the twelve points with $x^3=-7\pm3\sqrt5$. All sixteen points are distinct and simple. Under homothety to $b=17$ the last two values of $x^3$ are multiplied by $17$. Thus $\mathcal L_{34}(-D)=B\mathcal L_{18}$ is orthogonal to $S$, and $S$ is a linear combination of the reproducing kernels for evaluations at those sixteen points.

The last twelve points are all nontorsion, also on the physical curve. Indeed, write $b=1$ or $17$ and take any one such point $P=(u,v)$. Its field contains $\sqrt5$ since $u^3/b=-7\pm3\sqrt5$, and has degree at most $2\cdot3\cdot2=12$ since $v^2=u^3+b$. It is ramified above $5$. Both curves have good supersingular reduction at $5$. All nonzero $5$-torsion points are formal and their parameters have valuation $1/(5^2-1)$: in the integral formal $[5]$-series the linear coefficient is $5$, every coefficient of degrees $2$ through $24$ is divisible by $5$, and the degree-$25$ coefficient is a unit. At a zero of positive valuation the two lowest possible valuations must coincide, giving the asserted value. Thus a local field containing such a point has ramification index at least $24$. The field of $P$ has smaller degree. If $P$ were torsion of order prime to $5$, its coordinates would instead be unramified at $5$ by good reduction and finite étaleness of the prime-to-$5$ torsion. If its order had a factor $5$, a multiple of $P$ in the same field would have exact order $5$. Both cases are impossible.

The exact arithmetic weights on the invariant part may also be recorded. Put $a=-7+3\sqrt5$, $a'=-7-3\sqrt5$, and $w=(126+441a')/(a-a')$. For every $P\in\mathbf Q[X]_{\le5}$,
$$
17496\,\ell(P)=81648[X^5]P+112P(-1)+wP(a)+w'P(a'),
$$
where $w'$ is the conjugate of $w$. Indeed $w+w'=-441$ and $aw+a'w'=126$. The sequence $a^jw+(a')^jw'$ obeys the recurrence with characteristic polynomial $X^2+14X+4$. After adding $112(-1)^j$ its first six values are $-329,14,112,-616,7168,-96880$, which proves the identity including its degree-five correction. On $E_{17}$ it applies unchanged to the coordinate polynomial $P$ when the section is written $17^4\sigma^{34}x^2P(x^3/17)$, by R348 (12). These are exact algebraic evaluation weights of the projector; the ordinary Mellin variable still uses the period in R295.

In fact fewer than sixteen coherent point evaluations cannot suffice. If $s\le15$ is a minimal support size, its support is unique: the union of two such sets has length at most $30$, and evaluation on distinct points of length less than $34$ is independent by genus-one Riemann–Roch. The sixth-order CM symmetry therefore preserves the minimal support. Its sum in the group law is fixed by a primitive sixth root $\xi$, and $1-\xi$ is a CM unit. Hence its divisor is linearly equivalent to $s[O]$. There would be some nonzero $B_{15}\in\mathcal L_{15}$ with $B_{15}\mathcal L_{19}$ annihilated by (2), multiplying the section cutting out the support by $\sigma^{15-s}$.

To exclude this, group the monomial bases $x^k y^e$ by the parity $e\in\{0,1\}$ and by $k\bmod3$, omitting the common sigma powers. In the domain $\mathcal L_{15}$ the allowed $k$ are $0,\ldots,7$ for $e=0$ and $0,\ldots,6$ for $e=1$. In the testing space $\mathcal L_{19}$ they are $0,\ldots,9$ and $0,\ldots,8$ respectively. Only equal parities pair, and their $x$ exponents sum to $2\bmod3$. Each paired block has at least as many test columns as domain rows. The relevant first two or three square Hankel minors in the even blocks have moment list $(L_j/7)_{j=0}^4=(-47,2,16,-88,1024)$; the leading determinants are $-756$ and $-419904$. The odd blocks use the preceding moment list $(L_j+L_{j+1})/63$, whose two leading determinants of sizes two and three are $36$ and $46656$. This gives full row rank and excludes $B_{15}$. In particular all sixteen coefficients of the original evaluation expansion are nonzero.

## 2. The exact frequency support and discreteness estimate

For $p$ a representative of a point in $D$, the Riesz representative of evaluation at $p$ is an entire sum of exponentials with frequencies
$$
                y_\lambda=2\gamma\,\overline{p-\lambda},
                         \qquad \lambda\in\Lambda ,
$$
and coefficient magnitudes $(2\gamma/\pi)e^{\gamma|p|^2-|y_\lambda|^2/(4\gamma)}$ when the torus norm uses unnormalized area. Indeed every theta section $F$ is bounded by $C e^{\gamma|z|^2}$. Reproduction on the plane gives
$$
 F(p)=\frac{2\gamma}{\pi}\int_{\mathbf C}
   F(z)e^{2\gamma p\bar z-2\gamma|z|^2}\,dA(z).
$$
One may prove this by translating to $p$ and integrating on circles as in R1153. Split this integral into lattice translates of a fundamental parallelogram and use $F(z+\lambda)=\varepsilon_\lambda e^{2\gamma\bar\lambda z+\gamma|\lambda|^2}F(z)$, $|\varepsilon_\lambda|=1$. After complex conjugation in the second argument the resulting frequency weight is
$(2\gamma/\pi)\bar\varepsilon_\lambda e^{2\gamma\bar p\lambda-\gamma|\lambda|^2}$. Reindexing verifies the same theta automorphy for this kernel, so it is the Riesz representative in $\mathcal L_{34}$ itself. All sums converge normally on compact sets.

Fix a physical point $z$. To form its derivative determinant replace $S(z+w)$ by $e^{-2\gamma\bar z w}S(z+w)$, a binomial unit triangular change on both sides. The preceding decomposition gives frequencies in the union $\Gamma_z$ of sixteen distinct translates of $2\gamma\bar\Lambda$, shifted together by $-2\gamma\bar z$. Their coefficients have magnitudes at most
$$
                   C_1 e^{\gamma|z|^2}e^{-|y|^2/v},\qquad v=4\gamma .
$$
This follows by completing the square. There are no collisions between cosets. The set is uniformly separated and its planar density is $d_\Gamma=16/(4\gamma^2 A)$. Put $\beta=\pi v d_\Gamma=16/17$ by $\gamma A=34\pi/2$.

For every radius $R\ge0$, counting translates of a fixed fundamental parallelogram gives $\#(\Gamma_z\cap\{|y|\le R\})\le\pi d_\Gamma R^2+O(R+1)$ uniformly in $z$. In particular the $j$th smallest squared radius is at least $j/(\pi d_\Gamma)-O(\sqrt j+1)$. For any distinct $y_1,\ldots,y_N\in\Gamma_z$ we obtain
$$
          \sum |y_i|^2\ge \frac{v}{2\beta}N^2-O(N^{3/2}).       \tag{4}
$$

## 3. The Gaussian sum for the actual determinant

Apply Cauchy–Binet to the frequency moments and take the absolutely convergent limit. The exact expansion of $W_N(z)=\det(S^{(i+j)}(z))$ has the holomorphic Vandermonde **square** times the product of the frequency weights, over all distinct unordered $N$-tuples. After using the support identity of Section 1, bound its absolute value by the corresponding sum of $|\Delta|^2$. For fixed $0<t<1$ use (4) on the part $e^{-(1-t)\sum|y_i|^2/v}$.

For the rest, uniform separation gives the sampling inequality
$$
 \sum_{y\in\Gamma_z}|P(y)|^2 e^{-t|y|^2/v}
 \le C_t \int_{\mathbf C}|P(w)|^2e^{-t|w|^2/v}\,dA(w)
$$
for each polynomial $P$, uniformly in the polynomial and $z$. Indeed choose disjoint disks of a fixed positive radius around these points. On each disk apply the holomorphic submean inequality to $P(w)e^{-(t/v)\bar y(w-y)}$ and complete the square; the comparison factor is bounded solely in terms of the disk radius and $t/v$. Iterate this inequality in the $N$ variables of the holomorphic Vandermonde. The integral of $|\Delta|^2$ against the product Gaussians, divided by $N!$, equals $(\pi v/t)^N (v/t)^H\prod_{j<N}j!$, by monomial orthogonality. Thus
$$
 \log|W_N(z)|\le N\gamma|z|^2+ H\log v+\sum_{j<N}\log(j!)
     -H\{(1-t)/\beta+\log t\}+O_t(N^{3/2}).
$$
The best $t$ in this estimate is $t=\beta$. Dividing by $\sigma^{34N}$ on $|x(z)|=1$ and multiplying by $7^N$ costs the same $O(N)$ as in R1153. Cauchy's coefficient inequality on the $x$-circle proves (1). The saving is positive by $\log(1+a)<a$ for $a>0$. The proven primitive-height bound still has a positive residual quadratic coefficient even after this saving; (1) does not prove vanishing of any original central integer.
