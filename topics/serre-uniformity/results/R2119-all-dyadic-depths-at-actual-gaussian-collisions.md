# Every dyadic depth at the actual Gaussian collisions

Let $p>73$, $p\equiv1\bmod8$. Use [the two-point theorem](R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions.md), [the Gaussian collision theorem](R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md) and [the quartic ray theorem](R2119-the-quartic-ray-character-of-the-actual-1728-obstruction.md). Write $C=\mathbf Q(\zeta_p)^+$, $X=X_{\mathrm{ns}}^+(p)$, $I=\mathbf Q(i)$, $H$ for the ring class field of $I$ of conductor $p$ and $H'=I(\mathbf P(E_i[p]))$ with $E_i:y^2=x^3-x$. Write $Q_D$ for the $e=(p-1)/2$ marked points of invariant 1728 stabilized by $i$, indexed by nonsquare $D\in\mathbf F_p^\times$.

Fix a rational integral divisor $D_0$ of degree one away from the cusps, available by [the CM divisor theorem](R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support.md). Use the geometric modular unit $U\in C(X)^\times$ of the two-point theorem with
$$
          \operatorname{div}U=2V c,\qquad U(D_0)=1,
$$
where $V c$ is its cuspidal representative of the unique nonzero rational two-torsion point. In particular
$$
 U(P)\in\{1,-1\}C^{\times2}\quad(P\in X(\mathbf Q)),
 \qquad U_D=U(Q_D)\in (CH)^\times.                                      \tag{1}
$$
Indeed the rational squareclasses belong to $\{1,-1,p,-p\}$ and $\sqrt p\in C$.

There is a finite set $S$ of rational primes, independent of the actual source, such that at all **integral** rational points $U(P)$ is an $S$-unit. One can take $2,p$ and the vertical support of the normalized modular unit above good primes. This follows by spreading out $X$, the map to the invariant line and $U$ and observing that an integral invariant cannot specialize to a cusp. Enlarge $S$ to contain primes supporting the $U_D$. All statements about prime sets below omit this fixed finite set. Put $A=\mathcal O_{C,S}^\times$. For $k\ge1$ define
$$
 L_k=L\big(\mu_{2^{k+1}},A^{1/2^{k-1}}\big)
$$
with $L$ any fixed finite Galois extension of $\mathbf Q$ containing $CH'$. These fields are finite and Galois by the unit theorem. For the assertion at *each* depth take $L=CH'$ or adjoin to it any prescribed finite abelian extension of $\mathbf Q$.

**Theorem (proved).** At a prime $r$ split completely in $L_k$, a necessary condition for the reduction of an integral rational point to belong to the indicated Gaussian orbit is that **some** $U_D$ be a $2^k$-th power in the residue field at each place over $r$. Use one common place at a time to read the orbit. In particular this is necessary for an actual integral source whenever $r\mid j-1728$ and either $r$ ramifies in the Cartan field or $r$ is inert there.

1. At each $k\ge1$ there is a positive-density set of primes split completely in $L_k$ at which **every** $U_D$ is a $2^{k-1}$-st power and **none** is a $2^k$-th power. This gives a new exclusion even on fixing all finite abelian splitting conditions. The case $k=1$ recovers simultaneous failure of the two quadratic signs. For $k>1$ both earlier quadratic signs are positive.
2. For any fixed $L$ as above, at most
$$
                   \min(1,e\,2^{c-k})
$$
of the primes split completely in $L_k$ can pass this necessary test, as a relative natural density, with $c$ independent of $k$. This is uniform over all integral rational sources for the fixed $p,L$. The density assertion is conditional on the indicated varying splitting fields. It makes no claim of density one among all split Gaussian primes.

## 1. Reduction and strict increase at each depth

By (1), $U(P)\in\{1,-1\}A^2$. At a prime splitting in $L_k$ it is a $2^k$-th power in the residue field. If the reduction agrees with $Q_D$, its value agrees with $U_D$ by regularity there. The Gaussian marking in the two stated actual cases is forced by the local argument in [the integral sign theorem, §4](R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre.md).

Use the reflection lifts in §2 of the Gaussian collision theorem. Take a lift $s$ stabilizing one mark, and $t$ lifting a generating rotation. Then $s^2$ fixes $H'$ and acts on the two neighboring quadratic characters by $(0,1)$ in additive notation. Its conjugate $t s^2t^{-1}$ acts by $(1,0)$. Thus
$$
                    g=s^2t s^{-2}t^{-1}
$$
fixes $H'$ and $\mathbf Q^{\mathrm{ab}}$, and negates **every** $\sqrt{U_D}$ by the Kummer description of $U$. In particular $g^{2^{k-1}}$ fixes $L_k$ in the first assertion, since $g$ fixes $A$ and all roots of unity. On each $2^k$-th root of $U_D$ the action of this power is multiplication by $-1$. Apply Chebotarev in the normal closure over $\mathbf Q$ of
$$
                         L_k(U_D^{1/2^k}:D).
$$
At a prime in this class one can choose a place with the displayed Frobenius. The power conditions hold for all $D$ there. As only membership of the reduction in the orbit is tested, a single common place suffices to exclude the prime. In fact they hold at every such place by including all $(\gamma U)(Q_D)$ in the argument.

For $g$ itself and each conjugated unit $\gamma U$, the quadratic sign is still negative on every $Q_D$. Indeed the cocycle $\gamma U/U$ is a square in $C(X)^\times$ with a cuspidal divisor and normalization on $D_0$ by the two-point theorem, so its square root at $Q_D$ lies in $CH$. Hence the same Frobenius power negates all the conjugated radicals simultaneously. This proves the assertion without any choice of place.

## 2. Nonconstant absolute values in every Gaussian orbit

We show that $U_D$ is not torsion modulo $C^\times$. It suffices to prove it for one $D$ since the $Q_D$ are transitively conjugate over $C$. Indeed $H\cap C=\mathbf Q(\sqrt p)$ by dihedrality and the genus subfield. The stabilizer in $\operatorname{Gal}(H/\mathbf Q)$ of an individual mark has order two and its nonidentity element negates $\sqrt p$. Hence the subgroup fixing $\sqrt p$ still acts transitively.

Here are details of the analytic check, to specify precisely the unit and avoid any independence assumption on elliptic units. Put $d=12/\gcd(12,p+1)$, $N=\sum_{j=0}^{e-1}\tau^j$ and use the integral presentation of [the cusp invariants theorem](R2119-the-rational-cusp-invariants-including-two-and-three.md). Use the following specific choice for the unit in §4 of the two-point theorem
$$
  2V=B\theta,\qquad B=(e-N)/(\tau-1)+2k_0 ,
$$
with the quotient taken as a polynomial and $k_0$ equal to $0$ or $d/2$. To verify the choice, $d=2$ or $6$ and $d\mid e/2$. Hence $\theta'(1)$ is integral since the coefficients $c_j$ have common fractional part of exact order $d$ and $d\mid\binom e2$. Choose $k_0$ so that $\theta'(1)/2-k_0 c_{e-1}$ is integral. Then $(e/2+k_0(\tau-1))\theta$ is in the square of the augmentation ideal by the derivative test there. Divide it by $\tau-1$ in the augmentation ideal to obtain $V$. The class is nonzero since $e/2+k_0(\tau-1)$ has augmentation $e/2$ modulo $e$, so it cannot belong to $(\tau-1)R_d+\mathbf Z N$. Doubling and using the zero augmentation of $\theta$ gives $2V=B\theta$, and $B\in R_d$ by its augmentation. Thus this indeed gives the invariant class of order two. For the normalization $U(D_0)=1$, each conjugate quotient $\gamma U/U$ has divisor twice a principal cusp divisor over $C$ and its constant can be adjusted to a square by evaluating at $D_0$. For every nonreal character $\chi$ of $\mathbf F_p^\times/\{\pm1\}$, the Fourier coefficient of the coefficient sequence of $B$ is nonzero. Indeed $e/(z-1)+2k_0\ne0$ for nonreal $z=\chi(\tau)$.

Choose the complex curve $E_i(\mathbf C)$ with lattice $\mathbf Z[i]$. Label its nonzero $p$-torsion points by vectors $(x,y)$ in the two Gaussian eigenlines, and put
$$
        \ell(x,y)=\log|g_{(x,y)}(i)|
$$
for the Siegel function of the corresponding nonzero torsion point of this lattice. The sign of a vector does not affect this real number. Fix one nonsquare $D_*$. For $b\in\mathbf F_p^\times$ write $Q_b^*=Q_{D_*b^2}$. As $t$ runs through $\mathbf F_p^\times/\{\pm1\}$ the conjugates $U_t$ of $U$ have absolute values of the form
$$
 \log|U_t(Q_b^*)|
  =c_t+\frac12\sum_{(x,y)\ne(0,0)}
  a\left(t\frac{x^2-D_* b^2y^2}{b}\right)\ell(x,y),                    \tag{2}
$$
where $a$ is the coefficient sequence of $B$ on the cyclic group, up to translation and inversion. Neither operation affects the nonvanishing just noted.

For clarity, (2) only uses the cusp-order expression defining Carlucci's $\theta$. On a component of full level $p$ with fixed Weil pairing, the lifted Siegel product at one label has one factor for each vector up to sign whose anisotropic norm belongs to that label modulo $\pm1$. Its order at a full cusp $v$ is the sum of $(p/2)B_2(\langle v,w\rangle/p)$ over these vectors $w$, with the pairing read in $[0,p-1]$. By multiplication in the quadratic algebra this is the coefficient at the product of the norm labels, up to a fixed scalar and label inversions in the indexing. More explicitly choose the first-coordinate pairing $\operatorname{Re}(vw)$ on the quadratic algebra, identifying cusp vectors with its dual. Changing $w$ to $vw$ multiplies its norm by $N(v)$ and makes the Bernoulli argument the first coordinate. This is exactly the defining coefficient of $\theta$ at the corresponding label. The full-level cover has the same cusp width $p$, since the normalizer order is prime to $p$. One can raise the Siegel products to the power $12p$ to take ordinary modular functions before comparing divisors and divide the absolute-value formula back by $12p$. Equal divisors leave only a constant. Conjugating the cusps by $\tau$ translates the labels, giving the variable $t$. In the chosen physical coordinates a form defining the marked pair $Q_b^*$ is proportional to $x^2-D_*b^2 y^2$. The determinant of this form is fixed on changing the marked basis with fixed Weil pairing, so the proportionality factor is a fixed scalar times $b^{-1}$ up to sign. The same statement holds on identifying the dual with the original space by the alternating pairing. This proves (2).

Suppose every $U_D$ were torsion modulo $C^\times$. For each fixed $t$, (2) would be constant in $b$, by transitivity over $C$. Choose a nonreal even character $\chi$ modulo $p$. Transform (2) in $t$ against $\bar\chi(t)$ and in $b$ against an even character $\rho$ different from $1,\chi,\bar\chi$. The constant and the contributions on the two coordinate axes vanish. For $xy\ne0$ substitute $v=by/x$. Apart from a nonzero constant the result is the product
$$
 \left(\sum_{v\ne0}(\rho\bar\chi)(v)\chi(1-D_*v^2)\right)
 \left(\sum_{xy\ne0}(\rho\chi)(x)(\chi\bar\rho)(y)\ell(x,y)\right).   \tag{3}
$$
The first factor is nonzero for some allowed $\rho$. Its squared absolute values sum over even $\rho$ to $(p-1)^2$ by Parseval, since the function is even and has modulus one at every nonzero $v$. Each term before squaring has modulus at most $2\sqrt p$. In fact write $\rho\bar\chi=\beta^2$ and sum using $v^2$ to obtain two Jacobi sums with the nontrivial character $\chi$, with coefficients of absolute value one. The three excluded characters cannot exhaust the total.

The second factor is nonzero for every allowed $\rho$. The character
$$
                \Xi(x,y)=(\rho\chi)(x)(\chi\bar\rho)(y)
$$
of $(\mathbf Z[i]/p)^\times$ has both components nontrivial and kills the four units, since $i$ acts on the two coordinates as $(i,-i)$ and $\rho$ is even. The Hecke ray character obtained by applying $\Xi$ to Gaussian generators is primitive of modulus $(p)$. For the nonvanishing one may use the second Kronecker limit formula at the square lattice. In detail, for the physical torsion vector $z$ it gives at $s=1$ by continuation
$$
 \sum_{0\ne w\in\mathbf Z[i]}\frac{\exp(2\pi i\operatorname{Im}(\bar w z))}{|w|^{2s}}
                     \bigg|_{s=1}=-2\pi\log|g_z(i)|.
$$
For instance write $z=x+iy$, $0<x<1$, $w=m+in$. The $m=0$ term gives $2\pi^2 B_2(x)$. Poisson summation over $n$ at each $m\ne0$ gives
$$
      \frac{\pi e^{2\pi i m y}}{|m|}\sum_{j\in\mathbf Z}e^{-2\pi |m||j+x|}.
$$
These terms sum to the logarithms of the remaining factors of the Siegel product by the logarithmic series. Passage to $s=1$ follows by exponential decay for $s$ near one: after scaling the real variable by $|m|$, shift the Fourier contour for $(1+u^2)^{-s}$ by half a unit towards decay. When $x=0$ and $y\ne0\bmod1$, one can rotate by $i$ first, using invariance of the absolute value under the square-lattice rotation, or take the $j=0$ series by Dirichlet convergence. This proves the displayed identity.

The notation has $z$ in $p^{-1}\mathbf Z[i]/\mathbf Z[i]$. The additive pairing reduces to a perfect alternating pairing modulo $p$. Its Fourier transform of $\Xi$ on the units, extended by zero, is a nonzero constant times the conjugate character with interchanged coordinates, vanishing on both axes. This follows by taking the two ordinary nonzero Gauss sums separately. Thus summing the preceding display against $\Xi$ gives a nonzero constant times the value at $s=1$ of the associated nontrivial finite order Hecke $L$-function. This is nonzero by the classical nonvanishing theorem, or by the simple pole of the Dedekind zeta function of the ray class field together with the factorization into Hecke $L$-functions. This proves the claim. In particular (3) contradicts constancy.

## 3. Uniformity in the depth

Write $L_\infty=\bigcup_k L_k$ and $L_{\rm cyc}=L(\mu_{2^\infty})$. For $u=U_D$ choose $\sigma\in G_C$ such that $\sigma^{-1}u/u$ is not a root of unity. This is possible by §2, since otherwise a fixed power would be in $C$. For a nontorsion $v\in L^\times$, the dyadic Kummer character of $v$ on $G_{L_{\rm cyc}}$ has nonzero image. Indeed if the cocycle vanished there, it would descend to the abelian cyclotomic group over $L$. Commuting with one element of cyclotomic value different from one kills its cohomology class by a nonzero dyadic scalar. Some power of $v$ would then be divisible by every power of two in $L^\times$, impossible by valuations and the unit theorem.

Choose $g\in G_{L_{\rm cyc}}$ detecting $\sigma^{-1}u/u$ and denote by $\chi_2$ the dyadic cyclotomic character. On Kummer characters of elements of $L^\times$ the element
$$
               h=\sigma g\sigma^{-1}g^{-\chi_2(\sigma)}
$$
acts by $\chi_2(\sigma)$ times the difference of the characters evaluated at $g$ on the conjugate element and the original element. Here the dyadic power is read in the abelian pro-two image of the Kummer characters, or one takes a converging subnet of integral powers with the indicated dyadic limit. This kills all characters of $A$ since $\sigma$ fixes $C$. It detects $u$. Consequently on $G_{L_\infty}$ the character of each $U_D$ has open image in $\mathbf Z_2(1)$. Choose $c$ such that each image has index at most $2^c$.

For a fixed place of $L_k$, in the finite extension adjoining the $2^k$-th roots of the $U_D$ the fraction of automorphisms trivial on a specific root is at most $2^{c-k}$. The union over $D$ has fraction at most $e2^{c-k}$. To use this for rational prime density one may take the normal closure, count *all* places over split rational primes and apply Chebotarev over $L_k$. Degree greater than one primes there have density zero. In a Galois extension each degree-one prime lies over a completely split unramified rational prime, with the same number of places above each. An actual collision passes the necessary condition at **every** place, so its upper relative density is at most the indicated fraction. Equivalently define the test to require some $D$ at each place, allowing $D$ to vary. That test is conjugation invariant, has a natural relative density by Chebotarev and obeys the same bound.
