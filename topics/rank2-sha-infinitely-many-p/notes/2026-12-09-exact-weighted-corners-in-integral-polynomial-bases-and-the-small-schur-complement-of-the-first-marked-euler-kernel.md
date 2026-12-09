# Exact weighted corners in integral polynomial bases and the small Schur complement of the first marked Euler kernel

Fix the original six-term $f_2$ and the full theta section $S$ in the [two Euler ladders](2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). At a sufficiently large research prime $p$ set $\epsilon=1$ if it is inert in $\mathbf Q(\sqrt{-3})$ and $\epsilon=-1$ if split. Write $h=(p+\epsilon)/3$, $n=h-2$, $r=p+\epsilon$, $x_0=-4/27$, $v=x_0t^3$, and use the actual local sign $P=P_{1,\epsilon}$. The functional $\ell$ on polynomials is specified by $\ell(X^j)=P_j=[v^j]P$. The functions used in the two cases are fixed rational-coefficient functions in characteristic zero.

With $U=A/B$, $V=U^p$, $V_j=[v^j]V$, equation (3) of the two-ladder source is the exact identity
$$
                 \sum_{a=0}^n V_a P_{n-a}
                 = x_0^{-n}y_r/p,\qquad y_r=[Z^r]AF_2,\ Z=tB/A .     \tag{1}
$$
Here $y_r$ includes both true Hermite factors $u_r$ and the factorial $r!$. Put $e_p=v_p(N_p(1))$ in the inert case and $e_p=v_p(u_{p-1})-1$ in the split case. Then (1) has valuation $2e_p$ at inert primes and $1+2e_p$ at split primes. One always has $e_p\ge0$, and an infinite usual primary group implies $e_p\ge1$ with the conventions for infinity in those assertions.

## An integral factorization propagating the exact value

For this fixed prime take the monic polynomial
$$
             E_n(X)=\sum_{a=0}^n V_a X^{n-a}.
$$
The coefficients are integral because both periods are units through degree $n$; indeed $V_0=1$ and $V_a\equiv0\bmod p$ for $1\le a\le n$. Over a finite extension write its roots with multiplicity as $\alpha_1,\ldots,\alpha_n$, in any order. They all belong to the maximal ideal. Define
$$
 A_i^*(X)=\prod_{t=1}^i(X-\alpha_t),\qquad
 B_j^*(X)=\prod_{t=n-j+1}^n(X-\alpha_t)\qquad(0\le i,j\le n).
$$
Extend either sequence at larger indices $k$ by $X^{k-n}E_n$. In any leading $m$-square matrix the rows and columns given by these polynomials are lower unitriangular integral changes of the power bases. In particular $\det(\ell(A_i^*B_j^*))_{0\le i,j<m}$ is exactly the original rational principal Hankel determinant. Passage to the splitting field permits use of these integral operations; there is no division by discriminants or averaging order. For every $i+j=n$ one has the simultaneous exact equality
$$
                    \ell(A_i^*B_j^*)=\ell(E_n)=x_0^{-n}y_r/p .       \tag{2}
$$
For $i,j\le n$ with $i+j>n$, the product is $E_n$ times the monic polynomial whose roots, with their indexed multiplicities, are the overlapping roots $\alpha_{n-j+1},\ldots,\alpha_i$. This gives the whole tail in terms of the functional $D\mapsto\ell(E_nD)$, using one and the same basis on each side.

This construction pays the boundary terms in propagating the weighted coefficient. For example, with the direct Toeplitz multiplication by $V$ on each side, at $(1,n-1)$ one gets instead $\ell(E_n)+V_1[ v^{n-1}]VP-V_nP_0$; that discrepancy need not be discarded without a proof. The root factorization gives (2) without requiring such a cancellation.

## The first simple pole and the next two anti-diagonals

For the native sign one has
$$
 P_j\in\mathbf Z_p\ (j<h),\qquad
 pP_h\in\mathbf Z_p^\times,\qquad
 pP_j\in\mathbf Z_p\ (h\le j<2h).                                  \tag{3}
$$
In the inert case the [first Newton and transverse calculation](2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md) gives $pP_h=-c/30\bmod p$ with $c=pU_h$ a unit. For the rest, $P=C T$, $C=W/(AB)$ and $T=(3\theta+5)^{-1}(f_2WA/B^2)$. Below $2h$, $A$ and its inverse only have a possible single denominator, occurring first at index $h$, while $B$ and its inverse are integral. In this interval $3j+5$ is divisible by $p$ only at $j=n$, and there the divided coefficient of $T$ is integral by the preceding calculation (or by (1) and the integral lower terms). Thus $C,T$ are both integral below $h$ and have at most one denominator up to $2h-1$. Products cannot combine two of these denominators below $2h$.

In the split case $P=C T$, $T=(3\theta+7)^{-1}(f_2W/A)$. Now $A,A^{-1}$ and the algebraic $f_2$ are integral, and $B$ has a single denominator first at $h$. The coefficients of $T$ below $2h$ are all integral: the only possible Euler denominator occurs at $n$, where $[v^n](f_2W/A)\equiv0\bmod p$ by the actual ordinary mass and the two-ladder calculation at $s=0$. In particular $T_0=1/7$. Thus
$$
                         pP_h\equiv-(pB_h)/7\ne0\bmod p .
$$
This also proves the other bounds at split primes.

Since $h=n+2$, it follows from (3) and monicity that $\ell(XE_n)$ is integral, whereas $\ell(X^2E_n)$ has valuation exactly $-1$. More generally (in the integral splitting field)
$$
 \begin{array}{ll}
  \ell(A_i^*B_j^*)\ \text{is integral} & (i+j=n+1),\\
  v_p(\ell(A_i^*B_j^*))=-1            & (i+j=n+2).
 \end{array}                                                        \tag{4}
$$
Indeed the lower terms involve only the two integral values $\ell(XE_n)$ and $\ell(E_n)$ in the latter case; one may also use (3) directly on any monic polynomial of degree $h$. This puts the full precision in (2) and the first surviving pole (4) in the same matrix.

## The actual complementary integral block

For $m\le h\le2m-2$ put $L=2m-1-h$ and $s=m-L=h-m+1$. Write the original power-basis matrix $H_m=(P_{i+j})_{0\le i,j<m}$ in its first $s$ and remaining $L$ rows and columns. Every entry touching one of the first $s$ rows or columns is integral, since its index is at most $s+m-2=h-1$. The bottom right block $D$ lies in $p^{-1}M_L(\mathbf Z_p)$. The reduction of $pD$ has a nonzero constant anti-diagonal and is zero below total index $h$; hence $pD$ is invertible over $\mathbf Z_p$. Ordinary integral block row and column elimination gives the exact equivalence
$$
                  H_m\ \sim_{\mathbf Z_p}\ D\ \oplus\
                      (H_s-BD^{-1}B^{\rm t}),                       \tag{5}
$$
where $B$ is the original integral off-diagonal block. In particular the new small block is integral and reduces to the **actual fixed earlier Hankel matrix $H_s\bmod p$**, since $D^{-1}\in pM_L(\mathbf Z_p)$. This is the full conclusion at the first next layer; no determinant lower bound for $H_s$ is assumed.

For example, if $H_s$ is invertible modulo this prime, the entire matrix has exactly $L$ elementary divisors of valuation $-1$ and $s$ of valuation zero. If $H_s$ has nullity $b$ modulo $p$, precisely $b$ elementary divisors of the small block are nonunits (including any zero elementary divisors). Its further layers depend on the full Schur complement in (5). For $h\le2m-3$ the largest index in $H_s$ equals $2(h-m)\le h-3=n-1$, so the small block uses only coefficients strictly before the weighted center. The corner condition (2) does not by itself specify its nullity.

Finally, at split primes there is a useful genuinely low-index column identity for the corresponding undivided exterior. For $J=H_p(t)/H_p(0)$ of degree $d_p=\lfloor p/12\rfloor$, $A=J\bmod(p,v^{h+1})$. Hence $R=f_2W/A$ satisfies
$$
       \sum_{u=0}^{d_p}J_u R_{k-u}=[v^k]f_2W\bmod p\quad(0\le k\le h),  \tag{6}
$$
where a negative-index coefficient is zero. Every simultaneous shift staying within this window gives the corresponding exact column relation on the pair of fixed series $R,f_2W$. For $T=(3\theta+7)^{-1}R$ the factor $3k+7$ at $k=n$ must be retained before reduction. In particular (6) is an unconditional two-series relation, while (2) is a higher-precision scalar relation and (5) identifies the smaller matrix on which a further rank improvement must be proved. Identifying these ranks for infinitely many primes, or establishing nonvanishing of the original endpoint for infinitely many primes by another method, remains open.