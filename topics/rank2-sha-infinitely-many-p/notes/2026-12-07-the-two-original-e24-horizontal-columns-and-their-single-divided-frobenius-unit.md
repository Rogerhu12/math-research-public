# The two original horizontal columns of $E_{24}$ and their divided Frobenius unit

Let $p>5$ be on the inert ray $p\equiv-1\bmod72$ of [R1257](../results/R1257-one-native-e24-weight-and-four-complete-partial-fourier-comparisons.md), and omit the fixed primes of bad reduction of the tame functions and points below. Put $q=p^2$. Work in the ring of integers $\mathcal O$ of an unramified completion containing the tame data and the external character values. Let $\phi$ denote the arithmetic Frobenius on **all coefficients**. Use $z=\int dx/(2y)$, $s=x^{-1/2}=z+O(z^7)$ on $E_1:y^2=x^3+1$, and $v(z)=s$. Retain the [two native conductor-72 sources](2026-12-07-the-native-six-torsion-lame-sum-for-e24.md),
$$
 dF^\pm=G^\pm dz,\qquad F^\pm(O)=0,\qquad
 B_n^\pm=n[z^n]F^\pm(v(z)).
$$
Hereafter $F^\pm$ as formal power series have parameter $s$ unless a substitution is displayed. This $B_n$ is indexed by the exponent of the primitive, equivalently it is the coefficient at $z^{n-1}$ of the source. The two horizontal columns used here are $B_q^+,B_p^-$. The complete local Artin–Hasse coordinates also have higher columns.

## Integral source with both coefficient embeddings

The dyadic top sum in the conductor-72 calculation gives a common finite list of integral unit germs $U_i(s)\in1+s\mathcal O[[s]]$ and coefficients $c_i\in\mathbb Z[\omega]$ such that
$$
 F^+=\sum_i c_i\log U_i,\qquad F^-=\sum_i\bar c_i\log U_i .
$$
Indeed take the ratio at $P+X$ and $X$ of the same dyadic function $(x-x(D'))/y$, with the rotations $D'$ and bottom translates $X$ of that calculation. Its logarithmic derivative is the complete signed dyadic top sum. The dyadic signs are rational, and inverting the remaining finite weights conjugates them. All translates are disjoint from the zero and pole divisors at $O$ outside the fixed exceptions. The constants in the two logarithms are zero by the chosen ratio. This argument also works after either simultaneous substitution $F^\pm\mapsto 25F^\pm+F^\pm([5]P)$ or $F^\pm\mapsto F^\pm([5]P)-F^\pm/5$. Under $\mu_6$, $F^-$ has exponents $5\bmod6$, and $F^+$ has exponents $1\bmod6$. The vanishing of the native central mass $G^+(O)$ gives $F^+=O(s^7)$.

Write $F^\pm=\sum_m f_m^\pm s^m$. For an individual unit, $U_i(s)^p/\phi(U_i)(s^p)$ belongs to $1+p s\mathcal O[[s]]$, by reduction to the residue field. Since $\phi(\bar c_i)=c_i$, termwise logarithms give
$$
 A_p(s):=F^+(s)-\frac1p\phi(F^-)(s^p)
 =\frac1p\sum_i c_i\log\frac{U_i(s)^p}{\phi(U_i)(s^p)}
 \in s^7\mathcal O[[s]].                                             \tag{1}
$$
In particular, for $t<p$, $p f^+_{pt}\equiv\phi(f_t^-)\pmod p$. The denominators of $f_t^-$ for $t<p$ are units at $p$ because $dF^-/ds$ is integral.

In the original $s$ coordinate,
$$
 z=s\sum_{j\ge0}\frac{(-1)^j\binom{2j}{j}}{4^j(6j+1)}s^{6j}.
$$
It and its inverse $v$ are integral strictly below degree $q$. In fact if $6j+1<q$ is divisible by $p$, its valuation is one and $j\bmod p=(5p-1)/6>p/2$. The lowest base-$p$ digit in $j+j$ has a carry, so $p\mid\binom{2j}{j}$. Inversion preserves integrality up to the same cutoff.

## Exact difference of the two genuine columns

Use the rational coefficients of $v$ and set
$$
 W_p(z)=\frac{v(z)^p-v(z^p)}p .
$$
Its terms through degree $q$ are integral. In the first power only coefficients of $v$ through $q-p+1$ are used, and in the second substitution only its coefficients through $p$ are used. Reduction identifies the two numerators through the cutoff. Subtracting the two original coefficients, with the same $\phi$ as in (1), gives the characteristic-zero identity
$$
 \boxed{\quad
 \frac{B_q^+-\phi B_p^-}{p^2}
 =[z^q]\left\{ A_p(v(z))
   +\sum_{r\ge1}\frac{p^{r-1}}{r!}W_p(z)^r
          (\phi F^-)^{(r)}(v(z^p))\right\}. \quad}                   \tag{2}
$$
Every derivative in the sum is a derivative with respect to $s$. Indeed insert (1) into $q[z^q]F^+(v(z))$ and use $[z^q]\phi F^-(v(z^p))=\phi([z^p]F^-(v(z)))$. The Taylor expansion between $v(z^p)$ and $v(z)^p$ gives (2). It is finite after taking the coefficient because $W_p(0)=0$. Terms of $A_p(v(z))$ at degree $q$ use only coefficients of $v$ through $q-6$. For $r\ge1$, $(F^-)^{(r)}$ is integral since $(F^-)'$ is algebraic and integral at $O$, and subsequent derivatives preserve integral series. Thus every term displayed is integral, with valuation at least $r-1-v_p(r!)$ in the summation. Modulo $p^2$ on the right, only $r=1,2$ are needed. In particular the next horizontal digit retains the whole original unit quotient and the quadratic $pW_p^2(\phi F^-)''/2$ correction. Formula (2) holds for the genuine $5$-smoothing and the signed combination specified above.

## What happens to the fixed dilogarithm boundary

For any of the two germs put
$$
 J_i(F)=\sum_{m\ge1}\frac{f_m}{m^i}s^m,\quad
 I_N(H)=\operatorname{res}_O z(s)^{-N}H(s)\,d\log(z(s)/s),\quad
 K_N(F)=\operatorname{res}_O s^{-N}dF .
$$
The $J_1$ term is the iterated integral $\int F\,d\log s$. For every integer $r\ge1$, the exact two-column comparison of its highest iterated terms, including their coefficient and sign, is
$$
 B_q^+-K_q(F^+)-\sum_{i=0}^{r-2}q^{i+1}I_q(J_i(F^+))
          \equiv p^r\phi I_p(J_{r-1}(F^-))\pmod {p^{r+1}} .         \tag{3}
$$
The ordinary $p$-column formula has exactly $p^r I_p(J_{r-1}(F^-))$ as its last term at this precision.

To prove (3), use $Q_N=\sum_{m<N}m f_m s^m/(m-N)$. Integration by parts gives $B_N-K_N=N I_N(Q_N)$: the error in $dF-dQ_N+NQ_N d\log s$ is $O(s^{N-1})ds$, and $z^{-N}-s^{-N}=O(s^{6-N})$. Only terms with $m<N$ enter each $I_N$. At $N=q$ the functional sends integral inputs with order at least two to integral values: replace $z$ by its polynomial truncation strictly below degree $q$ without changing the residue. If $m$ is prime to $p$, the portion remaining after $r-1$ geometric-series terms has valuation at least $2r$. If $m=pt<q$, then $v_p(f_m^+)\ge-1$, and the same remainder modulo $p^{r+1}$ is $p^r(p f^+_{pt})s^{pt}/t^{r-1}$. Equation (1) identifies its coefficient modulo $p$ with the $p$th power of $f_t^-/t^{r-1}$. In the special fibre, for a polynomial truncation $Z$ of $z$ as above and any such input $H$,
$$
 \operatorname{res} Z^{-p^2} H^p\,d\log(Z/s)
     =\left(\operatorname{res} Z^{-p}H\,d\log(Z/s)\right)^p .
$$
This is the residue identity for Cartier, using $C(d\log(Z/s))=d\log(Z/s)$. The $p$-column uses only coefficients of $H$ below degree $p$, all integral for $J_i(F^-)$. This proves (3). The $p$-column assertion follows from the same geometric series with $m<p$.

At the third digit ($r=2$), both highest terms are the same after Frobenius. Explicitly,
$$
 B_q^+-\phi B_p^-\equiv
 K_q(F^+)-\phi K_p(F^-)
       +q I_q(F^+)-p\phi I_p(F^-)\pmod {p^3}.
$$
Thus introducing the signed fixed dilogarithm of the $5$-smoothing at this point does not supply an independent condition on the two native columns. Formula (2) gives the actual residual horizontal expression at the next digit; its $A_p,W_p$ depend on the study prime. The higher columns of the full Selmer test and horizontal nonvanishing at infinitely many primes remain to be controlled.