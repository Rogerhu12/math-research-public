# The two Hilbert CM embeddings, their ramified edge and the complete auxiliary transfer

**Status: proved intermediate result; both topic goals remain open.**

Keep the original ray of R57.163–164. Thus $d=219$, $q=a^2+b^2\equiv13\bmod24$, $(73/q)=-1$, $m=p^e\mid q-1$ with $p>3$ sufficiently large, and the chosen Gaussian root $\lambda=\pi$ or $\bar\pi$ is distinct from $\pm1\bmod p$. Exclude the fixed primes dividing the constants below. Use the original tame quotient $g^{J(x)}$ of $\mathbf F_q^\times$ of order $m$, $T=g-1$, and choose one of its characters $\xi$, of any exact order dividing $m$. Let $\Pi$ be the central-character-one representation of R57.164 on this branch. Its two auxiliary unit characters after determinant balancing are inverse. Name the character acting on the first axis $\xi$; switching branches inverts all the angular characters in the following formulas.

Put $F_0=\mathbf Q(t)$, $t^2=73$, $L=F_0(\sqrt{-3})$, $k=\mathbf Q(\sqrt{-219})$. In the Hamilton algebra set
$$
s=-5i+5j-13k_{\rm H},\qquad r=i-j-k_{\rm H},\qquad u=i+j,\qquad h=1+t-6u .
$$
Write $k_{\rm H}=ij$ to distinguish this Hamilton unit from the field. The embeddings with generators $s,r$ induce two copies of the same torus $L^\times$ over $F_0$. Take the definite tensor of R57.164 at the $r$-embedding, with spherical vertices at the odd places away from $q$, and denote its automorphic function by $f_r$. At $2$ take the primitive $r$-invariant vector of value $3$ at the identity, at each of the two places. At $q$ center the Eichler order of exponent two on the standard vertex as specified below. Denote by $f_s(g)=f_r(gh^{-1})$ its actual translate. Rational left invariance gives $f_s(g)=f_r(hgh^{-1})$.

The periods $P_\chi[s\mid r]$ and $P_\chi[s\mid s]$ both integrate on the *same* embedded $s$-torus, with functions $f_r,f_s$, respectively. Give local compact unit quotients probability mass and the two ideal classes mass one each. For $\chi=1,\epsilon$, where $\epsilon$ is the nontrivial class character of $L$, put $e_\chi=1,-1$, respectively. If the two marks of R57.164 in the $r$-embedding are $A,B$, then $P_\chi[s\mid s]=A+e_\chi B$. At every nontrivial specialization the full mixed period satisfies
$$
648(q^2-1)P_\chi[s\mid r]
=(a_{73}(\Pi)-2e_\chi)\,\mathcal U(\xi)\,(A+e_\chi B),                \tag{1}
$$
where, for $W_M(z)=\det(z,Mz)$ on the original two-dimensional rational residue plane and with zeros and poles omitted even at augmentation,
$$
\mathcal S(\xi)=\sum_{x\in\mathbf P^1(\mathbf F_q)}\xi((W_r/W_s)(x)),\qquad
\mathcal U(\xi)=-2q-\xi(73)\mathcal S(\xi)^2.                        \tag{2}
$$
Here $a_{73}$ is the weight-two adjacency eigenvalue, including both Satake terms. The ordinary numerator on the left of (1) uses all split-torus angles at $q$, including every angle outside the rational group. The split-torus averaging denominator $q^2-1$ is written explicitly. The signed sums on the right use both true class points of the same automorphic form, with one global scale. At $\xi=1$ choose the actual spherical vector of R57.164 at $q$ in both embeddings. The corresponding formula is $648P_\chi[s\mid r]=(a_{73}-2e_\chi)(A+e_\chi B)$. The separate open section and its norm terms at the trivial specialization are determined below.

## The conjugation and the class markings

One has $r^{-1}(s+tr)=h$, so $hsh^{-1}=tr$; indeed $(s+tr)s=tr(s+tr)$. Its reduced norm is $2t(t+1)$ and its absolute norm from $F_0$ is $2^5\,3^2\,73$. If $\sigma t=-t$ and the dagger denotes Hamilton conjugation, $h(\sigma h)^\dagger=12tu$. At each odd prime away from $73$ its projective local component is integral with unit reduced norm after a scalar adjustment. At the prime over $3$ with $t=-1\bmod3$ one divides by $3$: $v_3(t+1)=2$ by $(t-1)(t+1)=72$. The other $3$-adic component is a unit.

Recall $\mathrm{Cl}(k)=C_4$, $\mathrm{Cl}(L)=C_2$, and the nontrivial class of $L$ is $\mathfrak b=(5,t-2r)$ as proved in R57.161 and R57.164. Extension of a prime of $k$ over $5$ gives this class (or its inverse, which coincides with it). Indeed the prime stays inert in $L/k$ by the residue behavior of $73$, with its sign specified by reducing $tr$ modulo $5$. Thus the four rational $k$ class marks, evaluated after extension in the *translated* order, are literally $A,B,A,B$. A sum with the trivial or genus character of $k$ is $2(A+B)$ or $2(A-B)$, and either primitive quartic sum is zero. This statement concerns the four extended Hilbert marks. The nonzero rational-quaternion quartic period in R57.161–164 belongs to a different representation.

Let $\alpha=5+4r$. The prime $\mathfrak R_\alpha=(t,\alpha)$ of $L$ above $73$ satisfies $\mathfrak R_\alpha^2=(\alpha)$. It represents $\mathfrak b$. Indeed the unramified quadratic cover of $L$ is $L(\sqrt{\alpha})$ by R57.164. At this prime $\alpha/t^2=1/\bar\alpha\equiv1/10$, and $(10/73)=-1$. This checks its Frobenius and shows that both horizontal primes above $73$ switch the two marks. In a rational basis diagonalizing $r$ at $73$, the prime representative is $\operatorname{diag}(t,1)$. Its Hilbert vertex lies halfway between the rational vertices of $\mathcal O^2$ and $\operatorname{diag}(73,1)\mathcal O^2$ under the ramified tree embedding. The second rational vertex is also given by the global quaternion $\alpha$, because $N\alpha=73$ and the second diagonal entry is a unit. At $2$, $\alpha\equiv1\bmod4$; away from $73$ it fixes the other spherical vertices and the $r$-torus test at $q$. These two vertices form a rational $73$-loop with actual middle class $B$. The rational subgroup fixing the midpoint contains the edge Iwahori and its edge reversal, which acts there with sign plus since the Hilbert central character is trivial.

The two horizontal arrows at the primes over $5$ and $11$ also switch the two marks. Both primes are inert in $F_0$, split in $L/F_0$, and split in $k$; the prime over $11$ in $k$ is inverse to a generator over $5$ by the norm of $(1+s)/2$, which is $55$. The spherical adjacency eigenvalues after unramified quadratic base change are $a_5(\Pi)^2-10$ and $-22$ (the Gaussian eigenvalue at $11$ vanishes). Consequently the sums over the $24$ or $120$ off-apartment neighbors in the two signed class combinations are respectively $(a_5(\Pi)^2-10-2e_\chi)(A+e_\chi B)$ and $(-22-2e_\chi)(A+e_\chi B)$. At each of the two places over $3$, $L/F_0$ ramifies; its uniformizer class is nonprincipal since $\alpha\equiv-1\bmod r$ is a nonsquare in $\mathbf F_3$. The unique horizontal arrow switches the two marks and the other three neighbors have sum $-e_\chi(A+e_\chi B)$. These identities track the other local rows without imposing a relation between the two originally unknown marks.

## The two dyadic factors and the factor at 73

At both places of $F_0$ above $2$ the local representation is the original Hamilton type. The anticyclotomic tame modification is trivial locally: the Gaussian uniformizer $1+i$ and its conjugate differ by a Gaussian unit, of order prime to $p$, and Gaussian dyadic units have no moving conductor. Both $\chi$ are trivial on the unramified dyadic CM torus modulo center since its unit character is trivial and $2$ generates its valuation. Use the actual eight-point Tian–Yuan–Zhang model of R57.161. The six orthogonal equal-norm characters $f_\Delta(1+2z)=(-1)^{\operatorname{Trd}(\Delta z)}$ are indexed in the order
$$
2\Delta=i-j,\ i+j,\ j-k_{\rm H},\ j+k_{\rm H},\ k_{\rm H}-i,\ k_{\rm H}+i.
$$
Normalized to value $3$ at the identity, the invariant vector for $r$ is the sum of characters $1,2,5$ and the one for $s$ is the sum $1,3,4$, in zero-based indexing. For example, the twelve units $a+b(1+r)/2\bmod4$ with at least one of $a,b$ odd give the six sums $(0,12,12,0,0,12)$; using $s$ gives $(0,12,0,12,12,0)$. The torus-fixed line is one-dimensional, by the local theorem of Tian–Yuan–Zhang. Evaluation of the averaged reproducing kernel at the identity therefore gives the displayed sums as the fixed vector. Equivalently the sum for $r$ is the $i$ conjugate of the standard vector for $i+j+k_{\rm H}$; R57.161 verifies the second sum on all eight points. Only one term is common, so the orthogonal projection of the first vector onto the second is $1/3$ times the latter.

At the two places write $\Pi(h_\pm^{-1})f_r=c_\pm f_s^{\,0}$ locally, where $f_s^{\,0}$ has value $3$. The local model is real and unitary so $c_\pm\in\{1,-1\}$. Their ratio is the eigenvalue of $u=i+j$ on the toric line, by $h(\sigma h)^\dagger=12tu$ and the trivial center. This eigenvalue is $+1$ on both toric lines. Indeed $u$ normalizes both tori, and in the original rational level-32 definite realization its away-from-two components are maximal-order units; thus $f_s^{\,0}(u_2)=f_s^{\,0}(1)=3$ by rational left invariance. The identical argument applies to the $r$-line. As a consequence the combined coefficient relative to the two actual translated vectors is exactly $1/9$.

At $73$, write $v$ for the original spherical vertex and $v_*=h^{-1}v$. The vertices are adjacent since $\det h$ has valuation one. The split $s$-torus fixes its apartment through $v_*$; $v$ is off this apartment because $s/t$ would preserve the standard lattice in a diagonal integral basis, while $s\bmod t$ is a nonzero nilpotent. In particular it cannot vanish in the split maximal order: the Hamilton matrix at this odd prime remains split and some of its original integral coefficients are units. The split torus units act transitively on the $72$ off-apartment neighbors of $v_*$. The unweighted sum over all $74$ neighbors of $v_*$ is $a_{73}(\Pi)$ times its vector (residue degree one). The two complementary neighbors are translations by the mutually inverse horizontal primes just computed, so each acts as $e_\chi$ *after the full class sum*. Projecting the $v$ vector onto torus units and forming this period gives $(a_{73}(\Pi)-2e_\chi)/72$ times the period at $v_*$. This uses the actual centered neighboring lattice without rescaling between the two class marks.

## Complete split-torus average at the auxiliary prime

Let $E=\mathbf F_{q^2}$, with $\tau^2=-d$, $\tau^q=-\tau$, and choose $\rho\in\mathbf F_q$ with $\rho^2=-3$. We may read $t=\tau/\rho$. Put $\eta=\xi\circ N_{E/\mathbf F_q}$. For $\xi\ne1$ the subspace fixed by the first principal congruence subgroup in the balanced local principal series has the finite model of homogeneous functions
$$
v(cz)=\eta(c)^2v(z),\qquad (g v)(z)=\eta(\det g)v(g^{-1}z).
$$
This follows by restriction of the induced model to its integral maximal compact subgroup and reduction of the two angular unit characters. The split diagonal fixes exactly one line: on each axis its stabilizer acts nontrivially, while on the nonzero-ratio orbit its stabilizer is the center. In the eigenbasis of $r$ the function $v_r(z)=\eta(W_r(z))$ therefore spans this line, with value zero on the two axes. The preimage of the diagonal in the maximal compact is the unit group of the order with both off-diagonal entries divisible by the local uniformizer; this is a conjugate of the level-exponent-two Eichler order. The transferred vector is
$$
v_s^h(z)=(h^{-1}v_r)(z)=\xi(-73)^{-1}\eta(W_s(z)).
$$
In fact $W_r(hz)=(\det h/t)W_s(z)$ and $N(t)=-73$. The determinant factor in the action thus cancels exactly. The full split-torus unit quotient reduces to $E^\times$, acting simply transitively on the non-axis flags of the $s$-basis. The unaveraged projection of $v_r$ relative to $v_s^h$ on this orbit is
$$
\mathcal U(\xi)=\xi(-73)\sum_{x\in\mathbf P^1(E)}\xi(N(W_r/W_s)(x)),
$$
with both zero and pole assigned value zero. The two $s$-axes do not contribute to the vector average for nontrivial $\xi$, as their stabilizers have nontrivial character. Dividing the displayed expression by $q^2-1$ is the compact unit projection. All other local vectors match their translates away from the two dyadic places and $73$, and all real components are trivial on the definite group modulo center. This proves (1) once (2) is established.

Work in an $r$-eigenbasis with $r=\operatorname{diag}(\rho,-\rho)$ and $s=\left(\begin{smallmatrix}a_0&b_0\\c_0&-a_0\end{smallmatrix}\right)$. The invariant pairing $\frac12\operatorname{tr}(rs)=-3$ gives $a_0=\rho$ and $b_0c_0=-216$. On $x=z_1/z_2$ write the ratio as $F(x)=A_0x/(x^2+B_0x+C_0)$, where $A_0=-2\rho/c_0$, $B_0=-2a_0/c_0$, $C_0=-b_0/c_0$, and $\Delta=B_0^2-4C_0=-4d/c_0^2$. The denominator has nonrational roots $\theta,\bar\theta$. Denote by $S_1=\mathcal S(\xi)$ the rational sum and by $S_2$ the sum on $E$ used in the last display before multiplication by $\xi(-73)$. Combining rational unordered pairs with conjugate pairs gives
$$
\frac{S_1^2+S_2}{2}
=\sum_{D=X^2+vX+w}\xi\!\left(\frac{A_0^2 D(0)}{N D(\theta)}\right).
$$
A repeated rational root occurs once; the diagonal term of $S_2$ is its squared weight. The convention at infinity eliminates all divisors containing it.

The map $D\mapsto z=D(\theta)=(v-B_0)\theta+(w-C_0)$ is bijective onto $E$. Set $c=-\bar\theta/(\theta-\bar\theta)$; then $w=C_0+\operatorname{Tr}(cz)$ and $N(c)=-C_0/\Delta$. With $y=-cz/C_0$ the last sum becomes
$$
\xi(-A_0^2/\Delta)\sum_{y\in E}\xi(1-\operatorname{Tr}y)\bar\xi(Ny).
$$
Its constant is $\xi(-1/73)$ and its character convolution equals $-q$. Here is a direct verification. For a nontrivial additive character of $\mathbf F_q$, the lift relation $G_E(\bar\xi\circ N)=-G_q(\bar\xi)^2$ follows by summing over trace and norm: the two respective numbers of roots in the extension with that trace and norm and of ordered split pairs are $1-\chi_2(v^2-4w)$ and $1+\chi_2(v^2-4w)$, where $\chi_2$ is quadratic. The sum of the two weighted sums is zero because $\bar\xi$ is nontrivial. Also $H(v)=\sum_{\operatorname{Tr}y=v}\bar\xi(Ny)$ has $H(0)=0$ by scaling and $\xi^2\ne1$, and $H(v)=\bar\xi(v)^2H(1)$ for $v\ne0$. Thus $H(1)=-G_q(\bar\xi)^2/G_q(\bar\xi^2)$. Multiplication by $J(\bar\xi^2,\xi)=G_q(\bar\xi^2)G_q(\xi)/G_q(\bar\xi)$ and $G_q(\bar\xi)G_q(\xi)=q$ give the claimed value. It follows that $S_2=-2q\xi(-1/73)-S_1^2$, which proves (2).

In the cyclic group ring $\Lambda=\mathbf Z_p[C_m]$, let $\mathcal S$ be the rational open sum with terms $[F(x)]=g^{J(F(x))}$; write $N_m=\sum_{j<m}g^j$. The exact open-orbit coefficient is
$$
\mathcal U_{\rm open}=-2q-[73]\mathcal S^2+\frac{2(q^2-1)}m N_m.     \tag{3}
$$
Indeed the two sides agree at every nontrivial character, including those of smaller order. Their augmentations agree because the two open sums at the identity have sizes $q-1$ and $q^2-3$. Character evaluation on the full finite cyclic group is injective in characteristic zero, and all coefficients displayed are integral. At the two $s$-axes the unaveraged contribution in the trivial-character sector is $(q^2-1)N_m/m$ for each, in the natural invariant gauge below. This records precisely the difference from the separate spherical test.

The product of $F(x)$ over rational lines other than the two $r$-axes is $-18/73$. For the denominator the product of $W_s$ over the full projective line (use representatives $(x,1),(1,0)$) is $4d$ by the conjugate-root difference. The two removed values have product $-b_0c_0=216$. For the numerator the remaining product is $-1$ using $W_r(x,1)=-2\rho x$. Therefore
$$
\mathcal U_{\rm open}\equiv-2-J(18/73)^2T^2
\pmod{p^e,T^3}.                                                       \tag{4}
$$
Indeed $q\equiv1\bmod m$, $\mathcal S(1)=q-1$, and its linear term is the discrete logarithm of the product. The coefficients up to degree two of $N_m$ are $\binom m1,\binom m2,\binom m3$, all divisible by $m$ for $p>3$. The finite sum in (3) is a $\Lambda$-unit. At the closed point $a_{73}(\Pi)=-6$ by the original Gaussian character (the primary norm-73 root of trace $-6$). Both factors at $73$ in (1) are units for sufficiently large study primes. None of these unit statements divides by $q^2-1$.

## The smaller rational compact groups and the missing angles

The rational maximal compact group reduces here to $\mathrm{GL}_2(\mathbf F_q)$. Its orbits on $\mathbf P^1(E)$ are the rational flags and their complement. At a nontrivial character it has no invariant line supported on rational flags, by the rational Borel stabilizer, and exactly one on the other orbit. Use there the fixed gauge
$$
e_{\rm ns}(z)=\xi^2(\det(z,\bar z)/\tau).
$$
On a representative $z=(w+v\tau,1)$ the determinant quotient is $2v$. In the $r$-basis the average relative to this gauge is
$$
a_r=\frac1q\sum_{x\in\mathbf F_q}\xi(-3(x^2+d))
=-\frac{\xi(-3d)}q J(\chi_2,\xi).
$$
The sign uses $(d/q)=-1$, $(-1/q)=1$. To compute the other average take the rational companion basis of $s$, in which $W_s(z)=z_1^2+d z_2^2$. A rational basis change preserves the gauge with its balanced determinant action. Put $b=(w^2+d(v^2+1))/(2v)$; then $N(W_s(z))/(4v^2)=b^2-d^2$. The conic $w^2+d(v-b/d)^2=(b^2-d^2)/d$ has $q+1$ affine solutions for $b\ne\pm d$ and one at either boundary. No solution has $v=0$ because $-d$ is nonsquare. Thus
$$
a_s^h=\frac{q+1}{q(q-1)}\xi(-73)^{-1}\xi(-d^2)J(\chi_2,\xi),
\qquad (q-1)a_s^h+(q+1)a_r=0 .
$$
At augmentation use the open sections (one off the two corresponding axes). The $r$-averages on the rational and nonrational orbits are $(q-1)/(q+1),1$; the $s$-averages are $1,1-2/[q(q-1)]$. In particular the combination $(q-1)v_s^h+(q+1)v_r$, after rational compact averaging, has coefficients $2(q-1)N_m/m$ and $2(q-1)(q+1)N_m/(mq)$ on the two trivial orbit gauges. The individual projections do not have an integral splitting denominator at $p$.

For the smaller rational *nonsplit* torus of $s$, the compact quotient has order $q+1$, a $p$-unit. Use an $s$-eigenbasis $e_+, e_-=\bar e_+$ and slope $\kappa$ therein. Its non-axis orbits are $N\kappa=k_0\in\mathbf F_q^\times$, including the rational flags at $k_0=1$. The two remaining flags are the $s$-axes. Write $r=\left(\begin{smallmatrix}a'&b'\\c'&-a'\end{smallmatrix}\right)$ with $a'=-3/\tau$, $c'=\bar b'$, $b'c'=-216/73$. Then
$$
F=W_r/W_s=C \frac{(\kappa-\kappa_+)(\kappa-\kappa_-)}{\kappa},
\qquad C=-c'/(2\tau),\quad -NC=18/73^2 ,
$$
where $N\kappa_\pm=1$, and $\kappa_+\kappa_-=-b'/c'$. For $k_0\ne1$, multiplying over $\kappa^{q+1}=k_0$ gives
$$
\prod F=(18/73^2)(k_0-1)^2/k_0 .
$$
Indeed each root term has product $1-k_0$, the product of all $\kappa$ is $-k_0$, and $C^{q+1}=NC$. For $k_0=1$ use the rational basis and the preceding product $-18/73$, deleting the two zeros. These same gauge-free rational products determine the full first-order coefficients since the actual pointwise ratio is $\xi(-73)\xi(N F)$.

Specifically in $(\mathbf Z/m)[T]/T^2$ the small-torus average of $v_r$ divided by $v_s^h$ on $k_0\ne1$ is $1+T(J(18/73)+J((k_0-1)^2/k_0))$. On the orbit $k_0=1$ it is $T J(18/73)$, because its constant is $(q-1)/(q+1)=0\bmod m$. At the two $s$-axes $v_s^h=0$, while the averaged $v_r$ in the $e_{\rm ns}$ gauge is exactly $\xi(-648)$ at both. For example, on $e_+$ with $d_0=\det(e_+,e_-)$ one has $W_r(e_+)=c'd_0$, $\bar d_0=-d_0$, and $\det(e_+,\bar e_+)/\tau=d_0/\tau$; hence its ratio is $\xi(db'c')=\xi(-648)$. The other axis gives the same norm. This gives the actual varying first-order terms lost by replacing the original torus by the rational maximal compact. The averaging in (1) instead uses every $k_0$ and accounts for both axes.

In particular the two unaveraged mixed periods have the same auxiliary unit in (1), and the two ramified-edge factors differ. The nontrivial-character comparison of their ratio simply multiplies $(A+B)/(A-B)$ by $(a_{73}(\Pi)-2)/(a_{73}(\Pi)+2)$. The absolute first-order vanishing of $A+B$ still depends on the original scalar $U$ of R57.164. This calculation gives no prime-uniform lower bound on that first coefficient.

The computational certificate checks the two old dyadic projectors, all rational torus orbits and the complete equality (3) coefficient by coefficient on an original auxiliary prime. For the source representation and class normalization see R57.161 (9cd35c3976bca0835314259fe45d248bab65757c), R57.163 (2098d8bc596d52deaf24364acd3e0ac1f11721e7) and R57.164 (d5958f4abbd77f91c22ab51d194d6f88825d10b4); the dyadic model is Tian–Yuan–Zhang, *Genus periods, genus points and congruent number problem*, Theorems 2.4 and 2.6 and Lemma 2.5, Asian J. Math. 21 (2017), pp. 727–731.


## Reproducible finite check

The [verification script](../scripts/r166-two-hilbert-cm-embeddings-and-the-auxiliary-transfer.mjs) was executed independently by the root session on 2026-12-09 05:07:42 UTC. It verifies the two dyadic projectors on all eight marks, their exact one-third inner-product ratio, every rational norm-one orbit and both axes at the original auxiliary prime $q=157$, and all thirteen coefficients of (3) for $m=13$. Its first three coefficients are $(11,0,9)$ modulo $13$, and the full rational product is $146$ modulo $157$. These checks support the explicit finite identities; the general arguments above, not the sample, prove (1)–(4). Neither the script nor the unit transfer establishes the required nonvanishing over infinitely many study primes.
