# A nonzero Hankel minor of the original scalar and the credit from all eight direction places

Use the one actual scalar of R97 with fixed $b>0$ and $b$ prime to the eight direction norms $\ell_i$. Write $k_n=[u^n]K_b=h_n/A_b(n)$ at $4\mid n>0$ and $k_n=0$ elsewhere. In particular $k_0=0$. Use the identical centred section and the original horizontal coordinate throughout. Put $x_n=n!k_n$ and, for $N\ge1$, set
$$
 \mathcal D_N=\det_{0\le i,j<N}\frac{x_{i+j}}{i!\,j!}
             =\det_{0\le i,j<N}\binom{i+j}{i}k_{i+j}.
 \tag{1}
$$
It is one element of the fixed coefficient field $E=\mathbf Q(\sqrt{-b})$. For infinitely many $N$ it is nonzero. For every direction norm $\ell_\nu$, and every place above it, with $v(\ell_\nu)=1$,
$$
             v(\mathcal D_N)\ \ge\ 2N(N-1).
 \tag{2}
$$
The same assertion for the difference $(T_j-1)K_b$ gives weight $2$ at $\ell_\nu\ne\ell_j$, and weight at least $2$ and $1$ on the two Gaussian orientations at $\ell_j$; the latter average is $3/2$. For this difference use the fixed field $E(i)$, so both Gaussian orientations and their local-degree weights are present. Its initial determinants are also nonzero for an unbounded sequence: if $\gamma_j=\alpha_j/\bar\alpha_j$, the nonzero Gaussian integer $\alpha_j^n-\bar\alpha_j^n$ gives $|\gamma_j^n-1|\ge\ell_j^{-n/2}$, and the factorial-growth argument below is unchanged after this exponential loss. The arithmetic estimate below uses $K_b$ itself.

**The single determinant and the support.** In either ordinary frame at a direction place, the original bounded Amice measure of $K_b$ is supported on $\ell_\nu^2\mathbf Z_{\ell_\nu}$, by the direction-place single-scalar factorization in R97. More explicitly its power moments are $r\lambda^n x_n$, where $r,\lambda$ are units from the Hodge frame and the Schwarz/logarithm conversion in R65. This is exactly the change in $n! [u^n]$ upon replacing $K_b(u)$ by $rK_b(\lambda\log(1+z))$. A constant-unit change of integral Hodge frame in the physical chart is first undone using that same R65 identification. A general nonconstant frame multiplier must not be discarded in the moment identity.

Push the measure forward by division by $\ell_\nu^2$ on its support. The resulting measure $\eta$ is bounded and integral. Hence
$$
 r\lambda^{i+j}\frac{x_{i+j}}{i!j!}
 =\ell_\nu^{\,2(i+j)}
      \int_{\mathbf Z_{\ell_\nu}}\frac{y^i}{i!}\frac{y^j}{j!}\,d\eta(y).
$$
The determinant of the last matrix is integral. On each side change the initial basis
$1,y,\ldots,y^{N-1}/(N-1)!$ (in degree $i$, the element is $y^i/i!$) to
$\binom{y}{0},\ldots,\binom{y}{N-1}$. The change is lower triangular with diagonal one in characteristic zero, so the determinant is unchanged even though the change entries need not be integral. Every integral of a product of the two binomial polynomials is integral: these polynomials are continuous integer-valued functions on $\mathbf Z_{\ell_\nu}$. The extracted factor in the determinant has valuation $2\sum_i i+2\sum_jj=2N(N-1)$; the units contribute zero. This proves (2). Equivalently the entries of (1) are the two-variable coefficients of $K_b(u+v)$. Substitution of a formal series with constant term zero and unit tangent on each axis, followed by multiplication by a unit with unit constant on each axis independently, changes the principal $N$-by-$N$ determinant by a unit, by lower-triangular multiplication on the left and the right. No argument about another place's radius of convergence is needed for (2).

**Nonvanishing for an unbounded sequence of $N$.** The true eight-rotation energy supplement to R97 gives a positive limit for the averages of $|h_nR^n|^2$, where $R$ is its original complex radius, so an unbounded subsequence satisfies $|h_n|\ge cR^{-n}$ for a constant $c>0$. The complex values of the fixed symbol $A_b(n)$ are bounded above. Thus $|x_n|\ge c' n! R^{-n}$ on an unbounded subsequence. The series with ordinary coefficients $x_n$ cannot be rational: rationality would give an eventual constant-coefficient recurrence and an exponential bound in any fixed complex embedding.

For completeness define the linear functional $L(X^n)=x_n$. Start with the nondegenerate degree $<0$ empty block. Given a nondegenerate degree $<d$ block for the pairing $L(fg)$, there is a unique monic $Q$ of degree $d$ orthogonal to that block (take $Q=1$ if $d=0$). Some $L(QX^m)$ is nonzero, since otherwise the coefficients satisfy a recurrence. Let its first such index be $m=d+a$. The $a+1$ polynomials $Q,XQ,\ldots,X^aQ$ are orthogonal to the original block. Their Gram block vanishes below the first anti-diagonal $i+j=a$, and is the same number $L(QX^{d+a})\ne0$ at every entry on that anti-diagonal. The extension is nondegenerate; its degrees run up to $d+a$, with monic leading terms. This iteration proves that infinitely many initial Hankel minors are nonzero. Dividing by the factorials in (1) preserves this conclusion.

**Actual all-place inequality.** In every complex embedding of $E$, R97 gives the radius $R$ to $K_b$; in fact the two embeddings have identical coefficient moduli. For each $R'<R$, $|k_n|\le C_{R'}(R')^{-n}$. Every permutation term of (1) uses indices whose sum is $N(N-1)$, and $\binom{i+j}{i}\le2^{i+j}$. Thus
$$
 \limsup_{\mathcal D_N\ne0,\ N\to\infty}
 \frac{\log|\mathcal D_N|}{N(N-1)}\le\log(2/R).
$$
Let $w_v=[E_v:\mathbf Q_q]/[E:\mathbf Q]$ for $v\mid q$. By the product formula, for the same unbounded sequence of nonzero determinants,
$$
 \sum_{q\notin\{\ell_1,\ldots,\ell_8\}}\ \sum_{v\mid q}
 w_v\max(0,-v(\mathcal D_N))\log q
 \ \ge\
 \left(2\sum_{\nu=1}^8\log\ell_\nu-\log(2/R)-o(1)\right)N(N-1).
 \tag{3}
$$
This is a lower bound on the denominator of an actual exterior power of the original coefficients. The row/column calculation shows precisely how the support credit enters without replacing one target by the full image index.

For $q>2N$ the factorials in (1) are units, and $h_n$ is integral there up to the fixed old exceptions. If $q$ is also outside the direction and fixed bad places, write $e_v(n)=(v(A_b(n))-v(h_n))_+$ on nonzero original indices, and zero elsewhere. The actual large-place possible cost in (3) is bounded above by
$$
  \max_{\tau\in S_N}
    \sum_i e_v(i+\tau(i))
  \ \le\ \sum_{0<n\le2N-2}\min(n+1,\,2N-1-n)\,e_v(n).
 \tag{4}
$$
Use the unnormalised field place only to evaluate the displayed difference, with $v(q)=1$ as before. For these primes (4) preserves cancellation against $h_n$ and accounts for possible repetition of the same anti-diagonal. It asserts no lower bound on an individual large-place valuation. Small primes can themselves contribute on the left of (3). In particular for Gaussian-inert $q\le2N$, even discarding the extra symbol cost, integrality of the raw moments only bounds the possible loss from the divided row and column factorials by $2\sum_{i<N}v_q(i!)$. Summing this available bound already costs $(1/2+o(1))N^2\log N$, by the prime number theorem in the class $3\bmod4$ and the factorial formula. To localize (3) to the uncovered split-marker primes, or to $q>2N$, one needs a stronger estimate on the same minor at the other places. A continued one-variable Gross–Hopkins section does not automatically give a continued kernel $K_b(u(s)+u(t))$ on a product of two enlarged disks. There is no cross-prime finiteness conclusion in (1)–(4).


## Registered sources and scope

The actual scalar and its radius are [R97 fixed scalar](R97-supplement-one-fixed-fourth-order-scalar-and-its-uncovered-cost.md), commit `295330a26fd71d5a42b435b6d23d7da185287eff`. Its positive original coefficient energy is [R97 eight-rotation energy](R97-supplement-eight-rotation-energy-and-the-physical-index.md), commit `3977f1c904f809b5cf7e280ab9bf191b64d53ee1`. The original arithmetic Schwarz/Igusa identification is R65, and the exact native support is [R97 direction-place inverse](R97-supplement-the-native-inverse-at-the-eight-direction-primes.md), commit `0bf2265eb39dfa805fe4b4895b08011c5d207c81`. These registered inputs concern the original two marked rows. Formula (3) retains every remaining place and does not prove principal nonvanishing, an infinite set of successful primes, or a bound on the usual Tate–Shafarevich groups.
