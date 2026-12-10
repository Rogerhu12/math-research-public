# The sharp degree cost for reducing the common denominator of the marked horizontal window

Let $f_+,f_-,f_0$ be the three actual marked horizontal quotients of the [coefficient-$225$ calculation](2026-12-10-the-exact-half-factorial-cost-of-the-opposite-horizontal-denominators-at-the-original-cm-point.md). Put $c_+=1$ and $c_-=c_0=1/2$. Write $D_v(N)$ for the least positive rational integer making all Taylor coefficients of $v$ through $N$ integral. For $1\le d\le N/10$ there exists one nonzero polynomial $Q\in\mathbf Z[t]$ with $\deg Q\le d$ and $\log\max|Q_i|\ll N$ such that, simultaneously for the three rows,
$$
                  \log D_{Q f_i}(N)
                    =c_i N\log(N/d)+O(N).                         \tag{1}
$$
The lower inequality holds for **every** nonzero integer polynomial of degree at most $d$ with $\log\max |Q_i|\le C N$, with error $O_C(N)$. The upper polynomial is primitive at every study prime $N/2\le p\le N-2$. At such primes its coefficients need not have unit constant term. Nevertheless one recovers the actual marked coefficient at $p$ or $p+2$ using the upper polynomial and its product through at most $N+4d$, for which the same upper bound holds. All implicit constants are independent of $d,N$.

For example $d=\lfloor N/\log N\rfloor$ gives $c_iN\log\log N+O(N)$ in all three cases. An exponential bound for the full common denominator with a multiplier of exponential coefficient size requires degree bounded below by a positive multiple of $N$. At proportional degree the [geometric period multiplier](2026-12-10-exponential-coefficient-windows-with-the-original-horizontal-study-residues.md) can moreover preserve the three marked readouts directly.

## A polynomial subject to all small-prime orbit conditions

Set $L=N+4d$. Work over the fixed number field $F$ of the marked periods. Remove its ramified primes and the fixed bad primes of the integral charts. For each good $q\le d$ and each place $v\mid q$, let $\Delta_{q,v}$ be the monic distinguished polynomial in the integral marked parameter $t$ for the whole first local CM orbit. It has degree $e=q-\chi_K(q)$, distinct roots of valuation $1/e$, and integral coefficients in $F_v$. Indeed the marked periods are defined over $F_v$, with their true first factor $y$ at a split prime and $Y_0$ at an inert prime. The set of all roots at this first radius is stable over $F_v$. Equivalently take the complete subset of roots of the global first-orbit class polynomial at that radius belonging to the period denominator. The roots in the integral deformation charts and their identification with the marked CM points were proved in the [exact pole theorem](../results/R1615-exact-pole-lattices-for-signed-cm-traces-at-every-depth.md). Integral invertible parameter changes preserve these assertions.

Inside $\mathbf Z[t]_{\le d}$ impose the additive local condition
$$
             Q\bmod\Delta_{q,v}^3\equiv 0\pmod {q^{h_q}},
              \qquad h_q=\lceil L/e\rceil+1 .                     \tag{2}
$$
The left side is the polynomial remainder. Because the divisor is monic and integral, it gives a homomorphism into the module of $3e$ coordinates over $\mathcal O_v/q^{h_q}$. No surjectivity or rationality of its individual geometric roots is required. The simultaneous lattice of (2) therefore has index of logarithm at most
$$
 3[F:\mathbf Q]\sum_{q\le d} e h_q\log q \ \ll\ (L+d)d.
$$
Here we used $\sum_{q\le d}\log q\ll d$. Taking integer coefficient vectors in a box of side exceeding the index to the power $1/(d+1)$, two have the same image. Subtract to obtain a nonzero $Q$ of the stated degree and logarithmic coefficient bound $O(N)$. Divide out the entire part of its ordinary integer content supported outside the small primes in (2). This does not change any imposed condition, and ensures that $Q$ is primitive at every larger prime.

At a small prime write, by monic division, $Q=\Delta^3 V+q^{h_q}R$ with $V,R$ integral. Use the original inverse horizontal bounds $\lfloor n/e\rfloor$ in degree $n$ for the inverse factors of each $f_i$. Thus the second summand pays no inverse loss through $L$. For the first summand divide the denominator factor by $\Delta/\Delta(0)$. Its next zero has valuation at most $1/(q(q-1))$, as do the first zeros of any other denominator remaining in the row. This follows from the Serre–Tate logarithm at a split prime and the even and odd Gross–Hopkins polygons at an inert prime. The normalized analytic quotient has unit constant. Its inverse of any fixed power has coefficient loss at most $\lfloor n/(q(q-1))\rfloor$, by the Newton polygon or the closed-disk Gauss norm before the next zero. Extra powers of the integral polynomial are harmless. The cost of the remaining numerators $GW,GWY_0,GWy$ for the entire window, summed over all primes, is $O(L)$ by the geometric period estimate. Thus the small-prime inverse cost is $O(L)$ since $\sum_q\log q/(q(q-1))$ converges. The finitely many excluded places also cost $O(L)$.

At $q>d$ the multiplier is integral and we use the original bounds. The single-type sums over $d<q\le L+1$ of $\log q/(q-\chi_K(q))$ are $\tfrac12\log(L/d)+O(1)$ with a uniform constant, by the prime number theorem in the two fixed classes modulo three and partial summation. For $f_+$ both types occur. For $f_-$ only the split type contributes a leading sum; for $f_0$ only the inert type does. Consequently the upper bound through $L$ is $c_iL\log(L/d)+O(L)=c_iN\log(N/d)+O(N)$, since $d\log(N/d)=O(N)$. The archimedean size of every transformed coefficient through $L$ is at most exponential in $N$ by the same bound on $Q$ and the fixed complex analytic radii.

## The lower bound from the marked boundary

Let now $Q$ be arbitrary as in the lower assertion. Write $Q=bQ_0$ with $b>0$ its content and $Q_0$ primitive. The sum of $v_q(b)\log q$ is $\log b=O_C(N)$. At a good $q>d+2$ let $s\le d$ be the least index with $[t^s]Q_0$ a $q$-unit. Set $\varpi^e=q$. Since $\deg Q_0<e$, the reduction of $\varpi^{-s}Q_0(\varpi z)$ consists of the single nonzero monomial $c z^s$. Terms of lower degree have an extra $q$ and all higher terms have strictly greater Gauss valuation.

At each active splitting type the boundary reductions of $\varpi^{-7}f_i(\varpi z)$ are, up to nonzero constants,
$$
                      z^7/(1+\gamma z^e)^r,\qquad \gamma\ne0,
$$
with $r=1$ for $f_+$ and $r=3$ for the active type of $f_-$ or $f_0$. This is where the actual ramified map and its unit initial coefficient enter. Therefore for indices $n=s+7+je$ in the window we have $v_q([t^n]Q_0 f_i)=-j$ whenever $r=1$ or $\binom{j+2}{2}$ is nonzero modulo $q$. At a good $q>3$ the latter condition excludes two successive residue classes at most. Taking a largest admissible $j$ therefore contributes at least $(N-d-7)/e-O(1)$ to the denominator exponent (a negative right side requires no contribution). Summing over active primes $d+2<q\le N+1$ costs $O(N)$ for all the bounded roundings. The loss from replacing $N-d-7$ by $N$ is $O(N)$ uniformly. Subtracting the one cost $\log b$ gives the lower assertion of (1).

## Reading the study coefficient with a nonconstant local pivot

At each study prime in the specified range the polynomial constructed by (2) is primitive. Let $j\le d$ be the least index where it is a unit modulo $p$, and write over $\mathbf Z_p$
$$
                        Q=t^j U+pV,\qquad U(0)\in\mathbf Z_p^\times,
                            \quad\deg V<j .
$$
Take $V=0$ if $j=0$. Over the Laurent series ring modulo $p^4$, its inverse is
$$
                 \sum_{\nu=0}^3(-p)^\nu t^{-(\nu+1)j}
                         V^\nu U^{-\nu-1}.                         \tag{3}
$$
The smallest exponent needed is at least $-4j$. Both types of marked periods and their fixed products or inverses lose at most $n/(p-1)$ in degree $n$. The Abel integral $G$ is integral through $L<7p$: its integral formal argument has order seven, and integration of the elliptic invariant differential can first require a $p$ denominator in degree $p$ of that argument. The Wronskian is an integral unit. Since $L\le1.4N$ and $N\le2p$, the coefficients of $A=p^3f_i$ are integral through $L$ at sufficiently large $p$.

Apply (3) to the polynomial truncation $A_{\le L}$. For a marked $k=p$ or $k=p+2$ through $N$, the coefficient $[t^k]A\bmod p^4$ depends only on $(Q A)_{\le k+4j}\bmod p^4$. These are coefficients of the transformed row $p^3 Q f_i$ in the available window. The original marked coefficient is integral through $k$ by the seventh-order vanishing and the first horizontal pole bounds. Hence division of the recovered coefficient by $p^3$ reads it modulo $p$. There is no assumption of a unit constant term for $Q$ and no unrecorded division by a nonunit.

The optimality in (1) is a height and degree statement about the entire marked Taylor window. The specific residue governing the usual Selmer group remains an individual linear functional on the transformed coefficients.
