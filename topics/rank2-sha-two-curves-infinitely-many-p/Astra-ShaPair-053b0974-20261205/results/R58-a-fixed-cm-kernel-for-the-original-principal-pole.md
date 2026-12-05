# R58. A fixed CM kernel giving the original principal pole at every ordinary study prime

**Status.** Proved intermediate identity. The original rows and measure normalization are those of [R43](R43-supplement-the-original-integral-sigma-measures-and-signed-moments.md) and [R45](R45-original-annular-measures-and-integral-entire-dilation-primitives.md). The [fixed formal-group comparison](R58-one-fixed-formal-group-and-all-ordinary-denominator-primes.md) and its [invariant-derivative supplement](R58-supplement-the-original-invariant-derivative-with-exact-support.md) below pay the multiple-period and full-Euler issues noted here. None asserts infinite success support.


Take $E:y^2=x^3-x$, its invariant additive parameter $z$, $t=-x/y$, and the lattice $\Lambda=\beta\mathbf Z[i]$. Let $T_0=(0,0)$ and fix the lift $\tau=\beta/(1-i)$ of $T_0$. Put
$$
 R=1/t=-\wp'/(2\wp),\qquad h(z)=R(z)-1/z,\qquad
       v_n=h^{(n-1)}(0)\quad(n\ge2).                                  \tag{1}
$$
The only nonzero $v_n$ can occur for $4\mid n$, by $R(iz)=i^{-1}R(z)$. They are rational. The following construction gives a single fixed sequence and its original ordinary local multipliers. It does not require a finite set of bases generating the tame units at almost every prime.

At a good split $p=\pi\bar\pi$, use the embedding at $\bar\pi$; thus $\bar\pi$ is the connected isogeny and $\pi$ a local unit. Choose the same Igusa frame $\iota$ as for the original signed function $P_d$, and write $\iota^*\omega=\Omega\,d\log(1+T)$. In the total quotient algebra of bounded measures on $\mathbf Z_p^\times$ there is a canonical pseudomeasure $Z_{E,p}$ with interpolation for $n\ge2$
$$
  \int x^n\,dZ_{E,p}(x)
     =\Omega^{n-1}(1-\bar\pi^{n-1}/\pi)\,v_n.                         \tag{2}
$$
Its only possible pole is the principal augmentation point and there it is exactly a unit divided by the principal parameter. On nonprincipal tame components it is a bounded measure; some of those components can be zero.

Indeed for every positive $p$-unit integer $b$ form the bounded integral additive measure $\mu_b$ with Amice transform $R(\iota(T))-bR([b]\iota(T))$. In native $t$, $[b]t=bt+\cdots$ with integral coefficients, so the entire principal part cancels integrally at the origin. For every odd Gaussian $\gamma$, the exact identity of rational functions
$$
                 \sum_{S\in E[\gamma]}R(P+S)=\gamma R([\gamma]P)
$$
follows from the residues $+1,-1$ of $R\,dz$ at $O,T_0$, since $\gamma T_0=T_0$; both sides are odd and so the possible constant is zero. For $b$ a $p$-unit the same computation after $[b]$ permutes $E[\bar\pi]$. The $p$-nonunit restriction of $\mu_b$ has Amice transform obtained by averaging its translates by the $p$-th roots of unity in the multiplicative formal group. In the native frame these are the complete $E[\bar\pi]$ translates. Thus the transform is $\pi^{-1}(R([\bar\pi]P)-bR([b\bar\pi]P))$. Define $m_b=x^{-1}\mu_b|_{\mathbf Z_p^\times}$; then
$$
       \int x^n\,dm_b=(1-b^n)\Omega^{n-1}(1-\bar\pi^{n-1}/\pi)v_n .
                                                                       \tag{3}
$$
The commutativity of the rational smoothings gives $(1-[c])m_b=(1-[b])m_c$ for integer $p$-units $b,c$; the $x^{-1}$ twist absorbs the prefactor $b$ in the additive smoothing. Pick an integer $g$ primitive modulo $p^2$ and put $Z_{E,p}=m_g/(1-[g])$. Its independence of $g$ and (2) follow. On the nonprincipal tame branches the denominator is a unit, and it is a parameter times a unit on the principal one.

For the unit numerator on the principal branch no universal congruence theorem is needed. Write $z_E(t)/t=1+\sum_{j>0}c_jt^j/(j+1)$, $c_{4j}=(-1)^j\binom{2j}{j}$, by $z'_E(t)=(1+4t^4)^{-1/2}$. Lagrange inversion gives
$$
 [z^{n-1}]1/t_E(z)=-{1\over n-1}[t^n](t/z_E(t))^{n-1}.
$$
For $n=p-1$ the only coefficient on the right with a $p$ in its denominator comes linearly from $c_{p-1}/p$. Hence $p v_{p-1}\equiv(p-2)!\,c_{p-1}\not\equiv0\bmod p$ for split $p$. As $v_p(1-g^{p-1})=1$ and all remaining factors in (3) are units, the $(p-1)$-st moment of $m_g$ is a unit. On the units $x^{p-1}\equiv1\bmod p$; this is its actual principal augmentation modulo $p$. The same argument now yields for every $n\ge2$
$$
 v_p(v_n)=-1-v_p(n)\quad\text{if }p-1\mid n;\qquad
                      v_p(v_n)\ge0\quad\text{otherwise}.              \tag{4}
$$
Thus for nonzero $v_n$ the entire good ordinary denominator is exactly the pivot $w_n$ of R52. The meromorphic formula realizes the simultaneous principal pole as a full measure identity, in addition to (4).

On the true signed original unit measure of R43/R45, multiplication by $Z_{E,p}$ is unconditionally bounded: the real principal component has augmentation zero. Its new principal augmentation is the original $M'_{d,p}(0)$ times a unit, in the same choice of principal parameter. Multiplication by $Z_{E,p}^2$ is bounded exactly when $M'_{d,p}(0)=0$. This uses only the simple pole above and the original signed principal branch; no extra zero on any nonprincipal branch is assumed. The argument also applies branchwise after both axes in R50 to the **corrected** full double image, with powers matching the individual axes. One must still respect the distinction between a sum image and a product image on the original bivariate class.

Concretely put $W_{d,n}=P_{d,n}v_n$ for $4\mid n>0$, with $P_{d,n}=P_d^{(n)}(0)$ in its original fixed normalization. At every good ordinary place $W_{d,n}$ is integral. For $p-1\mid n$, $M'=0$ implies $v_p(W_{d,n})\ge1+v_p(n)$; when $0\ne M'$ has valuation $a$, $v_p(W_{d,n})=a$ as soon as $1+v_p(n)>a$. Indeed the true signed principal series evaluated at $(1+p)^n-1$ has initial term $M'((1+p)^n-1)$, and all higher terms are bounded. Its moment differs from $P_{d,n}$ by the native period and the genuine signed annulus Euler, both units in these positive weights. Combining this with (4) proves the stated valuations. The ordinary raw measure of $W$ as a Mellin product includes **two** Igusa periods: its $n$-th value has factor $\Omega^{2n-1}$, the Euler in (2), and the original signed annulus Euler of R45. Multiplying a coefficient by a $p$-adic unit does not prove that an entire global Amice transform can be rescaled by that unit to the $n$-th power. For an invariant Hankel minor the displayed powers of $\Omega$ do separate into row and column units. The two Euler factors still need to be retained at the required precision.

The all-place height has a genuine inert credit. At an odd inert $p$ take $v_p(\varrho)=1/(p^2-1)$. Indeed the exact reduction $[\!-p](t)\equiv t^{p^2}\bmod p$ gives $[\!-p](\varrho t)/\varrho\in p\mathcal O[[t]]$: all coefficients other than the degree $p^2$ one were divisible by $p$, and that coefficient acquires $\varrho^{p^2-1}$. If this scaled series is $f$, its linear coefficient is $-p$, and the iterates $f^{\circ j}/(-p)^j$ have integral coefficients and converge coefficientwise to its normalized logarithm (each nonlinear contribution acquires an additional factor tending to zero). This proves integral scaled logarithm $z_E(\varrho t)/\varrho$ and inverse $t_E(\varrho z)/\varrho$. Therefore $\varrho h(\varrho z)=\varrho/t_E(\varrho z)-1/z$ is integral, since the reciprocal of the corresponding tangent-one unit power series is integral. In particular
$$
 v_p(v_n)\ge v_p((n-1)!)-{n\over p^2-1},\qquad
 \sum_{p\ {\rm inert,\ good}}v_p(v_n)\log p
                 \ge \log((n-1)!_-)-O(n) \quad(v_n\ne0).              \tag{5}
$$
The error follows from the convergent sum of $\log p/(p^2-1)$; omitting any fixed prime changes the factorial budget by $O(n)$. In fact $v_n$ is integral at every inert $p$ for $4\mid n$: if $n<p^2-1$ this follows by integer valuation from (5); beyond that range $v_p((n-1)!)\ge n/(p^2-1)$, using $\lfloor(n-1)/p\rfloor$, for $p\ge3,\ n\ge p^2-1$. Possible fixed primes can in any case be omitted.

For $4\mid n\ge4$ the partial fractions of the odd elliptic $R$ give the exact formula
$$
      v_n=(n-1)!\big((1-i)^n-2\big)
                          \sum_{\omega\in\Lambda\setminus0}\omega^{-n}.
                                                                       \tag{6}
$$
Indeed the two full cosets of poles are $\Lambda,\tau+\Lambda$, with opposite residues. Their union is $(1-i)^{-1}\Lambda$; the derivative of order $n-1$ is insensitive to the linear and constant terms of a regularized partial fraction. Equivalently the series of translated principal parts differentiated $n-1$ times converges normally, differs from the derivative of $R$ by a constant, and differentiating the convergent regularized zeta representation fixes that constant. The four nearest charged nonzero poles of $h$ are the rotations of $\tau$. Their contributions to $[z^{n-1}]h$ reinforce on multiples of four; all later poles have strictly larger modulus. Thus
$\log|v_n|=\log((n-1)!)-n\log|\tau|+\log4+o(1)$. In (6) the ordinary square-lattice sum is also $4\beta^{-n}$ times the convergent Euler product of the Gaussian weight-$n$ character of ideals, since the class group is trivial and $4\mid n$. In particular it is nonzero.

One factor in (1) has archimedean factorial growth, of which a half-factorial is paid on the same number by (5). Comparing the surviving half-factorial to the order-two entire bound for the original $P_d$ reaches a critical one-factor budget after division by the usual Taylor factorial. Taking two factors incurs another half-factorial in this budget. Additional divisibility of actual numerators is not ruled out by these upper estimates. Replacing $v_n$ by $v_n/(n-1)!_-$ inside (2) is not part of the measure identity. Likewise the exact common denominator of $P_{d,n}v_n^2$ at the good ordinary primes coincides with that of $P_{d,n}/w_n^2$, because of (4); the full local multiplier removes extraneous tame poles, not the remaining cross-prime nonvanishing problem.
