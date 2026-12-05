# R39. Reciprocal completion and a scalar Cauchy term for the two complete ordinary marked readings

**Proved intermediate result.** The fixed arithmetic objects are the two original curves and their usual local conditions. The formula below identifies their full ordinary fourth-divisibility scalar with the coefficient of a Cauchy matrix. The required comparison with a single characteristic-zero matrix across primes is still open.

Let $p=4n+1=\pi\bar\pi$ be a sufficiently large good split prime, with $\pi$ connected on $E_1$. Take $U=(1+i)t$, $X=U^4$, $B(X)=\sum b_jX^j,\ b_j=(1/2)_j/(j!(4j+1))$, $W=B^{-1}$. For each $d=137,219$ retain the complete [R3 old list](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md) and put $F(X)=\sum_b\gamma_b u_b/(1-16u_b^4 X)$. With the $Y$ of R3, $X=Y^4/16$ after fourth-root projection. Thus $H_{d,p}=[X^n]F(X)B(X)^{-p}$ is precisely $-2\,16^n d^{p/2}c_p(d)$. The scalar is a unit times the original at the chosen place. $F(0)=0$ follows from [the central vanishing in R4](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md). $F'(0)\ne0$ follows from R19's first nonzero Taylor coefficient and the triangular parameter change with zero constant.

## An exact reciprocal completion at four digits

Define $A_n=\sum_{0\le j<n}b_jX^j$, $P_n=A_n(X)-X^{2n}A_n(1/X)$. This rational polynomial has coefficients integral at $p$; it is antireciprocal of degree $2n$ and constant one. Exactly in characteristic zero,
$$
 H_{d,p}=[X^n]F(X)P_n(X)^{-p},
$$
because the two denominators agree in degrees strictly below $n$. To keep the shifted coefficients as well put $a_n=(1/2)_n/n!$. For $1\le j<n$ set
$$
 T_j(z)=\frac{((1+z)/4)_j}{((3+z)/4)_j(4j+z)},\quad
 R(X)=\sum_{j\ge1}T_j'(0)X^j.
$$
Then $b_{n+j}+b_{n-j}=a_n(T_j(p)-T_j(-p))\equiv2p a_nT_j'(0)\pmod{p^3}$: the denominators in the Taylor expansions at zero are units through this whole interval. The unreflected central coefficient is $b_n=a_n/p$. Hence for $0\le j<n$,
$$
 [X^{n+j}]B^{-p}\equiv [X^{n+j}]P_n^{-p}
      -a_n[X^j]B^{-p-1}(1+2p^2R)\pmod{p^4}.
$$
Indeed, write $B=P_n+X^nE$ modulo $X^{2n}$ and expand once; a second high occurrence would have degree at least $2n$.

Let $L=[\log B]_{<n}$, $V_k=\sum_\rho\rho^k$ over the inverse roots of $P_n$, counted with multiplicity, so $[X^k]\log P_n=-V_k/k$. Put $E=\exp(-pL)$, interpreted coefficientwise on the stated segment. Uniformly for $0\le j<n$ one obtains
$$
 [X^{n+j}]F B^{-p}-[X^{n+j}]FE
   +a_n[X^j]FB^{-p-1}(1+2p^2R)
 \equiv p\sum_{v=0}^j[X^v]FB^{-p}\,\frac{V_{n+j-v}}{n+j-v}\pmod{p^4}.
$$
This keeps all the quadratic and cubic log terms: there is at most one log of degree at least $n$. For the overflow without $F$, $[X^{n+j}]E\equiv [X^{n+j}](p^2L^2/2-p^3L^3/6)$; the two positive-shift Hankel sequences carry degrees at most $n-2$ and $2n-3$. The formula at $j=0$ places the entire original scalar in the low part, since $F(0)=0$. For $j<n$, $V_j=-j[X^j]\log B$ when $j>0$, whereas $V_0=2n$ and $V_{-j}=V_j$.

For $s=X+X^{-1}$, $\overline{P_n}=X^n(X^{-1}-X)S(s)$ and
$$
 4(s^2-4)S'(s)+4sS(s)=a_n-(s-2)^n\quad\text{in }\mathbf F_p[s].
$$
Indeed $(4X\partial_X+1)\overline{P_n}=(1-X)^{2n}-a_nX^n$. Roots away from $s=\pm2$ have multiplicity at most two. In characteristic zero all $2n$ roots of $P_n$ are simple on the unit circle: $A_n$ has no zero in its closed disk since $\sum_{j\ge1}b_j=B(1)-1\le\pi/2-1<1$; $X^{2n}A_n(1/X)/A_n(X)$ is a finite Blaschke product of degree $2n$ with strictly increasing boundary phase. Thus $\sum_{\epsilon,\delta=\pm1}V_{n+\epsilon i+\delta j}$ is a weighted bilinear Gram on the $n+1$ roots modulo inversion. Its weights involve $\rho^n$; no positive-definiteness is asserted. In the shifted formula just proved one must have $\max i+\max j<n$; the smaller index set therefore has at most $\lfloor(n+1)/2\rfloor$ distinct nonnegative labels. This Gram bound by itself supplies no rank deficit for that window.

## The original digit as a rational function of the Frobenius difference

Use [R29 (2), (8), (9) and its normalized Cox multiplication](R29-fixed-hypergeometric-series-for-both-original-negative-moments.md), namely $A(U)=L_\pi(U)=U P_\pi(X)/Q_\pi(X)$ and $B_f(U)=U^p$, with $P_\pi=X^n+\pi A_\pi$, $Q_\pi=1+\pi X^n A_\pi(1/X)$. Define the exact rational function
$$
 J_\pi(X)=\frac{A(U)-B_f(U)}{\pi U}
       =\frac{A_\pi(X)-X^{2n}A_\pi(1/X)}{Q_\pi(X)},\qquad J_\pi(0)=1.
$$
The fixed elliptic logarithm $U B(U^4)$ gives $P_\pi/(\pi Q_\pi)=B(X)/B(\Phi_\pi X)$, where $\Phi_\pi X=A(U)^4$. In the strict truncation modulo $X^n$, the left equals $J_\pi$ and $\Phi_\pi X\in\pi^4 X\mathcal O_\pi[X]/X^n$. All coefficients of $B$ used there are integral. Raising to power $-p$ gives
$$
 H_{d,p}\equiv [X^n]F(X)J_\pi(X)^{-p}\pmod{\pi^5}.
$$
At an actual old mark $P$ the unit coordinate $U_P$ has $A(U_P)=U_{\sigma P}$, so $J_\pi(U_P^4)=(U_{\sigma P}/U_P-U_P^{p-1})/\pi$. At every such disk $A(U(P+z))=U(\sigma P+\pi z)$ in the invariant local parameter; Taylor coefficients of order $<p$ use unit factorials. The old point values and these low jets compare the two true maps, with no assertion that $J_\pi(U_P^4)$ is a unit. The roots of its numerator record the actual coincidences $A(U)=U^p$ away from $U=0$. Its numerator is Gaussian antireciprocal and reduces to $\overline{P_n}$, by R29 (9). The characteristic-zero unit-circle claim above is for the rational completion $P_n$.

## A full-rank scalar Cauchy term at the original central residue

Take row and column labels $a_i,b_j$ with $a_i,b_j,b_j-a_i$ units at the place and $C_c(v)=(c-v)^{-1}$. As rational functions,
$$
 \frac{C_{a_i}(A)-C_{b_j}(B_f)}{b_j-a_i}
 = C_{a_i}(A) C_{b_j}(B_f)
   +\frac{\pi U J_\pi(X)}{b_j-a_i}C_{a_i}(A)C_{b_j}(B_f).
$$
Apply $\mathcal R(g)=\operatorname{Res}_{U=0}F(U^4)g(U)\,dU/(U^{p+1}J_\pi(U^4)^{p+1})$. The second summand gives
$$
 \frac{\pi H_{d,p}}{a_i b_j (b_j-a_i)}\pmod{\pi^5}.
$$
In fact $B_f=U^p$ contributes only its constant on the $p-1$ index; in $A=\pi UJ_\pi+U^p$ only powers divisible by four survive the projection. The first possible nonconstant power is four and its scalar is in $\pi^4$. The first product gives $\pi H_{d,p}/(a_i^2 b_j)\pmod{\pi^5}$, since at index $p$ the required powers have degree $1\bmod4$, and the $U^p$ contribution is killed by $F(0)=0$. Therefore the complete left side at the original point is
$$
 \frac{\pi H_{d,p}}{a_i^2(b_j-a_i)}\pmod{\pi^5}.
$$
Here the Cauchy matrix has full rank for distinct disjoint labels in the residue field. These identities do not yet produce a fixed global matrix with a short-support rank bound under infinite usual primary group. In the global residue theorem the actual additional poles $A(U)=a_i$, $U^p=b_j$, the old marked poles, the coincidences, and infinity must all be accounted for. Clearing all row/column evaluation poles by one polynomial spends its complete degree at the poles of $A$. Reducing the poles by Cartier does not by itself reduce the rank of the bilinear jet functional: at a simple root, $[z^{p-1}](h(z)r_i r_j)$ has rank $p$ on $k[z]/z^p$ if $h(0)\ne0$. Any further low-rank assertion needs the actual restricted trial functions and all the endpoint residues.