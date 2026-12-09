# Integral exactness on a fixed two-punctured line for the two ordinary angular coefficients

Let $E_0:Y^2=X^3+1/4$, $M=90$, and let $G^\circ$ be the pullback of the complete original conductor-$90$ function for $E:y^2=x^3+225$, with its differential transferred as in [the two fixed diagonal formulas](2026-12-09-two-fixed-multivariate-diagonals-in-residue-characteristic-for-the-original-ordinary-angular-test.md). We work over a fixed number field containing the transferred markings. The residue field at a sufficiently large good split rational prime $p$ is written $k$, and $R$ denotes the integer ring at the chosen place. We can pass to a finite unramified extension to take all the indicated fixed torsion points. The uniformizer remains $p$.

Put $D=d/dz$ for the transferred Néron coordinate on $E_0$, take $a=\pi_0+\bar\pi_0$ as in the diagonal formulas, and set
$$
 {\cal B}=(D^p-aD)/p,\qquad
 h_j=D^{p-1-j}{\cal B}^jG^\circ,\qquad 0\le j\le3.                 \tag{1}
$$
These are integral rational functions on the complement of the fixed set of old poles. In fact the restricted derivation identity $D^p=aD$ on the special fiber holds on its rational function field, since the $p$th iterate is an invariant derivation and its scalar is the Hasse invariant. Differentiation increases the order of a pole by at most one. On the smooth integral model the numerator in $\mathcal B$ therefore vanishes on the special fiber and can be divided by $p$ in the corresponding sheaf with the indicated allowed pole orders. Iteration gives poles only at the original primitive $M$-division points, of orders at most
$$
                        m_j=1+(j+1)(p-1).                           \tag{2}
$$
Every $h_j$ is invariant under $\mu_6$. Indeed $G^\circ(vP)=G^\circ(P)$ for $v\in\mu_6$ by its weights, and $\mathcal B$ transforms as $D$ under these units since $v^p=v$.

The preceding diagonal formulas imply that $h_0(O)=h_1(O)=0$ in $k$ and that the original condition $C_p\in(p,X^4)$ is equivalent to
$$
                            h_2(O)=h_3(O)=0\quad\text{in }k .       \tag{3}
$$
To check the change from their germ $f$ to $G^\circ$ in (1), use $G^\circ(P)=f([M]P)$. If $\alpha\in\mathcal O_K$ is a unit at the study prime, then
$$
 {\cal B}[\alpha]^*=
 [\alpha]^*\bigl(\alpha^p{\cal B}+t_\alpha D\bigr),\qquad
 t_\alpha=a(\alpha^p-\alpha)/p\in R.                                \tag{4}
$$
Here and throughout $K=\mathbf Q(\sqrt{-3})$. Its residue at a split place is $\mathbf F_p$. With $\alpha=M$, (4) gives an invertible triangular change on the four evaluations. The change from the operator $\mathcal L_p$ of the diagonal formulas to $\mathcal B$ is another triangular change with unit diagonal, including its linear correction before the lower entries vanish.

## A fixed prime of norm seven

Fix a generator $\lambda$ of one of the prime ideals of norm seven in $\mathcal O_K$ and let $B$ be any nonzero point of $E_0[\lambda]$. The six choices of $B$ are its $\mu_6$-orbit. Write $\eta$ for the fixed primitive finite character in the convention $w_{\alpha A}=\eta(\alpha)^{-1}w_A$ when $\alpha$ is prime to $M$. The exact old distribution, up to an additive constant, is
$$
 \sum_{T\in E_0[\lambda]}G^\circ(P+T)
                   =c_\lambda\, G^\circ([\lambda]P)+\mathrm{constant},
 \qquad c_\lambda=\lambda\eta(\lambda).                              \tag{5}
$$
In the original reduced-zeta sum each simple pole of $\sum_T Z(z+T)$ has residue one, as does $\lambda Z(\lambda z)$ there. Their antiholomorphic linear terms also agree since $|\lambda|^2=7$. Their difference is an everywhere regular elliptic function. Translating by all the actual old marks and reindexing the weights gives (5), and transferring by the fixed sextic isomorphism preserves it. In particular $c_\lambda-1$ is a fixed nonzero algebraic number.

The uniform distribution operators in (1) commute with translations. Consequently (4) and (5) give the exact triangular relation
$$
 h_j(O)+6h_j(B)=c_\lambda\lambda^{p-1-j}
 \sum_{i=0}^j\binom ji\,\lambda^{pi} t_\lambda^{\,j-i}h_i(O).
                                                                         \tag{6}
$$
No unknown constant survives since $p-1-j>0$. The coefficient of $h_j(O)$ on the right reduces to $c_\lambda$ after reduction. Excluding the fixed divisors of $6(c_\lambda-1)$, the two conditions (3) are therefore equivalent to simultaneous vanishing of $h_2(B)$ and $h_3(B)$ in $k$. In the cubic row the quadratic coordinate is retained until its vanishing is established.

## A global differential with an integral polynomial primitive

Let $s=X^3:E_0\longrightarrow\mathbf P^1$, let $\varphi=s\circ[M]$, and put $\xi=s(B)$. These objects are fixed. The point $\xi$ belongs to $K$ since the kernel of $[\lambda]$ is defined over $K$ and its six nonzero points form a single orbit under the rational CM units over $K$. Since $90=-1\bmod7$, $s([M]B)=\xi$. Define the trace of a genuine meromorphic differential on the curve by
$$
                  \Theta_j=\varphi_*
                 \bigl(h_j\,d\log(s-\xi)\bigr).                       \tag{7}
$$
The coordinate on the target is denoted by $S$. For $0\le j\le3$ there is an identity over the local integer ring
$$
 \Theta_j=6h_j(B)\,d\log(S-\xi)+dP_{p,j}(S),\qquad
 P_{p,j}\in R[S],\quad P_{p,j}(0)=0,\quad
 \deg P_{p,j}\le\left\lfloor\frac{(j+1)(p-1)}6\right\rfloor.        \tag{8}
$$

Indeed the six nonzero points of $E_0[\lambda]$ are simple zeros of $s-\xi$, and all their images under $\varphi$ equal $\xi$. The trace of the differential has residue $6h_j(B)$ there, by the residue trace formula. Every old pole of $h_j$ maps to infinity. The pole of $d\log(s-\xi)$ at the origin is disjoint from the old poles, so the bound (2) suffices on the whole original fiber above infinity. There are no other poles: the trace of a regular differential through a separable map of smooth curves remains regular. At these primes $[M]$ is étale and $s$ has tame index six at the origin. In local parameters the trace of a differential of pole order at most $m$ at a point of index six has pole order at most $1+\lfloor(m-1)/6\rfloor$ downstairs. This follows by writing the downstairs parameter as the sixth power of an upstairs parameter after a unit change and summing over the sixth roots. These coordinate changes and the trace are integral at the good primes. Equivalently one can apply the trace map on relative dualizing sheaves away from the two marked fibers and this local calculation at the two fibers.

Subtract the logarithmic term in (8). The remaining differential has the form $Q_{p,j}(S)dS$, with integral polynomial coefficients and $\deg Q_{p,j}+1\le\lfloor(j+1)(p-1)/6\rfloor$. The bound is strictly below $p$, including when $j=3$. Integrating its coefficients thus gives the specified integral primitive. In the special fiber the Cartier operator gives the entire identity
$$
 \operatorname{Car}(\overline{\Theta}_j)
          =(6h_j(B)\bmod p)^{1/p}d\log(S-\bar\xi).                   \tag{9}
$$
Here one may take $k$ perfect, and Cartier fixes logarithmic derivatives. In particular (3) is equivalent to exactness of both reduced global differentials in (7), with ordinary polynomial primitives of the degrees in (8). It is also equivalent to the vanishing of both entire forms in (9). A nonzero form in (9) implies finiteness of the usual primary group at the study prime. Formula (1) still depends on $p$. The passage to a fixed punctured projective line does not identify (7) as the ordinary reduction of a fixed connection.

## Other fixed translates forced by the two native zeros

When (3) holds, each $\bar h_j$, $0\le j\le3$, vanishes on the fixed thirty-point set
$$
 E_0[2\delta]\ \cup\ E_0[\delta^2]\ \cup\
 E_0[\lambda]\ \cup\ E_0[\bar\lambda],\qquad \delta^2=-3.          \tag{10}
$$
For the old prime $2$, the primitive finite character on $(\mathcal O_K/2)^\times$ is a nontrivial cubic. The sum of the extended-by-zero coefficients in any coset of $E_0[2]$ in the marking group vanishes: the other old coordinates are fixed and at $2$ it is the sum of that character on $\mathbf F_4^\times$. At $\delta$, its conductor exponent is four. Summing the coefficients over $E_0[\delta]$ adds the last additive digit modulo $\delta^4$. For a unit this is a sum over the nontrivial character of $1+\delta^3\mathcal O_K$ modulo $\delta^4$; at a nonunit all terms vanish. These are the actual local characters from [the primitive conductor calculation](2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md). Thus each of the two translation sums of $G^\circ$ over these old kernels is constant by its residues. Its translation sums for $h_j$ are identically zero.

The units act transitively on the nonzero points of $E_0[2]$ and $E_0[\delta]$, the points of exact annihilator $(\delta^2)$, and the points of exact annihilator $(2\delta)$. Indeed the respective residue-unit groups have orders $3,2,6,6$, and the reductions of $\mu_6$ give all of each. The sums of $h_j$ over all of $E_0[\delta^2]$ and $E_0[2\delta]$ vanish by summing the previous zero traces over their cosets. Successive removal of the smaller exact-annihilator sets proves the asserted vanishing there. The two norm-seven kernels follow from (6) and its conjugate. The first two sets in (10) have sizes twelve and nine with intersection of size three; each norm-seven kernel adds six new points. All these points are distinct in the indicated good reductions. This propagation maintains the original finite character and imposes no assertion about the nonvanishing of the required two residues at infinitely many primes.
