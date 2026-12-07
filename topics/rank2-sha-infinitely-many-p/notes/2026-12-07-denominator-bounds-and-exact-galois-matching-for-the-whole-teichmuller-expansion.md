# Fixed denominators and Galois matching for the whole Teichmüller expansion

Date: 2026-12-07 (Asia/Taipei). The coefficients of a cylinderwise Taylor expansion of the original logarithmic moment have uniform denominators and square-root-factorial growth at infinity. The places where the Taylor centers match can be counted exactly. On the fixed-generator sieve set, one specific conjugate of the first coefficient is a unit.

## The expansion of the original measure

Use $E:y^2=x^3+17$, $K=\mathbf Q(\sqrt{-3})$ and the actual degree-34 section $S=-\prod_{c\in C}\sigma(cz)/84$ of the [whole orbit formula](2026-12-07-the-original-whole-derivative-as-one-etale-orbit-of-logarithms-and-higher-moments.md). Take split good $p>7$, $p\ne13$, with $\pi b=p$, $v_\pi(\pi)=1$, $d=p-1$, $\kappa=\pi/b$, $L=K(E[b])$. Write $a=b\bmod\pi\in\mathbf F_p^\times$, $f=\operatorname{ord}(a)$. Fix the ordinary embedding into the unramified completion at $\pi$ and denote the multiplicative Teichmüller lift by brackets. For each nonzero $Q\in E[b]$ set
$$
 \rho_Q=[\overline{\pi Z(Q)}],\qquad
 E_k=\sum_{Q\ne O}\rho_Q^{-k}S[Q]^{(k)}(0),\qquad
 B_r=\sum_{k=0}^r {r\choose k}(-1)^{r-k}\pi^k E_k .
$$
Here the translated section, including its phase, is the one in the whole orbit formula, $M(Q)=S[Q](0)$ and $Z(Q)=S[Q]'(0)/M(Q)$. In particular $E_0=B_0=0$.

For the character $i$ on the connected kernel, the corresponding étale point $Q_i$ depends additively on $i$ by the alternating character pairing and the map $\lambda\mapsto\kappa\lambda\bmod\Lambda$ in the proof of that formula. Its cylinder has mass $M(Q_i)/b$, and its $k$th moment is $b^{-1}(\Omega\kappa)^k S[Q_i]^{(k)}(0)$. The mean $\Omega\kappa Z(Q_i)$ reduces to $i$. Consequently $\rho_{iQ}=[i]\rho_Q$, and $c_i=\Omega\rho_{Q_i}/b$ reduces to $i$. Arithmetic Frobenius on the étale kernel sends $Q$ to $aQ$ by the ordinary CM action (at $\pi$, the Frobenius endomorphism is $\pi$, and $\pi\equiv a\bmod b$ under the canonical rational residue identification). Thus $\rho_Q^d=[a]$. The tags generate $\mu_{df}$: they include all ratios in $\mu_d$, and their image modulo $\mu_d$ has order $f$. They can be viewed as algebraic roots of unity using the chosen place.

The binomial theorem now gives the algebraic coefficients of the true measure:
$$
 B_r=b\sum_{i\ne0}\int_{i+p\mathbf Z_p}(x/c_i-1)^r\,d\nu_S,\qquad
 b\log_p(1+p)J_S=\sum_{r\ge1}(-1)^{r-1} B_r/r .
$$
The integrand of the first expression is in $p^r\mathcal O$. The expansion of $\log_p(x/c_i)$ converges there and all $\log_p(c_i)=\log_p(\Omega/b)$ multiply total mass zero. In particular $v_\pi(B_r)\ge r$. The tail past $R$ has valuation at least $\min_{j>R}(j-v_p(j))$.

## Uniform bounds for all conjugates

There is a fixed positive integer $D_E$ such that $D_E^{r+1}B_r$ is an algebraic integer for all these $p,r$. There are constants $C_0,C_1$ depending only on the fixed source such that every complex embedding satisfies
$$
 |B_r|\le C_0d(1+C_1\sqrt p)^r\sqrt{r!}.
$$

For the finite assertion write
$$
 S[Q]^{(k)}(0)=M(Q)\operatorname{Bell}_k(Z(Q),L_2(Q),\ldots,L_k(Q)),
 \qquad L_j=-\sum_{c\in C} c^j D^{j-2}x(cQ).
$$
The Bell polynomial has integral coefficients and weighted degree $k$. At every prime of $L$ over $\pi$, $M$ and the $L_j$ are integral and $\pi Z$ is integral. Thus $\pi^kS[Q]^{(k)}(0)$ is integral there for every $Q$, independently of the Teichmüller labels. At every prime over $b$ the points $Q$ belong to the formal kernel. The translation calculation in §2 of the whole orbit formula, applied at this conjugate ordinary embedding, identifies $S[Q]^{(k)}(0)$ with the $k$th invariant derivative of the original integral formal series evaluated at the formal parameter of $Q$. An integral formal group with an integral invariant derivation gives integral values for every $k$. All roots $\rho_Q$ are global units.

Away from $p$, the [compatible algebraic theta calculation](2026-12-07-one-compatible-algebraic-theta-system-and-a-fixed-function-for-the-actual-generic-kernel.md) gives a uniform finite denominator for $M$ supported on the bad primes of the fixed source. Here is the corresponding uniform statement for the jets. Put $d_Q=D^2r_b(Q)/(2Dr_b(Q))$; one has $Z^*(Q)=-d_Q/p$. Up to a constant the division function $r_b$ is the product of $x-x_R$ for one member of each pair $\{\pm R\}$ of nonzero kernel points. At $Q$ its logarithmic regular part is
$$
 d_Q=\frac{3x_Q^2}{2y_Q}+2y_Q
       \sum_{\{\pm R\}\ne\{\pm Q\}}(x_Q-x_R)^{-1}.
$$
At good primes away from $2,3,7,17,p$ all denominators are units, by distinct reduction of prime-to-residue-characteristic $p$-torsion. At each of the finitely many fixed bad primes, take one fixed extension and a good model (the curve has integral $j$). Write $x=u^2x'+r$, $2y=u^3(2y'+a'_1x'+a'_3)$ there. The primed coordinates of the points are integral; the differences of distinct $x'$ coordinates and the factors $2y'+a'_1x'+a'_3$ at these odd-order points are units by the same étale reduction. This also applies to every $cQ\ne O$. The formula bounds the denominator of every $Z(Q)=\sum c Z^*(cQ)$ independently of $p$. Since $\omega=u^{-1}\omega'$ and $D=uD'$, the integral good-model invariant derivation on the affine Weierstrass ring gives $|L_j|_v\le C_v^j$ with $C_v$ fixed. Combining these estimates in the Bell polynomial proves the finite bound, including the sums over all $Q$. The ultrametric inequality introduces no factor from the number of summands.

At infinity put $\|\sigma(z)\|=|\sigma(z)|e^{-\operatorname{Re}(\eta(z)z)/2}$ with the lattice and differential of the fixed model. The compatible theta calculation gives $|\Theta(Q)|=\|\sigma(Q)\|$ at every embedding. In the expression $S[Q](z)=\Theta(Q)^{34}e^{-34\eta(Q)z}S(Q+z)/\sigma(Q)^{34}$ the real cross term cancels because $\eta(Q)z-\eta(z)Q$ is purely imaginary. The periodic reduced norm $\|S\|$ is bounded on the compact torus. Therefore $|S[Q](z)|\le C e^{A|z|^2}$ for constants independent of $Q,p$. Cauchy's estimate with radius $\sqrt{k/(2A)}$ and Stirling's bounds give $|S[Q]^{(k)}(0)|\le C_0 C_1^k\sqrt{k!}$, absorbing the polynomial factor into $C_1^k$. All complex absolute values of $\pi$ are $\sqrt p$ and the tags have absolute value one. Summing the binomial expression gives the asserted bound.

## Which places preserve the Taylor centers?

Take the entire field $L'=L\mathbf Q(\mu_{df})$; the calculation counts primes in this field without requiring that any $B_r$ generate it. Inertia at $b$ surjects onto $\mathbf F_p^\times$ on $E[b]$: the other CM line is unramified there and the determinant is the full mod-$p$ cyclotomic character on inertia. Thus $L/K$ is totally ramified at $b$, whereas $\mathbf Q(\mu_{df})/K$ is unramified there. The two extensions intersect in $K$, which is in $\mathbf Q(\mu_d)$ since $6\mid d$. An automorphism of $L'/K$ is a pair $(u,e)$, acting by $Q\mapsto uQ$ and $\rho\mapsto\rho^e$, where $u\in\mathbf F_p^\times$ and $e\in(\mathbf Z/df)^\times$, $e\equiv1\bmod3$. At $\pi$, both extensions are unramified and their joint decomposition group is generated by $(a,p)$. It has order $f$ since $p^j=(1+d)^j\equiv1+jd\bmod df$. As $f\mid d$, $\varphi(df)=f\varphi(d)$. There are $d\varphi(d)/2$ places of $L'$ above $\pi$.

After the forced reindexing of the genuine jets by $Q\mapsto uQ$, exact matching of every tag amounts to $\rho_{iQ}^e=\rho_{uiQ}$ for every $i$. Dividing by the equation for $i=1$ requires $e=1+jd\bmod df$. That equation then requires $u=a^j$. Hence precisely the decomposition group gives exact matching, a single place in this full field, of proportion $2/(d\varphi(d))$. Matching up to a single common factor requires just $e=1+jd$. This gives $d$ places, of proportion $2/\varphi(d)$.

In the latter case set $\xi=[u/a^j]$. No phase is lost: the algebraic coefficients of $S[Q]$ are sent to those of $S[uQ]$, including the mass. Reindexing gives $(u,e)E_k=\xi^k E_k$ and hence
$$
 (u,e)B_r=\sum_{k=0}^r{r\choose k}(\xi-1)^{r-k}\xi^k B_k .
$$
All these conjugates have valuation at least one for $r\ge1$, and at least two if $J_S=0$, since then $B_1$ has valuation at least two by the original series. When $\xi\ne1$, the original $r$th-order centered estimate cannot be deduced by a common reindexing: the lower coefficients enter with the displayed weights.

## An actual unit conjugate of the first coefficient

More specifically, reduce the conjugate of $B_1=\pi\sum_Q M(Q)Z(Q)/\rho_Q$ at the original place. Reindexing by $Q'=uiQ_0$ and using $\overline{\pi Z(Q')}=\overline{\rho_{Q'}}$ gives
$$
 \overline{(u,e)B_1}=\bar\rho_{Q_0}^{\,1-e}u^e
                \sum_{i\in\mathbf F_p^\times} i^{1-e}\overline{M(iQ_0)} .
$$
Choose $Q_0=Q_1$ from the physical cylinder labeling. On every admissible $p$ with $5\nmid d$, take $e=-5\bmod df$, a unit fixing $K$. The exponent in the sum is $6$. By the actual cylinder masses,
$$
 b^{-1}\sum_{i\ne0} i^6\overline{M(iQ_1)}
 \equiv\int_{\mathbf Z_p^\times}x^6\,d\nu_S
 =(1-\pi^6/b^7)\Omega^6 S^{(6)}(0)\pmod{\pi}.
$$
Here the moment identity is the original R300 core relation. The product of the six sigma factors starts with $z^6$, so $S^{(6)}(0)=720$, a unit for these $p$. This conjugate of $B_1$ is therefore a unit, whereas the physical $B_1$ is divisible by $\pi$. The condition $5\nmid d$ holds for all sufficiently large primes of the [fixed-generator sieve](2026-12-07-one-fixed-division-differential-on-infinitely-many-split-primes-for-the-actual-trace.md), since its $(p-1)/6$ has no small prime factor. This gives a source-specific obstruction to assigning the distinguished congruence to every conjugate. The bounds and matching calculation leave the nonvanishing of $J_S$ for infinitely many $p$ open.
