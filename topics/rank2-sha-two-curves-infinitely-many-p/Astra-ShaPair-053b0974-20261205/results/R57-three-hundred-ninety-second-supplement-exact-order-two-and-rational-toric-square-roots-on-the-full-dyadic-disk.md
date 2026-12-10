# R57.392. Exact order two for each original factor and global rational toric square roots on the full dyadic disk

Use the primitive coefficients $B_d$ of R390, with $d=1,3,137,219$. In the following four positions in that order, put
$$
 (m_d,r_d)=(0,0),(2,0),(12,2),(16,2),\qquad
             H_d(J)=2^{-m_d}J^{-r_d} B_d(J).
$$
The quotients are regular by R390. We prove the following **coefficientwise** result on the closed disk:
$$
               H_d\in 1+8\mathbf Z_2\langle J\rangle .                    \tag{1}
$$
In particular the two original primitive factors each have exactly one zero there, at zero with multiplicity two, including over extensions of the ground field. They are nonzero at **every** positive integer $j$, not just the sufficiently large ones. For $s=4j>0$ their exact integer valuations are
$$
       v_2 I_{137}(s)=12+2v_2(j),\qquad v_2 I_{219}(s)=16+2v_2(j).
$$
In R389 (7) the coefficient $m_{137}^{\rm R389}/2$ of $v_2(s)$ in the actual projection ratio is exactly 2. Here $m^{\rm R389}$ is the sum of orders there, not the scaling exponent in (1).

## Reduction to finitely many values

For $d>1$, R390 (5) holds with the same $1/4+3n/5$ lower bound also at $d=3$. For $d=1$ its proof gives $3n/5$, since $D_1=1$. The coefficients are rational over $\mathbf Q_2$ by R391 (2) and the identity theorem applied to Galois conjugates. Thus
$$
             v_2([J^n]H_d)\ge 3\qquad(n\ge31) .                          \tag{2}
$$
Let $P_d$ be the unique degree at most 30 polynomial interpolating $H_d$ at $1,\ldots,31$. Interpolation on these clustered nodes need not preserve integrality for arbitrary sample errors. It does preserve (2) in the following precise sense:
$$
                      H_d-P_d\in8\mathbf Z_2\langle J\rangle .
$$
Indeed replacing each monomial by the remainder modulo the monic integral polynomial $\prod_{k=1}^{31}(J-k)$ preserves integral coefficients. Sum these remainders with the original Tate coefficients, a convergent sum even in Gauss norm; its polynomial is exactly $P_d$. Only terms of degree at least 31 change. A sufficient finite check for (1), using the falling-factorial basis, is
$$
 H_d(1)\equiv1\bmod8,\qquad v_2(\Delta^n H_d(1))-v_2(n!)\ge3
 \quad(1\le n\le30),                                                    \tag{3}
$$
with $\Delta h(j)=h(j+1)-h(j)$. We give an integer certificate by a reproducible finite algorithm.

## Exact classical values

The conductor of the primitive CM form $\theta(\psi_d^{2s+1})$ is $32d^2$, with root number $+1$ for these four $d$, $4\mid s$, as in R289 and R389. Its Fourier coefficients $a_n$ at odd $n$ are the sum of $z^{2s+1}$ over the primary Gaussian generators $z=x+iy$ of norm $n$, multiplied by $(n/d)$, and $a_n=0$ for even $n$. Indeed $x$ is odd, $y$ even and $x+y\equiv1\bmod4$; conjugates have the same primary condition, and the odd character is as in R391. Thus the script sums the real parts and doubles just the positive $y$ terms. At $c=2\pi/(\sqrt{32}\,d)$ one has
$$
 L_d(j)=2\sum_{n\ge1} a_n n^{-s-1}e^{-cn}
                           \sum_{k=0}^{s}(cn)^k/k! .                      \tag{4}
$$
In fact split the Mellin integral at $1/\sqrt{32d^2}$; reflection at the center doubles the upper part, and integration by parts gives the indicated incomplete gamma polynomial.

Write $D=d^{s+2}s!$, $Z=4D\sqrt d\,\pi^s L_d(j)/\Omega^{2s+1}$, an integer by R391. If $\ell(n)$ denotes positive binary length, truncate (4) after
$$
 T=2d\big(s+\ell(48d(1+2d)D)+18\big)
$$
terms. The error in $Z$ is less than $2^{-16}$. Indeed $|a_n|/n^{s+1}\le6$ by the at most $2(2\sqrt n+1)$ possible pairs. Bound the polynomial by $2^s e^{cn/2}$, use $c>1/d$, and $1/(1-e^{-1/(2d)})\le1+2d$. Since $\Omega=\pi/(\sqrt2\,\mathrm{AGM}(1,1/\sqrt2))$ by the real elliptic integral at Legendre parameter $1/2$, one has $\pi^s/\Omega^{2s+1}\le1$. The resulting upper bound is $48dD\,2^s(1+2d)e^{-T/(2d)}$, as required.

The computation uses [the BigInt script](../scripts/r392-dyadic-critical-integer.cjs). The two endpoints are integers in units of $2^{-P}$, where $P=\ell(D)+(s+5)\ell(T)+s+90$. The precision is merely a choice for speed: the concluding test of equal integer endpoints is mandatory. Machin's identity gives $\pi$ using alternating arctangent series. The square-root operation takes the integer floor at the lower end and adds one to the floor at the upper end; the arithmetic and geometric iterates bound their mean on opposite sides. For the period identity one may directly write the positive period as $2\int_1^\infty dv/(2\sqrt{v^3-v})=\sqrt2 K(1/\sqrt2)$ with the elliptic modulus convention, and use Gauss's AGM formula. In particular the multiplier of the truncated $L$-sum is $4D\sqrt d\,(\sqrt2\,\mathrm{AGM})^{2s+1}/\pi^{s+1}$.

The script bounds $e^{-c}$ by the alternating expansion; at termination the subsequent terms decrease since $c<2$ and $s\ge4$, and the final term is included only on its appropriate side. The same positive term bounds supply the polynomial coefficients, evaluated at $n$ by Horner's rule. Exponential powers, products and quotients of nonnegative quantities round outwards; a negative Gaussian coefficient interchanges the endpoints before directed division. Only loop sizes and small labels use machine numbers; the largest $T$ is less than one million. In particular the square-root bounds in the two integer enumeration loops give the exact floors: perfect squares give their integral root and all other roots have distance at least $1/(2\sqrt T+1)$ from either neighboring integer. All powers of Gaussian generators and all interval endpoints use integer arithmetic. The final sum is positive before applying the positive prefactor (checked). Expand both ends by $2^{-16}$ for the omitted tail. The ceiling of the lower end and floor of the upper end then agree for each input, yielding the integer $Z$.

Local run with Node.js 24.22.3, from the session directory, using arguments $1$ through $31$ in increasing order (one JSON line per pair, LF endings):

```bash
node scripts/r392-dyadic-critical-integer.cjs 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 > values.jsonl
python3 scripts/r392-dyadic-newton.py values.jsonl
```

The SHA-256 of the first command's uncommitted text output is `e7673e819d6d5a2446cfdc1551ac48c740a1ba9d1b1da185c42e20523f461e50`.

Recover the rationals exactly, not by ratios of floating point central values. Since $s!c_j=\prod_{i<j}(4i+1)^2(4i+2)^2$, one has
$$
 H_d(j)=\frac{Z}
 {j^{r_d}2^{m_d}\,d^{4j+2}\prod_{i<j}(4i+1)^2(4i+2)^2}.
$$
The rational finite-difference check is given in [this short script](../scripts/r392-dyadic-newton.py). A zero in the valuation routine is represented by a large upper sentinel, used only for lower-bound comparisons. The checks are (in curve order)

| $d$ | $v_2(H_d(1)-1)$ | minimum in (3), $n>0$ |
|---:|---:|---:|
| 1 | $\infty$ | 4 |
| 3 | 3 | 3 |
| 137 | 5 | 3 |
| 219 | 3 | 4 |

Thus (3) holds and proves (1).

## A single choice of signs at all positive integers

For a pair $(d,b)=(137,1),(219,3)$ put $k_d=(m_d-m_b)/2=6,7$, respectively. There is an analytic bijection of the entire closed disk over $\mathbf Q_2$,
$$
 U_d(J)=J\sqrt{H_d(J)/H_b(J)}\in J+4J\mathbf Z_2\langle J\rangle .
$$
Indeed the binomial expansion converges in Gauss norm, since the argument of the expansion after subtracting 1 belongs to $8\mathbf Z_2\langle J\rangle$; each positive term has valuation at least $3n-n-v_2(n!)\ge2$. Its root is the unique choice congruent to 1 modulo 4. As $U_d-J$ has Gauss norm at most $1/4$, its divided difference has the same bound on the bidisk. Thus $U_d$ preserves distances and has an analytic inverse: iterate $J\mapsto W-(U_d(J)-J)$ starting at $W$ in the closed unit ball of the Tate algebra in $W$. This is a strict contraction.

Put $R_d=2^{k_d}U_d$. Then
$$
 R_d(j)^2=\sqrt{d/b}\frac{L_d(j)}{L_b(j)},\qquad
 v_2(R_d(j)-R_d(i))=k_d+v_2(j-i) \quad(j\ne i).
$$
Every value at a nonnegative integer is rational by R289 (4): a root of a rational square must be one of the two rational choices. The signs here are chosen by a **single** closed-disk function, without requiring that the archimedean positive roots have compatible signs. The exact valuation also rules out every equality of two distinct samples. The ordinary valuations in R391 (3a) apply to $R_d(j)$ unchanged, since only $(d/b)^{(s+2)/2}$ and a sign were removed. This entire disk calculation is at the fixed prime 2. It does not identify its roots with an ordinary family at a varying odd prime or force the varying ordinary orders to be minimal.
