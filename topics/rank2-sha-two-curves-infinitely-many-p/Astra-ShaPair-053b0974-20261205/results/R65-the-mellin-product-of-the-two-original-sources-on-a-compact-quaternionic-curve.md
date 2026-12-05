# The Mellin product of the two original sources on a compact quaternionic curve

Write $d=137,e=219,D=de=30003$. Use exactly the signed Jacobi sections $P_d,P_e$ and the common $E_1$-differential $dz=dx/(2y)$ of R43. With $P_{j,n}=\partial_z^nP_j(0)$, define a fixed rational germ
$$
 H(u)=\sum_{n\ge1}\frac{P_{d,n}P_{e,n}}{n!}u^n,\qquad
 R=\frac{\beta^2}{\pi_{\mathbb R}\sqrt D}.
 \tag{1}
$$
Here $\beta$ is the positive primitive real period. Both input sequences have support on $4\mid n$; the coefficient of $u^4$ is $-32640\cdot23040/4!$. The entirety and ranks of the separate sections do not by themselves control the size of their product at common indices.

## 1. The full integral measure

At every sufficiently large Gaussian split study prime use the same R43 Igusa frame $\Omega=\Omega_p\in W^\times$ and the bounded measures $\mu_j$ on the additive underlying set $\mathbf Z_p$, with moments $\Omega^nP_{j,n}$. Push $\mu_d\otimes\mu_e$ forward by multiplication of the two coordinates; call the result $\nu$. For $\Xi_2(t)=\exp(L_2(t)/\Omega^2)-1$, the actual integral formal isomorphism of R58, one has
$$
 H(L_2(t))=\widehat\nu(\Xi_2(t)),\qquad
 M_{\nu,\chi}(T)=M_{d,\chi}(T)M_{e,\chi}(T).                     \tag{2}
$$
Indeed the $n$-th moment of $\nu$ is $\Omega^{2n} P_{d,n}P_{e,n}$. In the unit Mellin integral insert the tame character $\chi$ and $(1+T)^{\ell(x)}$, $\ell(x)=\log_p\langle x\rangle/\log_p(1+p)$. The product is a unit exactly when both factors are units, and this integrand is multiplicative. Thus the principal order is the *sum* of the two original orders, and the genuine quadratic coefficient is $M'_d(0)M'_e(0)$. An order at most three in this product proves the requested finiteness for at least one row at that prime, by R43 and the established usual-Selmer comparison. If both usual primary groups are infinite this same product belongs to $T^4W[[T]]$. This argument gives its full power series, not just the first few matching moments.

In the R45 annular convention set $\delta=\pi/\bar\pi$ for the ratio of the connected generator to the unit generator and $a_j=\epsilon_j/\bar\pi$ with $\epsilon_j=\chi_j(p)$; thus $v_p(\delta)=1,\ v_p(a_j)=0$. Interchange the names of $\pi,\bar\pi$ together if using the opposite embedding. The actual restriction to $p^h\mathbf Z_p^\times$ is
$$
  \nu\big|_{p^h\mathbf Z_p^\times}
    =\Big(\sum_{i=0}^h a_d^i a_e^{h-i}\Big)\,[\delta^h]_*\,\nu^\times .
 \tag{3}
$$
This follows by the $h+1$ ordered decompositions of the product of the two original annuli; no new Euler sign or averaging occurs. Formula (2), including its zero constant term, independently retains any contribution at zero.

## 2. A Schwarz disk in Siegel space with its exact marking

In R61's real-period coordinates the two genuine Fourier combs are
$$
 e^{-\pi_{\mathbb R} j z^2/(2\beta^2)}P_j(z)
    =\sum_{l\in\mathbf Z+\eta_j} C_{j,l}\,
               e^{-\pi_{\mathbb R}l^2/j+2\pi_{\mathbb R}ilz/\beta},
 \qquad C_{j,l+j}=\chi_j^{\rm per}(i)^{-1} C_{j,l}.
$$
Here $\eta_d=0,\eta_e=1/2$, and $\chi_d^{\rm per}(i)=1,\ \chi_e^{\rm per}(i)=-1$ are the fixed *period* signs, unrelated to the varying Euler signs in (3). These are the sections cut from all the signed old letters in R43, including the inert place 3 and the two dyadic characters. No coefficient is replaced by an unmarked Gaussian. Set $A=\operatorname{diag}(1/d,1/e)$, $M=\left(\begin{smallmatrix}0&e\\d&0\end{smallmatrix}\right)$, $t=\pi_{\mathbb R}u/\beta^2$, $w=\sqrt D\,t=u/R$. The exact Mehler identity is
$$
 H(u)=\frac{\Theta(Z(t))}{\sqrt{1-Dt^2}},\quad
 Z(t)=i(I+tM)(I-tM)^{-1}A
     =\frac{i}{1-Dt^2}
       \begin{pmatrix}(1+Dt^2)/d&2t\\2t&(1+Dt^2)/e\end{pmatrix},
 \tag{4}
$$
where $\Theta(Z)=\sum_{l,m}C_{d,l}C_{e,m}
 e^{\pi_{\mathbb R} i(l,m)Z(l,m)^t}$, with the indicated integral and half-integral indices. To check constants, apply $\exp(u\partial_z\partial_v)$ at zero to the product of the two power series. On an exponential with quadratic matrix $B=\pi_{\mathbb R}\operatorname{diag}(d,e)/\beta^2$ and linear coefficient $b=2\pi_{\mathbb R}i(l,m)^t/\beta$, the answer is
$\det(1-SB)^{-1/2}\exp(b^t(1-SB)^{-1}Sb/2)$, $S=\left(\begin{smallmatrix}0&u\\u&0\end{smallmatrix}\right)$. This follows by substituting a quadratic Gaussian into the heat equation or by expansion about $u=0$. Combining with the two original Fourier decays yields (4). Normal convergence holds locally for $|w|<1$: after scaling by $A^{1/2}$ the two period eigenparameters are
$$
             \tau=i(1+w)/(1-w),\qquad \tau'=i(1-w)/(1+w)=-1/\tau .
$$
Both lie in the upper half-plane. The identity first follows near zero and then throughout that disk.

For precision, put $F=\mathbf Q(\sqrt D)$, $\rho(\sqrt D)=M$, and denote the nontrivial automorphism of $F$ by a prime. Because $\rho(a)A=A\rho(a)^t$, the rational symplectic action of $\mathrm{SL}_2(F)$ on the Hilbert period subspace is
$$
 \begin{pmatrix}a&b\\ c&h\end{pmatrix}\longmapsto
 \begin{pmatrix}\rho(a)&\rho(b)A\\ A^{-1}\rho(c)&A^{-1}\rho(h)A\end{pmatrix}.
$$
On $Z=\rho_{\mathbb R}(\tau,\tau')A$ this is the two usual fractional transformations. The relation $\tau'=-1/\tau$ is preserved by the norm-one units of
$$
 B=\left\{\begin{pmatrix}a&b\\-b'&a'\end{pmatrix}:a,b\in F\right\}
       \simeq(D,-1)_{\mathbf Q}.
$$
In fact the second real action is the first conjugated by $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. At an odd place $\ell\mid D$ with $\ell\equiv3\bmod4$, the unramified quadratic extension $\mathbf Q_\ell(i)$ has norm group of even valuation. This makes 3 ramify in $B$. At 73 and 137 the Gaussian quadratic algebra is already split, so $B$ is split there. All other odd places split as well: where the Gaussian algebra is a field it is unramified and the parameter $D$ is a unit. It is split at infinity. At 2 it is ramified, either by reciprocity or since the odd norm units of $\mathbf Q_2(i)$ are $1\bmod4$, whereas $D\equiv3\bmod4$. Hence $B$ is indefinite division of discriminant 6.

Here the level can be increased by a fixed amount. The two periodic vectors in (4) give a finite linear combination of genus-two theta constants with rational characteristics after a fixed rational rescaling of their lattices. On a sufficiently deep principal symplectic congruence group these transform by a *common* determinant square root and a unitary multiplier. One way to see the common multiplier is to keep all coset indicators in one finite discriminant module. Translations and modulations give its finite Schrödinger representation. A sufficiently deep congruence kernel fixes these operators, including their central phases; by the diagonal-modulation and transitive-translation basis its commuting operators are scalar. The theta transformation uses the Fourier generator (ordinary Gaussian Poisson summation) and the integral linear and symmetric-unipotent generators; their finite operators are unitary after the usual square-root normalization. Rational rescaling and half-lattice shifts only increase the common denominator. This establishes the transformation of the *whole* $\Theta$, regardless of possible common complex normalizations of the two Fourier vectors.

Choose an order in $B$ and take a sufficiently deep subgroup $\Gamma$ of its norm-one group so that the preceding common congruence condition holds. Its quotient of the upper half-plane is compact. For an elementary compactness check identify $B_{\mathbb R}=M_2(\mathbf R)$ and write $\mathcal O$ for the order. For any $g\in\mathrm{SL}_2(\mathbf R)$, Minkowski gives a nonzero bounded vector $xg$ of the constant-covolume lattice $\mathcal O g$. Its determinant $\operatorname{nrd}x$ is a nonzero integer of bounded absolute value because $B$ is division. The right ideals $x\mathcal O\subset\mathcal O$ then have bounded index $(\operatorname{nrd}x)^2$, hence range over a finite list. Choosing representatives also for the sign of that norm gives $x=x_0 v$ with $v\in\mathcal O^1$. Thus $vg$ ranges over a compact set since $x_0^{-1}$ comes from a finite list. Finite index preserves compactness.

Write $f(\tau)=\tau^{-1/2}\Theta(Z(\tau,-1/\tau))$, using a holomorphic root on the upper half-plane. On our subgroup, the determinant of the automorphy factor on the diagonal is $(c\tau+h)(a\tau+b)/\tau$. The square root from the reframing therefore makes $f$ an actual holomorphic weight-one form, with unitary multiplier, on the compact quaternionic curve. Equation (4) becomes
$$
        H(Rw)=i^{1/2}(1-w)^{-1} f\!\left(i(1+w)/(1-w)\right).
 \tag{5}
$$
This identifies the holomorphic section on a fixed congruence cover; no integral comparison between an arithmetic model of this curve at inert $p$ and the $L_2$ coordinate is being used.

## 3. The archimedean mean on these same paired coefficients

The continuous nonnegative function $V(\tau)=\Im(\tau)|f(\tau)|^2$ descends to the compact quotient and has positive area mean $C$, because (1) is nonzero. Its pullback is $(1-|w|^2)|H(Rw)|^2$. Hyperbolic circle means about $i$ tend to $C$ as the radius tends to infinity. For completeness, for a positive Laplace eigenvalue $\lambda$ the normalized spherical multiplier at distance $s$ is the regular radial solution of $y''+\coth(s)y'+\lambda y=0,\ y(0)=1,\ y'(0)=0$. It tends to zero: the limiting first-order matrix has both eigenvalues of strictly negative real part, and the perturbation is $O(e^{-2s})$, so variation of constants and Gronwall give exponential decay (allow a smaller exponent at a repeated root). Average the angular Laplace equation to obtain this ODE. The compact spectral theorem yields this limit first for finite eigenfunction sums, and then for the smooth $V$ by uniform approximation by spectral truncations, for instance by Sobolev embedding. One may pass to a torsion-free subgroup of finite index throughout.

Consequently, with $h_n=P_{d,n}P_{e,n}/n!$, Parseval gives
$$
       (1-r^2)\sum_{n\ge0}|h_nR^n|^2 r^{2n}\longrightarrow C>0,
       \qquad
       \sum_{n\le X}|h_nR^n|^2\sim CX.                              \tag{6}
$$
The elementary positive Tauberian implication can be checked by considering $X^{-1}\sum_n |h_nR^n|^2\delta_{n/X}$. Its Laplace integrals at each $s>0$ tend to $C/s$. Multiplication by $e^{-x}$ and the change of variable $y=e^{-x}$ turn these into convergence of all nonnegative integer moments of finite measures on $[0,1]$ toward $C\,dy$. Polynomial approximation gives weak convergence; then integrate $1/y$ over $[e^{-1},1]$, whose endpoints have zero limiting mass. This proves the asserted equivalent. Thus every fixed proportional long window has a positive exact main term for the same two rows, without selecting distinct maximizing indices. The whole boundary $|u|=R$ is natural: cocompactness puts an orbit of any point with nonzero Petersson norm within bounded hyperbolic distance of every radius tending to each chosen boundary point (use a bounded fundamental domain). Along such an orbit approaching that point, (5) is unbounded.

## 4. Finite-place radii and a positive-radius primitive retaining all tame branches

For every sufficiently large good split $p$, the additive $u$-radius of $H$ is $p^{-1/(p-1)}$, whereas $H(L_2(t))$ is integral by (2). Indeed $P_{j,n}$ are integral. For $n_k=4+(p-1)p^k$, the full additive moments tend to the fourth unit moment
$\Omega^4P_{j,4}(1-a_j\delta^4)$, a unit for both $j$ outside the fixed exceptions. The annular correction follows from the original $\mu_j|_{p\mathbf Z_p}=a_j[\delta]_*\mu_j$, and the limit from boundedness. Thus the limsup giving the radius is attained for both sections on the same subsequence.

For every sufficiently large good inert $p$, both the $u$-radius and the native $L_2(t)$-radius in (1) are exactly
$$
                         p^{-1/(p+1)}.                              \tag{7}
$$
Here the simultaneous upper bound needs proof. Use the genuine lemma in R45, “The exact ordinary radius jump and the common inert radius”, §Inert primes. Put $\lambda=p/(p^2-1)$, $s=1/\sqrt{\wp(z)}=z+O(z^5)$, and let $b$ be the coefficient of $s^{p+1}$ in $\log U(z(s))$. Then $v_p(b)=-1$. For $j=d,e$ the result and its proof factor
$$
 P_j(z)=z^4 A_j(z)\exp(jb z^{p+1}),\qquad A_j(0)\in\mathcal O_p^\times ,
 \tag{8}
$$
where $A_j$ and its inverse converge on a disk strictly larger than $p^{-\lambda}$. In detail, the logarithmic part other than $bs^{p+1}$ exponentiates there, the old polynomial divided by $s^4$ and its inverse are integral, and $s(z)$ is an analytic isometry on a larger disk. The exponent correction $jb(s(z)^{p+1}-z^{p+1})$ also exponentiates on a slightly larger disk: on $|z|\le p^{-\lambda}$ the ratio $s(z)/z-1$ has norm strictly less than one by the contraction in the cited proof, whereas the Gauss norm of $bz^{p+1}$ is $p^{-1/(p-1)}$. The strict margin persists after a small increase of radius.

Write $A_j(z)=\sum a_{j,t}z^t$. Set $k=p^v$ and $n=4+(p+1)k$. Normalize $[z^n]P_j$ by $(jb)^k/k!$. The answer is
$$
 a_{j,0}+\sum_{\ell=1}^k a_{j,(p+1)\ell}(jb)^{-\ell}\,
                      \ell!\binom{p^v}{\ell}
                     = a_{j,0}+O_p(p^v).                            \tag{9}
$$
Indeed $v_p\binom{p^v}{\ell}=v-v_p(\ell)$ for $1\le\ell\le p^v$. By the larger radius in (8),
$v_p(a_{j,(p+1)\ell})\ge-(p+1)(\lambda-\eta)\ell-O_p(1)$
for some $\eta>0$. The terms $\ell+v_p(\ell!)$ contributed by $(jb)^{-\ell}\ell!$ have leading slope $1+1/(p-1)=(p+1)\lambda$. The linear margin absorbs the digit-sum and $v_p(\ell)$ costs uniformly. This proves (9); the error means an element of $p^{v-C_p}\mathcal O_p$ with $C_p$ independent of $v$. The leading coefficient is a unit, so for both original rows and every large $v$
$$
        v_p(P_{j,n}/n!)=-k-v_p(k!).
$$
Now $[u^n]H=n![z^n]P_d[z^n]P_e$ (the last expression is the product of the two indicated coefficients times $n!$). The individual radii in (8) give upper bound $2\lambda-1/(p-1)=1/(p+1)$ for the limsup of the negative coefficient valuation per index. The common indices (9) attain it. R58 gives integrality of $L_2$ and its inverse at these inert primes; they preserve disks of radii below one. This proves (7).

For the same rational object one can form genuine difference primitives with *positive complex radius*. For a fixed integer $b>1$, $a\ge1$, put
$$
 H_{b,a}(u)=\sum_{n\ge1}
       \frac{P_{d,n}P_{e,n}u^n}{n!(b^n-1)^a}
   =\sum_{k\ge a}\binom{k-1}{a-1}H(u/b^k).                        \tag{10}
$$
Its complex radius is exactly $b^aR$, with a natural boundary there: the $k=a$ term has that boundary and the entire remaining sum converges normally up to the next radius on compact subdisks. Its additive radii at split and inert primes, and its native radius at inert primes, equal those just proved for $H$, since $v_p(b^n-1)=O_{p,b}(\log(2n))$ (zero if $p\mid b$).

At large split $p$ with $\langle b,i\rangle$ topologically generating $\mathbf Z_p^\times$, let $h=\operatorname{ord}_T(M_dM_e)$, finite by the original nonzero principal lines. Then the native primitive $H_{b,a}(L_2(t))$ is integral for $a\le h$, and for $a>h$ has exact radius $p^{-1/(p-1)}$. Here are details to retain the full unit shell. On primitive units, division by the $a$-th dilation difference amounts in each tame component to division by $(\chi(b)(1+T)^{\ell(b)}-1)^a$, with a simultaneous inversion of $\chi$ if the opposite idempotent convention is used. All components with $\chi(i)\ne1$ vanish by the separate rotation invariance of the original measures. For $\chi(i)=1,\chi\ne1$, the generator assumption makes $\chi(b)-1$ a unit. In the trivial component the denominator is $T^a$ times a unit. Thus for $a\le h$ the divided primitive measure is bounded on the units. Restore its annuli by (3); they are uniformly bounded. To avoid any tacit use of countable additivity for a $p$-adic measure, integrate a continuous $g$ over the $h'$-th annulus using $g(x)-g(0)$, and sum for $h'\ge0$; the terms tend to zero uniformly and the resulting total mass is zero. The dilation difference to power $a$ has exactly the original restrictions and zero total mass, hence it is $\nu$ on all continuous functions. The additive moments of the constructed measure give exactly (10) under $\Xi_2$, since its constant is zero.

For $a=h$ the divided unit mass is nonzero. If the next primitive had a larger native radius than $p^{-1/(p-1)}$, its single dilation difference evaluated at the $p$-th roots in the multiplicative coordinate would sum to zero by permutation. The preceding primitive there sums instead to $p$ times its measure on $p\mathbf Z_p$, the negative of $p$ times its nonzero unit mass. This proves the upper bound; higher $a$ reduce to this case by applying the integral dilation. The lower bound follows from the additive radius in (10), the integral $\Xi_2$ and the isometry of the logarithm below this radius.

In particular the fourth primitive in (10) is genuinely native-integral at eligible split primes when *both* usual primary groups are infinite. At split primes where the generating condition fails one must retain all the displayed tame denominators, including any additional zeros of $(1+T)^{\ell(b)}-1$. Nor is (10) asserted to descend as an algebraic section of the compact curve. At inert primes the radius loss (7) remains, and primes dividing the various $b^n-1$ cannot be discarded in a global height argument. No horizontal nonvanishing is inferred from compactness or the positive archimedean mean.

Sources internal to this calculation are R43 (complete signed sections and ordinary measures), R45 (all annuli and inert logarithmic expansion), R58 (the $L_2$ integral formal group coordinates), and R61 (the two period multipliers and their genuine Fourier combs). The quaternionic compactness criterion is also recorded by Bayer–Blanco-Chacón, *Quadratic modular symbols on Shimura curves*, J. Théor. Nombres Bordeaux 25 (2013), §1.2, Theorem 1.2, https://numdam.org/item/10.5802/jtnb.835.pdf .


A final distinction matters for later use. The integer dilation $u\mapsto bu$ in (10), with real $b>1$, is a well-defined operation on this rational germ, but is not asserted to be a branch of a Hecke correspondence on the compact curve. In fact, after taking a torsion-free finite level, a prime-to-level Hecke correspondence is finite étale in both projections. Its lifted branch is a real Möbius map of the upper half-plane. If it fixes the CM centre, its Schwarz-disk multiplier has complex absolute value one. Thus a genuine centre-preserving Hecke branch cannot supply the factor $b^a$ enlarging the radius in (10). Any subsequent global argument must retain this distinction and the nonprincipal finite-place denominators.
