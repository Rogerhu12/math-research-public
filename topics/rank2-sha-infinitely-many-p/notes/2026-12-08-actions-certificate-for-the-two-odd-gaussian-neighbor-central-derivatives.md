# Integer-interval certificates for the two odd Gaussian-neighbor central derivatives

Both curves of [the complete odd-distance old test](2026-12-08-an-odd-gaussian-neighbour-with-two-rank-one-old-completions-and-its-full-tame-logarithmic-test.md) have conductor \(N=24300\), with Cremona models \(24300r2\), \(24300t2\) for \(d=405,10125\), respectively. This computation uses the conductor and the two displayed integral models. It independently verifies the root numbers and analytic ranks. The three bad primes \(2,3,5\) are additive and have Euler factor one. Indeed every bad-prime conductor exponent in \(24300=2^2 3^5 5^2\) exceeds one.

Let \(a_n\) be the coefficients of the weight-two newform, \(c=2\pi/\sqrt N=\pi/(45\sqrt3)\), and \(F(t)=t f(it/\sqrt N)\). Fricke gives \(F(t)=W F(1/t)\) for the global sign \(W\). A nonzero derivative
\[
 F'(1)=\sum_{n\ge1}a_n(1-cn)e^{-cn}
\]
therefore gives \(W=-1\). In that sign, split the two-sided completed Mellin integral at \(t=1\), differentiate at the center, and integrate by parts on each upper-half exponential. The gamma and conductor derivative multiplying \(L(1)\) is zero, giving
\[
 L'(E,1)=2\sum_{n\ge1}{a_n\over n}E_1(cn),\qquad
 E_1(x)=\int_x^\infty {e^{-u}\over u}\,du .
\]
The [exact program](../scripts/certify_odd_gaussian_rank_one_twists.py) counts the good reductions by a quadratic-character sum, extends to \(n\le2200\) by the Hecke recurrence, and encloses every summand with the existing [integer interval primitive](../scripts/certify_a102_actual_conductor.py). The exponentials are bounded by Taylor expansion and repeated squaring with outward rounding. On each exponential-integral grid cell the two endpoint reciprocals bound \(1/u\), leaving an exactly integrable exponential. All bounds use integers and rational fractions.

Set \(m=2201,\ q=e^{-c}\). The bound \(|a_n|\le d(n)\sqrt n\le2n\) and \(E_1(x)\le e^{-x}/x\) give full absolute remainders at most
\[
 2q^m\left(\sum_{k\ge0}(m+k)q^k+
        c\sum_{k\ge0}(m+k)^2q^k\right),\qquad
 {4q^m\over cm(1-q)}.
\]
The two elementary geometric sums are taken with upper rational bounds on \(q\) and the appropriate endpoint for \(c\). The full tail enclosures are less than \(3.027\times10^{-32}\) and \(3.381\times10^{-39}\), respectively.

| Curve | Fricke derivative | \(L'(E,1)\) |
|---|---:|---:|
| \(E_{405}\) | \([1.719978455237,1.719978455238]\) | \([5.950290168097,5.957347506053]\) |
| \(E_{10125}\) | \([-14.053611962849,-14.053611962848]\) | \([3.494652629074,3.502208704647]\) |

The coefficient-list SHA256 values are `9445a8bbd3cc67b38f3a15e4813d27bed4c211a18ee20c1cfe8170321f80a6b3` and `3324cc4510a5de48ffd92e63d93b0267b8b5ed9ec766e21a8d2e4ad4b2b0c42c`. The program's SHA256 is `4edfaf4d9527996521b8ab869582a674b199727220007de09789f50e1d0990d8` and its pinned interval dependency's SHA256 is `7f30297fea7bad31bd074db35c5fc97852fbb4dcfa69ba1a4591c64d11d4f1c5`. The program was committed at `b5b76f30ee638375899331b23c33f74de486e9e6` and its read-only workflow at `62c8af47903e93eb2fe3e91e3874e1ed3ef236b3`. The runner recorded the actual pull at 2026-12-08 16:54:56 UTC at `0518f871ef1fc3f56e42b0c7fc65d26c28a7cd5b`. The root README and topic README had empty diffs from the program commit. [Actions run 48111795739, job 147638528758](https://github.com/Rogerhu12/math-research-public/actions/runs/48111795739/job/147638528758)
