# R1: Exact native truncation of the full ground sequence at inert prime indices

**Proved intermediate identity; neither Sha endpoint is proved.** For the two original curves use the original fixed marked germs and sequence of [R305](../../Astra-ShaPair-053b0974-20261205/results/R57-three-hundred-fifth-supplement-the-witt-polynomial-parts-and-a-fixed-sequence-for-the-original-second-mixed-digit.md), mathematical commit 4ca6e88d552ce8c21d855b55e2603dba2dddc2ce. Unlike the characteristic-p Witt polynomial formula there, the identity below is exact in characteristic zero at each inert prime index, hence permits arbitrary precision of the same ground sequence. It does not give higher precision of its comparison with the original Gaussian digit. The full R305 proof was read, as were the relevant parts of R307, R309, R312, R313 and current R323 handoff; complete repository priority remains unaudited.

Write $p=4n-1$, $n\ge2$, $D=d^2$ for $d=137,219$, $\Delta=1-Ds$. Let $A,B,C$ be precisely $A_*,B_*,C_*$ of R305, so $A=O(s)$ and $B,C$ are regular. All are integral at sufficiently large good study primes by the fixed old cover. Retain the original
$$F=\sum_{j\ge0}\frac{\binom{2j}{j}D^j}{4^j(4j+1)}s^j,\qquad
Z=-\sum_{j\ge0}\frac{\binom{2j}{j}D^j}{4^j(4j-1)}s^j.$$
Use $Z_n=[s^n]Z$ and $Z^\circ=Z-Z_n s^n$.

Define the native degree-$n-1$ polynomial $H_0$ by
$$H_0=\sum_{j=0}^{n-1}a_j s^j,\quad a_0=1,\quad
a_j=D\frac{4j-1}{4j+1}a_{j-1}.$$
Define $c=D a_{n-1}/(p+2)$ and
$$T_p(s)=\sum_{m=0}^{n}D^m\left(\prod_{r=1}^m\frac{p+4r}{p+4r+2}\right)s^m,\quad Q=(\Delta H_0)^{-1}.$$
Here the empty product is one; $c$ is a study unit. Finally let
$$V=A Z^\circ-sB/\sqrt\Delta,\qquad
U=A((Z^\circ)^2+1)-2s Z^\circ B/\sqrt\Delta+2sC.$$
Both are $O(s)$.

**Exact formula.** With $S_n$ the full sequence of R305, including its logarithmic correction,
$$
\begin{aligned}
S_n={}&[s^{2n}](UQ)-pc[s^n](UQ\,T_p/H_0)\\
&-\frac{pZ_n}{2}\sum_{j=1}^{n-1}
          \frac{[s^{n-j}](VQ)\,[s^j]Q}{j}.
\end{aligned}\tag{1}
$$
All three terms on the right are integral at $p$ outside the fixed exclusions; the formula uses the actual complete weighted old germs. For the second term modulo $p^2$, one may replace $T_p$ by $\sum_{m=0}^n (1)_m D^m s^m/(3/2)_m$ where $(a)_m$ is the rising factorial. No formal transcendental logarithm or inverse period remains in (1). The $Z^\circ$ coefficients needed there are only its integral finite prefix. In particular the entire order-$p$ correction from truncating the native period is a single linear convolution, not a new independent logarithmic row.

## Proof

The fixed period satisfies $(4s\partial_s+1)F=1/\sqrt\Delta$. Put $H_\infty=F/\sqrt\Delta$. It obeys
$$4s\Delta H_\infty'+(1-3Ds)H_\infty=1,$$
and its coefficient recurrence is exactly the one defining $a_j$, continued indefinitely. For $0\le j\le2n$, every denominator $4j+1$ is a unit: the first positive multiple of $p$ occurs at $j=(3p-1)/4>2n$. The only factor $4j-1$ divisible by $p$ in that range is at $j=n$. Thus $a_{n-1}$ is a unit, $a_n=pc$, and iterating the recurrence gives the **exact** identity
$$H_\infty=H_0+pc s^nT_p(s)\pmod{s^{2n+1}}.\tag{2}$$
All coefficients of $T_p$ are integral since $p+4r+2$ is prime to $p$ for $1\le r\le n$. Its reduction follows directly from the ratio $2r/(2r+1)$.

Let $G=\sqrt\Delta H_0$. From (2), in degrees at most $2n$ the two inverse periods differ by the linear term
$$1/(\sqrt\Delta F)=Q(1-pc s^n T_p/H_0+(pc s^n T_p/H_0)^2)\pmod{s^{2n+1}}.$$
Because $U,V=O(s)$, the squared term cannot contribute to degree $2n$ in $U/(\sqrt\Delta F)$ or to degree $n$ in $V/(\sqrt\Delta F)$. Moreover $\log F-\log G=O(s^n)$ exactly as formal series in characteristic zero, so the degree-$n$ coefficient of $V\log F/(\sqrt\Delta F)$ is exactly that of $VQ\log G$.

R305 defines $J=(AZ-sB/\sqrt\Delta)/(\sqrt\Delta F)$, $H_*=(A(Z^2+1)-2sZB/\sqrt\Delta+2sC)/(\sqrt\Delta F)$ and $j_i,h_i,l_i$ as the coefficients of $J,H_*,J\log F$. The removal of the sole indicated zeta coefficient changes $J$ by $Z_n s^n A/(\sqrt\Delta F)$, of order at least $n+1$; thus $j_n,l_n$ remain unchanged. In $H_*$ the removal changes degree $2n$ by exactly $2Z_n j_n$, with the squared zeta term vanishing because $A(0)=0$. It follows as a characteristic-zero identity, without requiring the previously proved $j_n\equiv0\bmod p$, that
$$S_n=[s^{2n}]\frac{U}{\sqrt\Delta F}-2pZ_n[s^n]\frac{V\log F}{\sqrt\Delta F}.\tag{3}$$
Equations (2) and (3) already give the first two terms in (1) and the remaining term $-2pZ_n[s^n](VQ\log G)$.

The exact truncated recurrence gives
$$4s\Delta H_0'+(1-3Ds)H_0=1-pD a_{n-1}s^n.$$
Consequently
$$4s(\log G)'=(1-pD a_{n-1}s^n)Q-1.$$
For $1\le j<n$, this says $[s^j]\log G=[s^j]Q/(4j)$. Since $VQ=O(s)$ and $\log G$ has zero constant, precisely these coefficients suffice for the degree-$n$ product. This gives (1).

For the integrality assertion the only possible denominator of $Z$ divisible by $p$ in degrees at most $2n$ is at $j=n$, so $Z^\circ$ is integral in this window. The prefactor $pZ_n=-\binom{2n}{n}D^n/4^n$ is integral (in fact a unit), all $1\le j<n$ are study units, and $H_0$ and $\Delta$ have unit constant. The old germs, their products with $\Delta^{-1/2}$ and all terms of (1) are therefore integral in the chosen study field. This proves every assertion of the formula.

## Native lift versus the characteristic-p algebraic primitive

There is a possible precision trap in replacing the native $H_0$ by the binomial lift of the actual algebraic primitive. Put $k=n-1$ and
$$H_b=\sum_{j=0}^k b_j s^j,\qquad
b_j=(-D)^j\binom{2k+1}{k-j}/\binom{2k+1}{k}.$$
The ratio $b_j/b_{j-1}=-D(k-j+1)/(k+j+1)$ reduces to the ratio for $a_j$, so $H_b\equiv H_0\bmod p$, as required for the primitive $r=w\sqrt\Delta H_b$ on the special fiber. But in characteristic zero the error in the ODE is
$$[s^j](4s\Delta H_b'+(1-3Ds)H_b)
=-p\,2jD b_{j-1}/(k+j+1),\quad 1\le j\le k+1,$$
with $b_{k+1}=0$. This follows by substitution and expansion of the numerator, and all higher coefficients vanish. Thus the two lifts cannot be interchanged for free at precision $p^2$. Formula (1) uses the native $H_0$ throughout.

## Scope and actual original interface

The sole implication to the original groups here remains the published R305/R302 comparison $2K_{2p,3}\equiv S_n\bmod p$, followed by the original usual Kummer bound. We have not shown that (1) is nonzero modulo $p$ for any new study prime or that its order-$p$ correction detects a deeper Gaussian digit. R307's characteristic-zero nonzero and denominator estimates and R312's high-index comparison keep their existing priorities; (1) concerns the exact ground coefficient only. In particular (1) neither recovers the original central order nor supplies infinitely many primes of bounded original valuation. No outside conjecture or numerical evidence is used.

Repository rules were re-read by API after a transient 403; actual native clones failed at DNS for both repos. The full active #85 handoff through R323, #84 and #86 handoffs, all nine issue titles/bodies as returned by search and latest #84/#85/#86 comments were inspected. Full historical/other session and private source audit and the requested independent subagent review were not completed. The mathematical reduction is intended as a small exact intermediate result, not a priority claim over uninspected files.
