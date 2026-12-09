# The norm-one logarithm in the original ordinary sphere and its fixed nonzero norm-nineteen coefficient

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $W(a,b)=f((a+jb)_{\rm old}^{-1})$ be the actual weight-two definite table of [the unmarked norm-thirteen shell](2026-12-09-the-unmarked-norm-thirteen-shell-of-the-original-definite-row-and-its-quadratic-toric-component.md). Use all twelve generators of each right ideal in $\mathcal O_K+j\mathcal O_K$. Set $W=0$ on norms not coprime to $30$. Its values on the two axes vanish, and it is invariant under independent unit rotations, interchange and simultaneous conjugation. For $ab\ne0$ put
$$
      h(a,b)=\frac{a\bar b}{\bar a b},\qquad r(a,b)=\frac{Na}{Nb}.
$$
The first argument has norm one and the second is positive rational. The two satisfy $(a/b)^2=rh$.

At a sufficiently large split prime $p$, on the full old ray of [the weight-two projection](2026-12-09-the-full-weight-two-projection-of-the-definite-theta-row-and-two-split-axis-markings.md), define
$$
 H_N=\sum_{\substack{Na+Nb=N\\p\nmid NaNb}}W(a,b)q_p(h(a,b))^2,\qquad
 T_p^{\rm rad}=\sum_{\substack{Na+Nb=p\\ab\ne0}}\frac{W(a,b)}{(Nb)^2},
 \qquad q_p(t)=\frac{t^{p-1}-1}{p}\bmod p .
$$
All reductions use the fixed embedding at $\pi\mid p$. With the original $S_{p,2}=\sum_{u\bmod p^2,\ p\nmid u}q_p(u)^2 f(v_{2,u})$ one has
$$
             12 S_{p,2}=\frac14 H_{p^2}+\frac12 H_p+
                                      \frac12 T_p^{\rm rad}\pmod p.   \tag{1}
$$
In particular the generic part, where both quaternion columns have unit entries, is purely norm-one. There is an independent, fixed nonzero reading of exactly this norm-one logarithmic kernel on the original unmarked shell of norm nineteen. The last term of (1) has a fixed rational coefficient source and an integral divided Hecke reading.

## The two exceptional columns

Represent a good quaternion $a+jb$ at the split prime by the matrix with columns $(a,b)$ and $(-\bar b,\bar a)$. Every primitive unit-slope image lattice of index $p^2$ occurs with its twelve generators. If $p\nmid NaNb$, the first column generates its image line and $r=-1+p^2/Nb$ is $-1\bmod p^2$. The additivity of $q_p$ on units and the identity $(a/b)^2=rh$ give the first term in (1). This also accounts for the second column of such a matrix: both columns give the same slope modulo $p^2$ and one uses only one of them.

For the other primitive unit-slope images one column has both entries units and the other has both entries nonunits. Indeed the determinant vanishes modulo $p^2$, so both columns belong to the cyclic image line and at least one is a generator. A nonunit first column means $a,b$ are divisible in $\mathcal O_K$ by the marked prime $\pi$; a nonunit second column means they are divisible by $\bar\pi$. Divide on the right by that scalar in $K$. This gives a quaternion $a'+jb'$ of norm $p$, with both coordinates nonzero. Conversely every such quaternion gives both cases by right multiplication by $\pi,\bar\pi$. Since $0<Na',Nb'<p$, all four conjugate coordinates of the lower shell are units at the study place. The full old ray makes the old weight exactly $W(a',b')$ in both lifts. The distinguished slopes from the two lifts are $a'/b'$ and $-\bar b'/\bar a'$. Their two squared Fermat quotients sum to
$$
        \tfrac12\bigl(q_p(h(a',b'))^2+q_p(r(a',b'))^2\bigr).
$$
On this lower shell $r=-1+p/Nb'$ implies $q_p(r)=1/Nb'\bmod p$. This proves (1), including the coefficient of the radial correction. The ordinary parent correction has already been included in the identification of the original quadratic coefficient with $S_{p,2}$ in the cited sphere calculation.

## The complete norm-nineteen check

Fix $\lambda_7\in\mathcal O_K$ of norm seven. For every sufficiently large split $p$ the exact identity in $\mathbf Q_p$ is
$$
   \sum_{\substack{Na+Nb=19\\ab\ne0}}
      W(a,b)\bigl(\log_p h(a,b)\bigr)^2
       =-72W(\delta,4)\,\log_p(\lambda_7/\bar\lambda_7)^2\ne0.       \tag{2}
$$
Here and throughout the square on a logarithm means the square of its value. The two unordered nonaxial norm partitions are $(3,16)$, $(7,12)$. In the first, $\delta,4$ are the two representatives up to rotation and interchange, so there are 72 terms and $h$ is a root of unity. In the second, the norm-seven element is associated to $\lambda_7$ or its conjugate and the norm-twelve element is associated to $2\delta$. Thus the logarithm is $\pm\log_p(\lambda_7/\bar\lambda_7)$ for every term of this entire partition. The spherical Hecke relation says that the sum of the old weights in the second partition is $-72W(\delta,4)$ since $f(o)=0$. The [exact Actions calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48420090384/job/148718657375) on the original primitive eigenline gives the two integer orbit sums $72,937\bmod1009$. For the first representative the quaternion inverse is represented up to rational center by $-\delta-4j$. Thus the precise old compact indices are $[-\delta:-4]$ over $\mathcal O_K/9$ and the same pair over $\mathcal O_K/5$, on the simultaneous old uniformizer-invariant table; the dyadic sign factor is $+$ since $N\delta=3$ is odd. The proof in the cited norm-thirteen calculation identifies the modular eigenline with the reduction of this actual integral vector. In particular $W(\delta,4)\ne0$ in characteristic zero. The ratio of generators at the two distinct primes above seven has opposite nonzero valuations at those primes. At the indicated study primes it is a unit but not a root of unity, proving (2). On the shell thirteen $h$ is a root of unity for both partitions, so that shell's previously established logarithmic nonvanishing has a different source.

## A fixed weight-six comparison for the radial term

Write $\theta_A(Q)=\sum_{a\equiv A\bmod D}Q^{Na}$ at a common old modulus $D$ for the table $W$. These binary theta functions are holomorphic of weight one on a fixed congruence group, with the full residue indices retained. For even $k$ use the Rankin–Cohen bracket of the two weight-one factors, in the convention with norm polynomial
$$
 P_k(m,n)=\sum_{j=0}^k(-1)^j\binom{k}{j}^2m^j n^{k-j},
 \qquad
 \mathcal K_k=\sum_{A,B}W(A,B)[\theta_A,\theta_B]_k
             =\sum_{a,b}W(a,b)P_k(Na,Nb)Q^{Na+Nb}.
$$
The fixed common level works for every $k$, and $\mathcal K_k$ has weight $2+2k$; when $k>0$ it is cuspidal since every term after a cusp transformation has a positive derivative order on at least one holomorphic factor. The same cusp assertion follows from the quaternary harmonic theta polynomial $P_k(Na,Nb)$. Write $\partial=Q\,d/dQ$. Then
$$
       \mathcal K_{p-3}\equiv\partial^{\,p-5}\mathcal K_2\pmod p
                                                        \tag{3}
$$
coefficient by coefficient. Here $\mathcal K_2$ is one actual fixed rational cuspidal form of weight six, and
$$
                     [Q^{13}]\mathcal K_2=10368\,W(1,2\delta)\ne0 .
$$
Indeed $P_2(1,12)=97$, $P_2(4,9)=-47$, and the two old weights are opposite with multiplicity 72 each.

For (3) set $N=m+n$ and first regard $N$ as an invertible indeterminate. The elementary polynomial identity
$$
  N^{-k}P_k(m,n)=
  \sum_{j=0}^k(-1)^j\binom{k}{j}\binom{k+j}{j}(m/N)^j
$$
follows by binomial expansion or the standard shifted Legendre polynomial formula. With $k=p-3$, reduction in characteristic $p$ gives the degree-two polynomial $1-6m/N+6(m/N)^2$: the product of the two binomial coefficients is unchanged by $k\mapsto-1-k\bmod p$ at indices $j<p$, and at $k=2$ it vanishes for $j>2$. Clearing $N$ proves $P_{p-3}(m,n)\equiv N^{p-5}P_2(m,n)$ as a polynomial, valid also on the singular locus $N=0\bmod p$. This proves (3).

The first divided coefficient on that locus can also be calculated. At $m+n=pj$ Taylor expansion in $pj$ gives
$$
 P_k(m,n)\equiv
  \binom{2k}{k}n^k-
              pj\,\frac{k}{2}\binom{2k}{k}n^{k-1}\pmod{p^2}.
$$
The coefficient formula uses $\sum_i i\binom{k}{i}^2=(k/2)\binom{2k}{k}$. For $k=p-3$ the central binomial has valuation one and its quotient by $p$ reduces to $-1/30$. In fact $(2p-6)!/p\equiv-(p-6)!\equiv-1/120\bmod p$, while $(p-3)!^2\equiv1/4$. Consequently the ordinary coefficient operator $U_p(\sum c_nQ^n)=\sum c_{pn}Q^n$ satisfies
$$
 -30[Q^j]\,p^{-1}U_p\mathcal K_{p-3}
         \equiv\sum_{\substack{Na+Nb=pj\\p\nmid Nb}}
                                \frac{W(a,b)}{(Nb)^2}\pmod p.        \tag{4}
$$
All coefficients of $p^{-1}U_p\mathcal K_{p-3}$ are integral at the study prime by the same computation. At $j=1$ the right side is exactly $T_p^{\rm rad}$. It is also the $p$-th coefficient of the fixed rational series $\sum_{ab\ne0}W(a,b)(Nb)^{-2}Q^{Na+Nb}$, since no positive $Nb<p$ is divisible by $p$. For higher $j$ the restriction in (4) must be retained. In particular (3) alone does not evaluate the divided coefficient in (4).

Formula (2) provides an independent nonvanishing for the norm-one kernel that occurs in the first two summands of (1). The still necessary study-prime assertion concerns their specified sum with the radial term at the moving indices $p^2,p$. Neither a nonzero coefficient of $\mathcal K_2$ nor (2) on the fixed shell establishes nonvanishing of that sum for infinitely many study primes.