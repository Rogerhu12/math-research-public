# One centre for both full derivative traces

Use the original $g=N/D\in\mathbb Q(z)$ in reduced form, scaled so $D(0)\ne0$, $N(0)=0$. Write $n_0=\deg N$. We work at sufficiently large good split primes with $p=6h+1$, over the selected completion $K_{\mathfrak p}=\mathbb Q_p$, with $\pi\bar\pi=p$. All coefficients of $N,D$ and $D(0)^{-1}$ are then integral. We use $W,t,z,S_k=(W/t)^k$ and the Eisenstein polynomial $\Psi_\pi(z)$ of nonzero formal kernel points modulo $\mu_6$ from [the two Hermite centres](2026-12-05-two-hermite-centres-for-the-original-fourth-digit.md). Set
$$
 P_k=(S_k/D)\bmod\Psi_\pi^{\,k+1},\quad \deg P_k<(k+1)h,\qquad F_k=t^k N P_k,\quad k=2,3.
$$
The remainders are in $\mathbb Z_p[z]$ by distinguished division. At a nonzero kernel point $P$, the first $k$ jets of $F_k$ agree with those of $W^kg$, as their difference is a multiple of $\Psi_\pi^{k+1}$ on the formal disk. The $k$th derivatives at $O$ are zero since $N(0)=0$. Thus $C_k=\sum_{P\in E[\pi]}D_{\varpi}^k F_k(P)$ are exactly the traces defined by the genuine $W^kg$ on the formal kernel, and agree modulo $p^5$ with the rational approximants in the two-derivative note, where $D_{\varpi}$ is dual to $\varpi=dx/(2y)$. The distribution formulas with these $\mathbb Q_p$-coefficients follow by linearity in the finite polynomial coefficients from their characteristic-zero algebraic versions.

Put $\beta_j=(2/3)_j/j!$, $\Phi(\xi)=(1-\xi)^{-2/3}$ and $L(\xi)=\sum_{j\ge0}\beta_j\xi^j/(2j+1)$. For any $B\in E[2]\setminus\{O\}$ set $\chi_2=x(\pi B)^2/x(B)^2$, independent of $B$ and a unit. Then
$$
 \frac{9C_2+4C_3}{18\pi^4\chi_2}
 \equiv 
 \mathcal J_p=\operatorname{CT}_\infty\left(
  N(z)P_2(z)L(1/z)+\frac43(1-z)N(z)P_3(z)\Phi(1/z)\right)
 \pmod{\pi}.
 \tag{1}
$$
Both sides can have valuation $-1$. By [the two pure derivative traces](2026-12-05-two-pure-derivative-traces-at-the-original-conductor.md), the sufficient gate for the original curve is precisely $v_{\mathfrak p}(\kappa)<4\Longleftrightarrow v_{\mathfrak p}(\mathcal J_p)<1$.

The only poles of $F_k$ are on $E[2]\setminus\{O\}$, over $z=\infty$, where $t$ has a simple pole and $z$ a double pole. The bound for $F_2$ is $a_2\le 2+2(n_0+3h-1)=p-1+2n_0$, and the one for $F_3$ is $a_3\le 3+2(n_0+4h-1)=8h+1+2n_0$. Both are $<2p-1$ for all sufficiently large $p$. Negation fixes each of these points and $z$, and negates $t$, so only even principal powers occur for $k=2$ and only odd for $k=3$. For the coefficient $u_{B,j}=\operatorname{Res}_B w_B^{j-1}F_k\varpi$ of the pole of order $j$, use an integral parameter. The coefficients of the primitive $w_B$ of $\varpi$ lose at most one $p$ per extra $p-1$ degrees beyond its initial degree one, by termwise integration. Thus $u_{B,j}$ loses at most $\lfloor(a_k-j)/(p-1)\rfloor$ powers of $p$. The evaluated kernel $Z_j=(-1)^{j-1}D_{\varpi}^{j-1}Z/(j-1)!$ loses at most $\lfloor(j-1)/(p-1)\rfloor$, including after $k$ further unnormalized derivatives; $D_{\varpi}Z$ and its derivatives are integral at the indicated nonzero integral points. Together the loss is at most one. At $j=1$ with derivatives the latter assertion uses $D_{\varpi}Z$, independent of any additive constant. Differentiation kills the constant in the partial-fraction expansion. The distribution sum with the factor $\pi^{j+k}$ therefore kills all $j\ge4$ in $C_2$ and all $j\ge3$ in $C_3$ modulo $\pi^5$. Since $Z_4(-P)=x(P)^2$ and $D_{\varpi}Z_j=-jZ_{j+1}$, the surviving terms are
$$
 C_2\equiv6\pi^4\chi_2\sum_B x(B)^2 u_{B,2}(F_2),\qquad
 C_3\equiv-6\pi^4\chi_2\sum_B x(B)^2 u_{B,1}(F_3)\pmod{\pi^5}.
$$

At each of the three $B$ take $\xi=y^2/17=1/z$. The local identities $x^3=x(B)^3(1-\xi)$, $\varpi=dy/(3x^2)$ yield
$$
 3x(B)^2 w_B=y L(\xi),\qquad x(B)^2/x^2=\Phi(\xi).
$$
Also $t^2y\varpi=-dz/(6z)$ and $t^3x^2\varpi=(1-z)dz/(6z)$. Sum the residues on the degree-six quotient, with total ramification multiplicity six over infinity and $\operatorname{Res}_{\infty}f\,dz/z=-\operatorname{CT}_\infty f$. The two residue sums are respectively $\tfrac13\operatorname{CT}_\infty NP_2L(1/z)$ and $-\operatorname{CT}_\infty(1-z)NP_3\Phi(1/z)$. This gives (1).

Only the coefficient at $j=3h$ in the $L$ term can require two digits of $P_2$. Indeed $\deg NP_2\le3h+n_0-1$, $\deg(1-z)NP_3\le4h+n_0$, both less than $p$ for sufficiently large $p$, and $\beta_j\in\mathbb Z_p$ there. Among the denominators $2j+1$, only $j=3h$ gives $p$, and $\beta_{3h}$ is a unit. Put $F=NP_2$, $G=(1-z)NP_3$, writing subscripts for polynomial coefficients, extended by zero. As $\beta_j\equiv(-1)^j\binom{4h}{j}\pmod p$ up to $j<p$, (1) has the explicit integral readout
$$
 p\mathcal J_p\equiv
 \beta_{3h} F_{3h}
 +p\!\!\sum_{\substack{0\le j\le4h\\j\ne3h}}
   (-1)^j\binom{4h}{j}\frac{F_j}{2j+1}
 +\frac{4p}3\sum_{j=0}^{4h}(-1)^j\binom{4h}{j}G_j
 \pmod{p^2}.
 \tag{2}
$$
Modulo $p$, the first coefficient is $\beta_{3h}[z^{3h}](gS_2)$ since $\Psi_\pi^3\equiv z^{3h}$ and $N(0)=0$. For its extra digit, if $b_i=[z^i](S_2/D)$, $A_\pi=(\Psi_\pi-z^h)/\pi$ and $B(z)=\sum_{i<h}b_{3h+i}z^i$, the formula for the distinguished remainder gives
$$
 F_{3h}\equiv[z^{3h}](gS_2)-3\pi[z^h]\big(N\,A_\pi B\big)\pmod{\pi^2}.
$$
Truncation inside the second term preserves the stated coefficient because $N(0)=0$. The explicit first lift in the two-centres note gives $A_\pi\bmod\pi$. Thus (1) eliminates every old-pole Frobenius quotient, with its old-conductor ray action, from the complete fourth-digit test. The moving positive coordinate and Hermite condition survive in (2).