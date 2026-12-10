# Polynomially many exact-index windows in the large-gcd part of the original Hankel majorant

Let $\ell=89$. Fix $90\mid k$, a sign $\epsilon\in\{1,-1\}$, and the set $\mathcal Q_\epsilon$ in [the 89-division field theorem](2026-12-10-the-prime-89-division-field-and-both-signs-of-all-its-tame-ring-class-characters.md). Write $d_+=(\ell-1)^2/\ell^3$, $d_-=(\ell-1)/\ell$, $b=v_\ell(k)$ and
$$
   c(k)=\sum_{j\mid k}\frac{\varphi(j)}{\varphi(\operatorname{lcm}(3,j))}.
$$
We count deleted terms of the actual numerator-ideal support for $J_m(kn)$, uniformly in its matrix size $m$. The number of disjoint exact-index windows used in a single count will grow as a power of $X$.

Let $N$ be the fixed full division-and-two-point field of that theorem, and take the fixed Galois extension
$$
       B=N\,\mathbf Q(\mu_A),\qquad A=\operatorname{lcm}(6,k,\ell^{b+1}).
$$
Let $D$ be the product of the primes dividing $6\ell k\,\operatorname{disc}(B)$. Fix $0<\eta<1$ and choose
$$
  0<\vartheta<\min(1/2,2/[B:\mathbf Q]),\qquad
  0<\beta<\min(\eta\vartheta,\eta/3),\qquad Y=X^\beta.              \tag{1}
$$
For $X<n\le2X$ and primes $q\equiv\epsilon\bmod3$ put
$$
           g=(kn,q-\epsilon),\qquad e=(q-\epsilon)/g.
$$
Take $Y/2<d\le Y$ with $(d,D)=1$ and require **exactly** $e=\ell d$. These conditions assign at most one $d$ to any $(n,q)$. Impose also $q\nmid kn$, so $\tau_q=1+v_q(kn)=1$ for the remaining primes.

With all these conditions, the actual set deleted simultaneously from every $J_m(kn)$ satisfies
$$
 \lim_{X\to\infty}\frac1{XY\log X}
   \sum_{\substack{X<n\le2X,\ X^\eta<q\le X\\
                    e=\ell d,\ Y/2<d\le Y,\ (d,D)=1\\
                    q\in\mathcal Q_\epsilon,\ q\nmid kn}}
                 \log q
      =(1-\eta)\,\frac{\varphi(D)}{2D}\,
                 d_\epsilon\,\frac{c(k)}{b+1}.                       \tag{2}
$$
In particular $g=(q-\epsilon)/(\ell d)\gg q^{1-\beta/\eta}$ for every pair counted, so these are large-gcd windows even in relation to the moving prime $q$. The formula counts arbitrarily many index values in a *single* limit. Its $g$-range lies beyond the small-gcd criterion $g\le q^{1/3-o(1)}$.

On a dyadic prime interval one can keep the full size of the upper-bound summand. For any fixed real $\nu\ge0$, put
$$
  K_{\nu}=\frac{\varphi(D)}{D\ell^\nu}
            \int_{1/2}^1 t^{\nu-1}\,dt\,
            \int_{1/2}^1 u^{-\nu}\,du.
$$
With the same exact index and coprimality conditions,
$$
 \lim_{X\to\infty}\frac1{XY(X/Y)^\nu}
       \sum_{\substack{X<n\le2X,\ X/2<q\le X\\
                    e=\ell d,\ Y/2<d\le Y,\ (d,D)=1\\
                    q\in\mathcal Q_\epsilon,\ q\nmid kn}}
                     g^\nu\log q
       =K_\nu\,d_\epsilon\,\frac{c(k)}{b+1}.                         \tag{3}
$$
For the full candidate window, replacing $q\in\mathcal Q_\epsilon$ by $q\equiv\epsilon\bmod3$, the constants in (2) and (3) have $d_\epsilon$ replaced by $1$. In particular for $\nu=3+\xi$, $\xi>0$, the ratio of the two limits in (3) is the *exact* fraction of the explicit $\tau_q g^{3+\xi}\log q$ majorant in this window eliminated by the fixed test. The [cubic support theorem](2026-12-10-cubic-support-and-a-fourth-power-all-size-bound-for-the-actual-hankel-capacity.md) gives that majorant for the local all-size quadratic coefficient up to a fixed constant. At the deleted pairs the actual coefficient is zero at every prime above $q$. The fraction concerns the specified majorant. Actual nonzero valuations outside the deleted window, or the prime divisors of an individual reference derivative, may have a different distribution.

## Uniform counting with the exact index

For $q$ fixed put $r=q-\epsilon$, $w=(k,r)$, $t=r/w$. The index is $t/(t,n)$, since $k/w$ is prime to $t$. Therefore $e=\ell d$ requires $\ell d\mid t$. As $(d,D)=1$, this is equivalent to
$$
             q\equiv\epsilon\bmod d,\qquad
             q\equiv\epsilon\bmod\ell^{b+1}.
$$
The integer $n$ is then $(t/e)h$ with $(h,e)=1$. Also $(q,t)=1$, so excluding $q\mid n$ excludes precisely the $h$ divisible by $q$. For $X^\eta<q$ sufficiently large $q\nmid k$. Inclusion and exclusion gives the count
$$
           X\,\frac{w\,\varphi(\ell d)}{q-\epsilon}(1-1/q)
                     +O\big(2^{\omega(\ell d)+1}\big).              \tag{4}
$$
The finite error in (4) can be summed even without prime distribution. The count of candidate integers $q\le X$ in the residue class modulo $d$ is at most $X/d+1$. Since $2^{\omega(d)}\le\tau(d)$, the sum of the errors in (2) before normalization is
$$
       O\big(\log X\,\{X(\log(2Y))^2+Y\log(2Y)\}\big).
$$
Here $\sum_{d\le Y}\tau(d)/d\ll(\log(2Y))^2$ and $\sum_{d\le Y}\tau(d)\ll Y\log(2Y)$ follow by counting ordered divisor pairs. This error is $o(XY\log X)$ and even $o(XY)$ for $Y=X^\beta$. In (3) $g^\nu\ll_\nu(X/Y)^\nu$ on the indicated dyadic windows. The same bound proves that the normalized floor error in (3) tends to zero. The positive factors $1-1/q$ in the leading sum may be replaced by one with relative error $O(X^{-\eta})$.

Expand $w=\sum_{j\mid k,\ j\mid r}\varphi(j)$ in the main term of (4). For each one of these finitely many $j$, the constant conductor condition is
$$
    q\equiv\epsilon\bmod A_j,\qquad
    A_j=\operatorname{lcm}(3,j,\ell^{b+1}).
$$
The primes in this progression and $\mathcal Q_\epsilon$ form a fixed union of conjugacy classes in $\operatorname{Gal}(B/\mathbf Q)$ of absolute natural density $d_\epsilon/\varphi(A_j)$. Indeed the 89-division field has maximal abelian subfield $K(\mu_\ell)$, and every one of these progressions has the required restrictions there. The parity condition is automatic for odd primes. In the full candidate calculation the set is just the indicated progression. The remaining congruence modulo $d$ is prime to $\operatorname{disc}(B)$.

For a fixed union $\mathcal C$ of Frobenius classes in $B/\mathbf Q$ of natural density $\delta_{\mathcal C}$, the [Murty–Murty Bombieri–Vinogradov theorem for Chebotarev sets, CMS Conference Proceedings 7 (1987), 243–272](https://mrammurty-ai.github.io/index2.html) gives level $\vartheta$ as in (1) on moduli prime to $\operatorname{disc}(B)$; see also [Thorner, Research in the Mathematical Sciences 1 (2014), §2](https://doi.org/10.1186/2197-9847-1-4). In particular, on each dyadic interval at $U\gg X^\eta$, for $d\le Y$ prime to $D$, one may replace the counts of these primes in class $\epsilon\bmod d$ by $\delta_{\mathcal C}\operatorname{Li}/\varphi(d)$, with the sum of the maximal prefix errors $O_{B,H}(U/\log^H U)$ for every fixed $H$. Boundary points of dyadic intervals can be truncated at either end. The inequality $Y<U^\vartheta$ for large $X$ follows from (1). The needed maximal version also follows by integration from the conventional prime-weighted formulation, or by applying the dyadic theorem on a mesh of spacing $U/\log^{H'} U$ and using monotonicity of the counts, increasing its logarithmic exponent to pay for the mesh. In the latter argument the main-term mesh error sums with $\sum_{d\le Y}1/\varphi(d)\ll\log(2Y)$.

In (2), after dividing out the outer factor $X$ from (4), partial summation on a dyadic interval uses a weight of supremum plus total variation $O(\log U/U)$, and $\varphi(d)\le Y$. The summed discrepancy costs $O(Y/\log^{H-1} U)$ there. Summing over $O(\log X)$ intervals is $o(Y)$ for $H>3$. The resulting main integral is
$$
      \int_{X^\eta}^X\frac{du}{u-\epsilon}=(1-\eta)\log X+o(1).
$$
In (3) first divide out $(X/Y)^\nu$. Then the extra factor is $((q-\epsilon)/X)^\nu(\ell d/Y)^{-\nu}$. Both the latter $d$-factor and the relative variation of the $q$-factor are bounded on the two dyadic intervals. Thus the normalized discrepancy is again $o(Y)$ after removing the outer $X$. The main $q$-integral tends to $\int_{1/2}^1 t^{\nu-1}\,dt$ and the mean of the $d$-weights tends to
$\ell^{-\nu}(\varphi(D)/D)\int_{1/2}^1 u^{-\nu}\,du$. The corresponding unweighted $d$-count in (2) is $Y\varphi(D)/(2D)+O_D(1)$.

Finally $\varphi(\ell d)=\varphi(\ell)\varphi(d)$, so the growing modulus costs no residual factor $\varphi(d)$ after the Chebotarev substitution. The remaining finite divisor sum is
$$
       \varphi(\ell)\sum_{j\mid k}
           \frac{\varphi(j)}{\varphi(A_j)}
              =\frac{c(k)}{b+1},
$$
by replacing the local factor at $\ell$ by
$\varphi(\ell)\sum_{u=0}^b\varphi(\ell^u)/\varphi(\ell^{b+1})=1$.
This proves (2) and (3), also with the full progression in place of $\mathcal Q_\epsilon$.

Each enumerated Frobenius test uses the same fixed source curve and excludes the corresponding $q$ from every matrix size before summing. The proof does not require a prime ideal among the reference denominators to be equidistributed in the division field. It supplies no bound for the entire complementary prime sum strong enough to conclude the infinitude assertion about the usual primary group.
