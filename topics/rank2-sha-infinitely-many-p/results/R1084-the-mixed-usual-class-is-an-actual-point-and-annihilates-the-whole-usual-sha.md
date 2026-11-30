# The actual mixed point at the original coefficient precision and the single digit for its two exact norms

**已证明（原 bad-prime 假设下）。** 在原平面 $U$ 上，若一类的两轴差分满足 usual 条件，则该差分在所给的原系数精度已是实际点的 Kummer 类。若还要把点取在两个整范数的共同核，只需再降一位。预先留出基域有限商的指数后，原完整 usual Tate–Shafarevich 群在 $U$ 被同一两轴差分消掉。

Let $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, $G=\operatorname{Gal}(U/K)=\langle s,t\rangle=C_p^2$, $x=s-1$, $y=t-1$, and $N_s,N_t$ the two order-$p$ norm sums. Let $M=M_U=E(U)\otimes\mathbf Z_p$, $Q=\mathbf Z_p[G]v\simeq\mathbf Z_p[G]/\mathbf Z_pN_G$, so $M=M_K\oplus Q$. We use [the actual integral point lattice](R1084-the-whole-original-integrated-point-and-exact-mordell-weil-lattice.md) and [the strict integral group](R1084-strict-selmer-through-each-prescribed-integral-depth-on-the-original-plane.md). Fix a target $B$ and choose the old conductor at all the preliminary depths of the latter theorem. Write $k_b=\mathbf Z/p^b$, $1\le b\le B$. Abbreviate finite Kummer classes of actual points and reductions of actual compact classes by their original letters. The residual cohomological classes $\operatorname{res}X_{1,p}$ and $\operatorname{res}X_{2,p}$ are, up to true units, $x^{p-2}y^{p-1}v$ and $x^{p-1}y^{p-2}v$ in $Q/p$. Their independence is in finite cohomology.

Take any global $\alpha\in H^1(U,E[p^b])$ such that $z=xy\alpha$ satisfies all usual local conditions. At a place above $R_0$ the full inertia generator $s$ acts trivially on $H^1(U_w,E[p^b])$, hence $x$ kills the local row of $y\alpha$; $y$ may permute the places. Above $R_1$ commute the two differences and use $t$ in the same way. Therefore $z$ is strictly zero at every old mark, and the integral strict theorem gives unique coefficients
$$
 z=q+c_0 v_0+c_1 v_1+c_ZZ,\qquad q\in Q/p^b,\quad c_i,c_Z\in k_b .
$$
Here $v_0$ is fixed by $t$ with $N_s v_0=\operatorname{res}X_1$, and $v_1$ is fixed by $s$ with $N_t v_1=\operatorname{res}X_2$. The exact identities $N_s z=N_t z=0$ are in the original global cohomology. In particular
$$
 0=N_tq+p c_0v_0+c_1\operatorname{res}X_{2,p^b}+p c_Z Z .
$$
The integral image $N_tQ$ has a basis given by $s^iN_t v$ for $0\le i<p-1$. Its reduction in $Q/p$ has dimension $p-1$, with basis equivalently $x^iy^{p-1}v$ for $0\le i\le p-2$. Consequently it has a unit minor. Append $v_0,Z,\operatorname{res}X_2$ in compact cohomology. Modulo $p$ these additional vectors are independent of that basis and of one another. Indeed $v_0,Z$ are independent modulo $Q/p$ by the strict theorem, and $\operatorname{res}X_{2,p}$ is the nonzero second socle $x^{p-1}y^{p-2}v$, outside $N_t(Q/p)$. The coefficient map from residual global cohomology into $H^1(U,E[p^b])$ is injective since $E(U)[p^\infty]=0$. Hence the extended column list is linearly independent over $k_b$, by multiplying any proposed relation into the residual socle. Since $N_t q$ is a combination of its first columns, the norm identity proves $c_1=0$ in $k_b$, with no division by $p$. The other norm uses $N_s(Q/p)$, spanned by $x^{p-1}y^jv$ for $0\le j\le p-2$, and the first socle $\operatorname{res}X_{1,p}$. Its extended column list similarly gives $c_0=0$ at the original depth. This proves
$$
              xy\alpha\ \in\ M/p^b\quad\hbox{in }H^1(U,E[p^b]).
$$
The base component $c_ZZ$ is retained here. One may use an actual point of $E(U)$ as a lift because its image onto $M/p^b$ is surjective.

For exact integral norms choose a point lift $P\in M$. Its norms belong to $p^b M$ since the Kummer map for points is injective at this depth. Write $\Phi=(N_s,N_t):M\to M\oplus M$. Its image has saturation quotient of exponent $p$. On the trivial $M_K$ summand the map is $A\mapsto(pA,pA)$, so the assertion there is literal. On $Q$ represent a point by a $p\times p$ matrix over $\mathbf Z_p$ modulo a common scalar on every entry. The two norms give its column and row sums, respectively repeated along the complementary coordinate. Each repeated-coordinate sublattice of $Q$ is saturated: equality between entries in its defining direction is cut out by integral difference equations, and a repeated array modulo constants is a vector of sums modulo the constant vector. In the product of the two such targets the image consists exactly of pairs of sum vectors, each modulo constants, whose total sums agree modulo $p$. Necessity follows from summing the matrix twice. For sufficiency adjust one representative by a constant to obtain equality of the two totals in $\mathbf Z_p$, since adding a constant changes the total by $p$ times that constant. Integral row and column vectors with equal total are the margins of an integral matrix, by assigning the last row and column after the other entries. The congruence is onto $\mathbf F_p$, so on $Q$ the saturation quotient is exactly cyclic of order $p$.

We have $\Phi(P)=p^b u$ with $u$ in the saturation. Thus $p u=\Phi(V)$ for some $V\in M$ and
$$
       P_0=P-p^{b-1}V\in\ker N_s\cap\ker N_t.
$$
It agrees with $xy\alpha$ after coefficient reduction to $p^{b-1}$ for $b\ge2$. This is the exact Smith cost for the integral map on its full point lattice. We do not assert that every mixed-class input realizes its largest elementary divisor. The full $p^b$-point assertion preceding it does not incur this loss.

Finally write $D_H$ for the maximal divisible subgroup of the actual $p$-primary usual $\Sha(E/H)$ and $S_H$ for its finite quotient. Let $p^e$ be the exponent of $S_K$, taking $e=0$ when $S_K=0$. This number is fixed before selecting $U$. In the original plane $p^2S_U=\operatorname{res} S_K$ by [the common ramified pairing and both Smith layers](R1084-the-common-ramified-base-pairing-and-both-smith-layers.md). Also $D_U$ is the image of $D_K$ and is therefore fixed pointwise by $G$, by the faithful-factor control on this actual plane. Choose $B\ge e+2$ in advance. Every element of the complete usual $p$-primary group over $U$ is the sum of a divisible class and an actual class killed by $p^B$: multiply it by $p^B$, then divide that image inside $D_U$ and subtract. The latter class has a genuine usual lift in $H^1(U,E[p^B])$ by Kummer exactness. Its mixed difference is usual, hence was just proved a point Kummer at this same level. Its image in Weil–Châtelet cohomology is zero. Thus on the entire original usual group, including all finite and divisible parts,
$$
           (s-1)(t-1)\Sha(E/U)[p^\infty]=0 .
$$
The construction uses the same two original inertia lines and the one field chosen for $B$. It does not permit replacing these two lines by arbitrary generators of $G$. It gives no base-prime finiteness by itself.
