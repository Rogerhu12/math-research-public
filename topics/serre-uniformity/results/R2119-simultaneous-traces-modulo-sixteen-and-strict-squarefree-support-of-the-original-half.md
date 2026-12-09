# The simultaneous trace modulo sixteen and strict squarefree support at both ordered factors

Take an actual rational half in the negative-square Eisenstein branch of an original non-CM elliptic curve. Let $m=\prod_{p\in S}p^{g_p}$, where $S$ is any nonempty set of its actual primes $p>37$ and $1\le g_p\le h_p$ are attained original Cartan sublayers. The initial prime giving this branch has field $M=\mathbf Q(\sqrt{-3})$; the additional primes may have different rotation fields. The endpoints are written $u=a^{2m},v=b^{2m}$. The original pole identity that gives this normalization is recalled below. Write $b=XY$ with its actual ordering, and $S_Z=\operatorname{sf}(Z)$ for $Z=X,Y$. Interchange the endpoints in the positive-half convention. There are absolute $c,C>0$ for which

$$
             S_X,\ S_Y\ \ge C m^{4+c},\qquad
             \operatorname{sf}(b)= S_X S_Y\ \ge C^2m^{8+2c}.       \tag{1}

$$
The opposite endpoint satisfies $\operatorname{sf}(a)\gg m^{8+c_2}$ effectively for an absolute $c_2>0$, including different signs at the coefficient primes. In (1) the constants are effective on the respective branches $S_Z>1$. The unqualified constant in (1) also uses the finite square branches of the earlier binary-power theorem, without an effective solution of their generalized Fermat equations. Together with the strict bound on the other endpoint, $\operatorname{sf}(ab)\gg m^{16+c'}$ for an absolute $c'>0$. These restrictions apply to each exceptional input in this half branch, with arbitrary height and any number of coefficient primes. They leave open inputs with large squarefree supports. Earlier bounds for one prime had exponents $4-\delta$ and $8-\delta$. [Original ordered factorization, residual certificate, and earlier bounds](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md)

In the negative-square parametrization the reduced ratio $u/v$ has coprime positive numerator and denominator, both prime to 6, and the original model is $y^2=x^3-3S^2x+2(u^2+v^2)S^2,\ S=u^2-v^2$. Its $c_4=144S^2$ and $\Delta=-6912u^2v^2S^4$ give $J=-432(u/v-v/u)^2$. At every $q\mid uv$, this gives

$$
                        -v_q J=2v_q(uv).

$$
The initial half branch already has both endpoints even powers. At an actual Cartan layer $p^{h_p}$ an original true pole has $p^{h_p}\mid -v_qJ$ and $q\equiv1$ or $-1\bmod p^{h_p}$, according to its own Cartan-field sign. Thus $2m\mid v_q(uv)$ at each such prime. Coprimality gives the stated common powers, and every $q\mid ab$ satisfies $q^2\equiv1\bmod m$. This proof keeps the individual quadratic signs at the distinct coefficient primes. The ordered coprime factors of $b$ are the same prime blocks for all these powers, by their common integral forms away from six. All congruences below will allow any of the $2^{\omega(m)}$ square roots of one.

## One integral comparison on both isogenous lattices

Write $[u,v]$ for $y^2=x(x^2+ux+v)$. The true ordered parametrization gives

$$
 A=c_1^2+2c_1d_1+3d_1^2=3^{2e}X^{2m},\quad
 B=c_1^2-2c_1d_1-5d_1^2=Y^{2m},\quad L=c_1^2-3d_1^2,\quad e=0,1.

$$
Its signed level-768 curve and reference are

$$
  E=[12L-8B,6A^2],\qquad E_0=[4,6].

$$
In fact $E$ is the twist by $(z/3)$ of $[4z,2\cdot3^{1+4e}X^{4m}]$, since $(z/3)z=3L-2B$. Primes of $XY$ are all $\ge2\max_{p\mid m}p-1$, apart from the vacuous possibility of an empty prime support, and $X,Y>1$. All sign choices are common to the coefficient primes. [Signed integral model on both endpoints](R2119-a-second-fixed-frey-curve-at-every-prime-of-the-opposite-endpoint-of-an-original-half.md)

We use $E[m]\simeq E_0[m]$. Here are the lifting details. Before twisting the conductor is $768\operatorname{rad}(XY)$; the integral discriminant is $-2^9 3^{2+8e} X^{8m}Y^{4m}$, minimal at 2 and 3 since their valuations are less than 12, and at each prime of $XY$ by multiplicative reduction and the unit $c_4$. At each $p\mid m$ it has good reduction. The retained valuations are prime to $p$, and every removed valuation is divisible by $p^{g_p}$. The full residual image of the reference at $p>37$ gives strong irreducibility; its rational five-isogeny and the large-prime image result in the fixed-reference theorem suffice for that image. The original level-768 certificate, at 5 and at the retained multiplicative prime 3, gives exactly one newform class and coefficient prime producing the true residual representation. At 5 the only two surviving rational systems are the two signs of $E_0$, and the nonrational characteristic polynomial on the complementary space has value at $-2$ supported only at 2. At 3 the sign is exactly $(z/3)$. The unique surviving coefficient field is rational. Apply Dahmen–Yazdani's prime-power level-lowering theorem to the untwisted model at each $p$ and twist back by that common sign, then take the product. The same comparison holds for the two rational two-isogenous quotients $E',E'_0$. [Dahmen–Yazdani, *Level lowering modulo prime powers and twisted Fermat equations* (2012), Theorem 2 and Remark 3](https://arxiv.org/pdf/1009.0284#page=3)

There is a marked isomorphism $E[4]\simeq E_0[4]$ on the entire rational Galois group, taking $T=(0,0)$ to $T$. In the affine chart $d_1/c_1=v$, scale the cubic roots by $c_1^{-2}$. The normalized curve lives over the geometrically connected smooth conic $u^2=1-2v-5v^2$, with the degenerate fibers removed. The reference fiber is $u=1,v=0$. Here $c_1\ne0$ as $B>0$. For $w=\pm\sqrt{-2}$, the two unscaled nonzero roots are

$$
   r_w=(4+w)B-6L=(-2+w)\left(c_1+(1+w)\,d_1\right)^2,
   \qquad r_w-r_{-w}=2w B .

$$
Every ordered root difference of the scaled curve is a constant times a square over the geometric conic, including $B/c_1^2=u^2$. The elementary halving formula for the labeled two-points shows that all four-torsion is rational over the geometric function field. The finite étale group on the smooth open conic therefore has trivial geometric monodromy. Its whole Galois action factors through the constant field, and the two rational fibers have the same marked representation. The Weil pairing, and the section $T$, are preserved by identifying the fibers over the geometric open. This extends the earlier separate comparisons on the two quadratic stabilizers.

The same comparison holds using just the ordered primitive equation $3^j X^{4m}-Y^{4m}=2z^2$, $j=1,5$, its odd coprime bases prime to six, and $q^2\equiv1\bmod m$ for $q\mid XY$. This matters for denominators at a divisor of the original index, where the first half's opposite endpoint need not occur. Put $\theta^2=-2,\ e_z=(z/3)$. The normalized roots are $r_\theta=\theta(Y^{2m}+e_z\theta z)$ and its conjugate, and $r_\theta^0=\theta(1+\theta)$ on $E_0$. In $\mathbf Z[\theta]$ the two conjugates of $Y^{2m}+\theta z$ are coprime, and the prime over 3 is fixed by $\theta=-e_z\bmod3$. Unique factorization gives $Y^{2m}+\theta z=(1+e_z\theta)^j\gamma^{4m}$. The positive unit sign is forced by its real part modulo 8, exactly as in the ordered factor theorem. Sending $\theta$ to $e_z\theta$ shows that $r_\theta/r_\theta^0$ is a square in $\mathbf Q(\theta)$. Take a square root for this ratio and its Galois conjugate for the ratio of the other two roots. For the pair of nonzero roots the ratio of differences has rational square root $Y^m$. Thus the three square-root ratios for unordered pairs of the labeled two-points are equivariant under the whole rational Galois group, with the same ratios for reverse order. To see explicitly that this gives the marked module, take compatible radicals of each root difference, $i=\sqrt{-1}$ fixing the convention for reversing the order. The signs and permutations of all these radicals under each Galois element agree on the two fibers. A half of the $i$-th two-point has abscissa $r_i+\sqrt{r_i-r_j}\sqrt{r_i-r_k}$ and ordinate equal, up to consistent sign, to the product of these two radicals times their sum; changing signs translates the halves by the same labeled two-points. Such halves generate the four-division group. This proves the claimed equivariance even for an element interchanging the two conjugate roots. The level-lowering proof and all the inertia arguments only use the primitive signature and pole congruences. In this variant assume $X,Y>1$, as holds in the applications below.

Identify these mod-four lattices, choose lifts of the bases to the two Tate modules, with their first mod-two vectors $T$, and write $g,g_0$ for the matrices of the same absolute Galois element. In additive $\mathbf F_2$ notation set

$$
 x=e_{-2},\quad y=e_6,\quad l=e_{-1},\qquad
      gg_0^{-1}=1+4D\bmod8 .

$$
Here $e_d$ is the sign of the action on $\sqrt d$, written additively. The common reduction is $I+xE_{12}$, and $D$ is trace-zero by the determinants. Its lower-left entry is a genuine quadratic character because conjugation by that reduction fixes this entry. It is unramified outside 2 and 3. For $q\mid X$ the Tate discriminant exponent is $8m v_qX$, so inertia is trivial modulo 8. For $q\mid Y$ it is $4m v_qY$. Reduction is multiplicative and $T$ reduces to a smooth point of order two since $6A^2$ is a unit. In a Tate basis this is the root-of-unity line modulo two, and the only possible mod-eight inertial difference is $4E_{12}$. The reference is good at both types of primes; all other odd $q>3$ are good for both models.

At the primes $5,7,13,23$, all four classes modulo 24 with $x=1$, both curves are good. Their integral traces agree by the residual congruence and $4\sqrt{23}<p$. At such a prime $(\operatorname{tr}g-\operatorname{tr}g_0)/4\bmod2=D_{21}$. Hence this unramified-outside-six character vanishes on the whole affine coset $x=1$ of the elementary character group for $-1,2,3$; that coset spans the group. Thus $D_{21}=0$ globally. The upper triangular trace-zero matrices $bI+cE_{12}$ are fixed by $I+xE_{12}$, so $b,c$ are genuine quadratic characters on $G_{\mathbf Q}$. The inertia calculation gives that $b$ and $\xi_Y=c+e_{S_Y}$ are unramified outside six.

In the two-isogenous lattices use the bases $(e_2,e_1/2)$ on both sides. The transformation of a matrix $\left(\begin{smallmatrix}u&v\\w&z\end{smallmatrix}\right)$ becomes $\left(\begin{smallmatrix}z&w/2\\2v&u\end{smallmatrix}\right)$. In particular the dual lattices also agree modulo four, by $D_{21}=0$. Their difference modulo eight is $I+4(bI+c'E_{12})$. Now their common residual field is $\mathbf Q(\sqrt6)$. The dual discriminant has exponent $8m v_qY$ at $q\mid Y$ and $4m v_qX$ at $q\mid X$, and at the latter $T'=(0,0)$ is smooth, from the unit second coefficient $-8Y^{4m}$. This gives a third rational quadratic character $c'$, with $\xi_X=c'+e_{S_X}$ unramified outside six.

For every Galois element in these same bases, including the two complementary nonsplit cases, the trace formula is

$$
 \boxed{\quad \frac{\operatorname{tr}g-\operatorname{tr}g_0}{8}
       \equiv b(l+xy)+c\,y+c'\,x\pmod2 .\quad}                    \tag{2}

$$
To verify it, take $gg_0^{-1}=I+4D$ modulo sixteen. The off-diagonal entries of $D$ have residues $c\bmod2$ above and $2c'\bmod4$ below. The two diagonal entries are $b+2a_1,b+2a_2\bmod4$ where $a_1+a_2=b\bmod2$, since $\operatorname{tr}D=0\bmod4$. The lower-left entry of $g_0$ is $2y\bmod4$ by the dual residual representation. Also $\operatorname{tr}g_0/2=1+l+xy\bmod2$ by its determinant modulo four. Expanding $\operatorname{tr}(4Dg_0)$ gives (2). In particular the new class $x=y=1$ measures $e_{S_XS_Y}$ up to a fixed character on that coset, and corresponds to splitting in the Eisenstein field with both other two-division fields nonsplit. The functions $b,\xi_X,\xi_Y$ range over the finite list of rational quadratic characters supported at 2 and 3. No Chebotarev threshold in the actual prime $p$ is needed in (2).

## Positive Frobenius classes for the two actual symbols

For the measurement of $S_Y$ put $J=\mathbf Q(\sqrt{-2})$, $J'=\mathbf Q(\sqrt6)$; for $S_X$ interchange these two. Write $\kappa,\eta_0$ for their respective quadratic characters over $\mathbf Q$, in multiplicative notation. On the rational residue classes $\kappa=+1,\eta_0=-1$, (2) implies

$$
 (\operatorname{tr}g-\operatorname{tr}g_0)/8\equiv e_{S_Z}+e_\rho .
                                                                     \tag{3}

$$
Here $\rho$ is a single rational quadratic character supported at 2 and 3. Indeed, in the three-dimensional elementary group of $-1,2,3$, the two prescribed independent evaluations $x,y$ leave an affine line with two points. Every function on it extends to a linear functional on the ambient group, since its two points are distinct nonzero vectors and hence linearly independent. Apply this to the bounded terms in (2). Put $\lambda=\rho\chi_{S_Z}$. If $q\nmid6mXY$ in (3) has $\lambda(q)=-1$, its nonzero trace difference is a multiple of $8m$, so $q\ge4m^2$.

There is also a fixed positive-density rational Frobenius class for each $Z$ with

$$
   q\equiv1\bmod24,\quad
   q\nmid6mXY,\quad \lambda(q)=-1 \quad\Longrightarrow\quad
                             q\ge16m^2.                              \tag{4}

$$
More precisely, take the class of 1033 in the eight-division field of $E_0=[4,6]$ together with $\mathbf Q(\zeta_{24})$ for $Z=Y$; for $Z=X$ take the class of 241 for $E'_0=[-8,-8]$ with the same cyclotomic factor. At the displayed primes the reference curve has full four-torsion, while the abscissa of either half of $T$ is a nonsquare. Here are exact finite-field checks; the square tests can equivalently be made by raising to $(q-1)/2$.
* At 1033 take $\sqrt{-2}=167,\sqrt6=218$. The two roots $-2\pm167$ and their difference $334$ are squares, as is $-1$, and $218$ is nonsquare.
* At 241 take $\sqrt{-2}=38,\sqrt6=27$. The two roots $4\pm54$ and their difference $108$ are squares, as is $-1$, and $76=2\sqrt{-2}$ is nonsquare.

At either prime the root differences give all four-torsion by halving, and the two types of halves of $T$ have $x$-coordinate $\pm\sqrt{6}$ or $\pm\sqrt{-8}$, respectively. If $g_0=I+4K\bmod8$, the nonsquare assertion means $K_{21}=1$ in the indicated bases. Indeed, take a point $P$ of order four with $2P=T$. Frobenius minus one on a half of $P$ gives the two-point $K e_1$. Its image modulo the distinguished line $\langle T\rangle$ is the obstruction for $P$ to lie in the image of the dual two-isogeny, whose Kummer coordinate is its abscissa. This follows also by factoring multiplication by 2 as the isogeny with kernel $T$ followed by its dual and using their connecting maps. Thus the class of $K e_1$ is nonzero there. Conjugating $K$ by the residual rational image preserves this condition. All these claims therefore hold on the entire indicated Frobenius class.

For its primes all rational characters unramified outside six vanish in additive notation. Thus $gg_0^{-1}=I+4D\bmod32$, where $D\bmod2=e_{S_Z}E_{12}$ in the corresponding (original or isogenous) lattice. The determinant identity gives $4\operatorname{tr}D=-16\det D\bmod32$. Since $\det D=0\bmod2$, now

$$
    \operatorname{tr}g-\operatorname{tr}g_0
         \equiv 16\,\operatorname{tr}(DK)
         \equiv 16e_{S_Z}\pmod {32}.

$$
The two isogenous curves have the same traces and the same comparison at $m$. A nonzero trace difference on this class is at least $16m$ in absolute value. This proves (4).

## A strict bound with effective constants on each nonsquare branch

Fix $s=S_Z>1$, so $m<s^2$ since $m\mid q^2-1$ for every prime $q\mid s$. On integral ideals of the fixed quadratic $J$ set $\eta=\eta_0\circ N$, $\lambda_J=\lambda\circ N$, using the ideal norm to $\mathbf Q$. Remove all factors over $H=6ms$. Define, with ideal convolution,

$$
 A=1*(\eta\lambda_J)\ge0,\qquad B=\eta*\lambda_J=\lambda_J A

$$
on ideals prime to $H$ and zero elsewhere. Write $\mathcal A(x),\mathcal B(x)$ for the two sums over norms up to $x$. For every fixed small $\varepsilon>0$, at $x=s^{1/2+\varepsilon}$ one has effectively $\mathcal B(x)=o_\varepsilon(x/\log x)$. We include the rational character-sum calculation to cover a moving product $m$.

The Dirichlet series for $B$ over $J$, grouped by absolute norm, factors into the four rational Dirichlet series with characters $\eta_0,\kappa\eta_0,\lambda,\kappa\lambda$, all with the same rational factors deleted over $H$. This follows at every split and inert prime, and primes ramified in $J$ were removed. The first two are nonprincipal fixed characters modulo 24. The sum of either of them up to $z$, after deletion, is $O(24\tau(H))$ by inclusion-exclusion. Their convolution therefore has sum $O(\tau(H)^2\sqrt z)$ by the Dirichlet hyperbola formula. Each of the two moving factors is the primitive quadratic character at the odd squarefree modulus $s$ times a fixed character modulo 24. The latter assertion follows by quadratic reciprocity since $(s,6)=1$. On the residue classes modulo 24 the usual Burgess bound for intervals at cube-free modulus $s$ applies, with an invertible linear shift. For $z\ge s^{1/4+\varepsilon/4}$ up to $x$, its sum after the extra deletions is $O_\varepsilon(zs^{-\delta})$ for some effective $\delta>0$. Indeed at the divisors $d\mid\operatorname{rad}(6m)$ with $d\le s^{\varepsilon/8}$, apply Burgess at length $z/(24d)$, choosing a fixed sufficiently large moment; for larger divisors use the trivial estimate and $\tau(6m)=s^{o(1)}$. Factors at $s$ already vanish in the primitive character. The estimates are absolute for our fixed list; the precise cube-free interval bound and its effective parameter dependence are also stated in [Heath-Brown, *Burgess’s Bounds for Character Sums* (2013; preprint 2012), equation (1) and the one-interval case of its theorem](https://arxiv.org/pdf/1203.5219). [Burgess, *On character sums and L-series. II* (1963)](https://doi.org/10.1112/plms/s3-13.1.524)

At $Z\ge Y_0=s^{1/2+\varepsilon/2}$, $Z\le x$, a second application of the hyperbola formula, split at $\sqrt Z$, shows that the convolution of the two moving factors has partial sums $O_\varepsilon(Zs^{-\delta'} )$ for some effective $\delta'>0$. To convolve with the fixed pair, first take the moving index $n\le Y_0$; the sum has absolute bound $\ll\tau(H)^2\sqrt{xY_0}\log(2x)$ by the divisor bound for the moving coefficients. In the rest the fixed index $k$ is at most $x/Y_0$; sum the moving pair in $(Y_0,x/k]$ at a cost $\ll_\varepsilon xs^{-\delta'}\log^2(2x)$. Since $H\ll s^3$, these estimates prove the signed assertion.

Put $y=x^{1-\theta},z=x^\theta$ for $0<\theta<1/100$. Suppose $y<(m-1)^2$. If an ideal of norm at most $x$ has $A>0$ and $\lambda_J=-1$, some prime ideal at odd valuation has $\eta=\lambda_J=-1$. This prime has rational prime norm $q$: an inert prime would have square norm. It is above a rational prime split in $J$, inert in $J'$. The star factors remove coefficient primes. By (3) each such $q\le y$ divides $XY$, hence satisfies $q^2=1\bmod m$. The total $A$-weight of all ideals of norm $\le x$ divisible by any such $q$ is $o(x/\log x)$, effectively at fixed $\theta$. Indeed the coefficients grouped by norm are bounded by the fourfold divisor function $\tau_4$. Since $\tau_4(qn)\le4\tau_4(n)$, the weight is

$$
      \ll x\log^3(2x)\sum_{\substack{q\le y\\ q^2\equiv1\bmod m\\q\ {\rm prime}}}\!\frac1q
      \ll x\log^3(2x)\,2^{\omega(m)}
              \big(m^{-1/2}+\log(2x)/m\big) .

$$
Here $m>x^{(1-\theta)/2}$, and there are $2^{\omega(m)}=m^{o(1)}$ residue classes. Each positive integer $q>1$ in them has $q>\sqrt m$, and the harmonic sum on each class is at most $m^{-1/2}+O(\log(2x)/m)$. For the remaining negative ideals the bad-norm prime lies above $y$, necessarily unique and of valuation one. Removing this prime leaves an ideal $\mathfrak u$ of norm at most $z$. There are at most two choices over each rational prime and $A(\mathfrak q)\le2$. The elementary prime-counting bound consequently gives an absolute $C_1$ with

$$
 \mathcal A(x)-\mathcal B(x)
 \le C_1\frac{x}{\log x}\sum_{N\mathfrak u\le z}\frac{A(\mathfrak u)}{N\mathfrak u}
                +o(x/\log x).                                      \tag{5}

$$

For a lower bound use rational primes in the fixed class (4), choosing one of the two degree-one ideals at each such prime, once and for all. Discard primes dividing $6ms$ and those satisfying $q^2=1\bmod m$. All remaining primes of this class below $y$ have $\eta=\lambda_J=+1$ and contribute $A(\mathfrak q)=2$, by (4). For each $\mathfrak u$ in (5) with $A(\mathfrak u)>0$, use three such primes in the respective ranges

$$
 (x^{2\theta},x^{1/10}],\qquad (x^{1/5},x^{1/4}],\qquad
 (b_2/2,b_2],\quad b_2=x/(N\mathfrak u\ q_0q_1).

$$
The last upper endpoint lies between $x^{.65-\theta}$ and $x^{.8}$. The four ranges of prime factors (including those of $\mathfrak u$) do not overlap, so their product ideals give distinct contributions, with norms in $(x/2,x]$. On an interval with upper endpoint $b'$ the root classes modulo $m$ cost at most $O(2^{\omega(m)}(b'/m+1))$ primes. In the first two windows $b'<m$, so even the entire harmonic loss is $O(m^{o(1)}x^{-2\theta})=o(1)$. In the last interval the loss is $o(b_2/\log x)$ uniformly. These estimates use $x^{(1-\theta)/2}<m<s^2$. The additional deletions in all the ranges have at most $O(\log s)=O_\varepsilon(\log x)$ prime factors. Denote the fixed density in (4) by $\delta_0>0$. The prime number theorem for that one fixed class gives $\gg\delta_0 b_2/\log x$ admissible primes in the last range, uniformly there. Partial summation gives harmonic sums tending to $\delta_0\log(5/4)$ and $\delta_0\log(1/(20\theta))$ in the second and first ranges. The implied fractions of the main terms can be chosen absolute by first fixing $\theta$ and then allowing $x$ to grow. The fields of the two tests (4) are fixed and explicit, so the thresholds are effective, including any real-zero constant for these fixed fields, by [Lagarias–Odlyzko, *Effective Versions of the Chebotarev Density Theorem* (1977), Theorems 1.3–1.4](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf). Hence for some effective $C_2>0$ independent of $\theta$,

$$
 \mathcal A(x)\ge C_2\log(1/(20\theta))\,
      \frac{x}{\log x}\sum_{N\mathfrak u\le z}\frac{A(\mathfrak u)}{N\mathfrak u}. \tag{6}

$$
Choose $\theta$ with $C_2\log(1/(20\theta))>3C_1$, and take $\varepsilon=\theta/12$. The unit ideal alone contributes 1 in this sum. Thus (5), (6) and the signed estimate contradict $y<(m-1)^2$ for all sufficiently large $s$, with an effective threshold. Since $(1/2+\theta/12)(1-\theta)<1/2$, this proves the strict exponent in (1). Bounded $s>1$ have $m<s^2$, which also permits an effective constant. If $s=1$, the fixed proper signature $(8,4,2)$ or $(4,8,2)$ in the original theorem gives finitely many endpoint triples after raising their bases to the corresponding $m$-powers. As $X,Y>1$, this bounds $m$ on that exceptional finite set without providing a numerical threshold. Taking the weaker of the two constants gives exactly (1).


For a single original prime with $3\mid N$, the original tripling formula supplies $r=N/3$, the ordered $b_0^p$ there and its two nontrivial ordered coprime factors. This is the primitive signature just treated; every prime of its two bases remains an actual signed pole of the original input. Apply (1) at $r$ to obtain $\operatorname{sf}(b_0)\gg p^{8+2c}$. The earlier disjoint complementary block has $\operatorname{sf}(b_1)\gg_\delta p^{8-\delta}$, and $b_0\ll\max(a,b)^{1/9}\exp(O(1)/p)$. Therefore, for an absolute $c_1>0$,

$$
    \operatorname{sf}(b)\gg p^{16+c_1},\qquad
    \max(a,b)\gg p^{72+c_1}\qquad(3\mid N).

$$
This final assertion only uses the previously established tripling estimates at a single actual prime. [The two denominator blocks at an original half](../notes/2026-12-08-the-two-pole-products-in-the-tripling-at-an-original-half.md)

## The opposite endpoint with different quadratic-field signs

The single-sign result and its common marked four-division comparison are proved in [the effective opposite-endpoint splitting theorem](R2119-a-splitting-window-for-the-actual-squarefree-endpoint-at-every-attained-power.md). This section extends its good-prime argument to the full mixed modulus; its stronger individual bad-prime statements keep their original sign hypotheses.

Let $s_a=\operatorname{sf}(a)$. The previously established exclusion of a square opposite endpoint for the initial Eisenstein prime gives $s_a>1$, since both its prime-power base and the common $m$-base have the squareclass of the positive square root of $u$, all retained exponents being odd. In particular $m<s_a^2$. The effective lower bound $s_a\gg m^{8+c_2}$, for some absolute $c_2>0$, also holds for the present collection of fields. We record why the possible different signs do not destroy this deduction.

In the simultaneous level-384 comparison, the Frey model is $[2w,-2a^{2m}]$, with $w^2+2a^{2m}=3^{1+2e}X^{4m}$. For every $p\mid m$ the local checks and level-lowering inputs use this primitive integer equation with bases $a^{m/p}, X^{m/p}$, good reduction at $p$, and the same integral level-768 model. Initial primes $5,7,13$ used to distinguish the two possible references are good, since any pole divisor is at least $2p-1$. The comparisons at these primes depend on the common integer forms and on the common branch $e$; they do not require identifying the quadratic field of a second coefficient prime with the field of the first one. The rational sign $(a/3)$ is unchanged on every odd power. The retained discriminant valuations at level 384 are 8 and $1+2e$, and those at the removed primes are divisible by $4m$. The verified uniqueness of the coefficient prime, strong irreducibility, and Dahmen–Yazdani therefore lift the comparisons to each $p^{g_p}$. This gives the same single integral trace congruence modulo $m$ at good primes outside $m$ as in the earlier signed statement. [The simultaneous fixed references](R2119-the-simultaneous-level-384-and-768-comparisons-of-an-original-half.md)

Now use the opposite-endpoint theorem's two **good-prime** comparisons. Write $\lambda_a=\chi_{\mathbf Q(\sqrt{(a/3)a})}$ and $\beta=\chi_3$. For $\ell\nmid6maX$ with $\beta(\ell)=\lambda_a(\ell)=-1$, the trace difference on its level-384 pair is $4\bmod8$, hence $\ell\ge m^2$. A fixed positive-density class, given there by 97 at the four-division level, has $\beta=+1$ and requires $\ell\ge4m^2$ if $\lambda_a(\ell)=-1$. These comparisons concern the true same fiber and the same mod-eight discrepancy, independently of the rotation fields at individual $p$. The earlier pointwise determination of the Tate trace at bad primes is not required here.

For precision, on the integers prime to $6ms_a$ take $A=1*(\beta\lambda_a)$ and $B=\beta*\lambda_a$. At $x=s_a^{1/4+\varepsilon}$, the signed sum is $o(x/\log x)$ effectively by the fixed-plus-varying hyperbola proof of that theorem. To delete all of $m$, split its divisors at $s_a^{\varepsilon/8}$ in the Burgess estimates as above and use $\tau(6ms_a)=s_a^{o(1)}$ on the fixed-character sums. If $y=x^{1-\theta}<(m-1)^2$, the small bad primes in the upper bound now satisfy $q^2\equiv1\bmod m$. Their combined integer coefficient weight is at most

$$
  O\!\left(x\log^3(2x)2^{\omega(m)}
               (m^{-1/2}+\log(2x)/m)\right)=o(x/\log x).

$$
The primes dividing $m$ were removed from the start. The three positive prime windows along the class of 97 lose a negligible proportion on removing the root classes and divisors of $6ms_a$, exactly as before, because $x^{(1-\theta)/2}<m<s_a^2$. Thus the same contradiction between (5) and (6), now for integer sums at the quarter exponent, gives $s_a\gg m^{8+c_2}$ effectively. This establishes the all-field product bound asserted above using the actual half's disjoint prime blocks. The pointwise statements on bad primes from the single-sign case remain restricted to their original hypotheses.
