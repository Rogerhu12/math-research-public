# R23 — Exact absolute slope of the original signed central diagonal

**Status: proved intermediate result on the original raw central entries. It is not an upper bound for the same original full pivot determinant and does not settle the usual-primary infinitude problem.**

Let $(d,b_0,\ell)=(137,1,137)$ or $(219,3,73)$, retaining the complete original markings, signed Robert unit, and geometric reference of R5 supplement (1). For every sufficiently large inert $p$ put $j=p^h$ and $m=(p+1)p^h$. As $h\to\infty$ the *actual rank-zero reference* satisfies exactly
$$
                 v_p h_{m,m,b_0}=2v_p(j!).                            \tag{1}
$$
Let $r_{d,p}$ be the order at the augmentation origin of the genuine integral signed element $A^{\rm geom}_{d,p}$ of #14 R33. Then there is a constant $c_{d,p}$ such that for all sufficiently large $h$ at that prime,
$$
            v_p h_{m,m,d}=2v_p((p^h)!)+r_{d,p}h+c_{d,p}.             \tag{2}
$$
Here both central entries of positive index are the actual raw $S_{m,m}$. Indeed $2v_p((p^h)!)=2m/(p^2-1)-2/(p-1)$. Hence the central entry of each original curve has exact linear slope $2/(p^2-1)$ in $m$. The entire excess over (1) on this sequence is logarithmic in $m$, including at a prime with infinite usual primary group. In that case the signed order satisfies $r_{d,p}\ge2+\operatorname{corank}\Sha(E_d/\mathbf Q)[p^\infty]$, and its registered even parity gives $r_{d,p}\ge4$ when that corank is positive. The order here belongs to the signed anticyclotomic element and need not be identified with the order of the different R11 function $\mathscr U_d$.

## The genuine reference and a uniformly bounded rescaling

Fix $b_0$ and suppress this subscript through the proof of (1). Use the common square-period model, and write $\lambda=p/(p^2-1)$. In a finite extension take $\xi$ with $v_p(\xi)=\lambda$. Define
$$
            C_{a,b}=\frac{\xi^{a+b}h_{a,b}}{a!b!}\quad(a,b\ge0).
$$
On the entire fixed reference array we have $v_p C_{a,b}\ge-\lambda$. This is the torsion-translate proof of [#53 R8, (7)–(11)](../../Astra-ShaPair-371d49f5-20261204/results/R8-two-variable-inert-divisibility-on-the-unchanged-pivot.md) applied to this reference, as follows. Its (8) gives $\sigma(\xi z)/(\xi z)$ integral of constant one, independent of the markings. For each nonzero reference mark $T$ of order dividing its single fixed $N$ prime to $p$, $G_T=(\sigma_T/\sigma)^N$ is the algebraic function with divisor $N([T]-[O])$ and leading Laurent coefficient one. The same (9)–(10), excluding finitely many fixed marking primes, make $\sigma_T(\xi z)^{\pm1}$ integral. In the finite sum (11) the integer weights of the complete reference sum to zero. Thus $\xi H_{b_0}(\xi u,\xi z)$ is integral coefficientwise. No interchange of a ramified distribution with an unknown local period is involved.

R5 supplement verifies both the original geometric transposition up to units on this reference and that $h_{0,0}=f_{b_0}(O)$ is a unit outside a fixed finite set. For clarity, the rank-zero divisors are the full signed convolution for $b_0=1,3$. Their Gaussian Fourier calculation is the one in R70 (4) with $\chi_{-4}(b_0)\chi_{b_0}(8)=1$. For each even total degree the multiplier on interchanging the two indices has valuation zero at all the study primes. The reference is a fixed geometric principal divisor and its corresponding $H_a$, all their $D$-derivatives, and the iterates of $\Theta=(D^p-\eta L)/p$ on them are integral on the open of R5/R11. Here $D=\mathcal D$, $\eta$ is the unramified unit lift from R5 and $LH_a=aH_{a-1}$.

For any $A,B,J\ge0$, the exact binomial expansion in R11, including the two displayed factorials, is equivalent to
$$
 \frac{C_{A+J,B+pJ}}{R_{J,B}}
       =\sum_{v=0}^J\binom Jv P_{v,A,B},
 \quad
 R_{J,B}=\frac{\eta^J\xi^{(p+1)J}B!}{(B+pJ)!},                       \tag{3}
$$
$$
 P_{v,A,B}=\frac{\xi^{A+B}(p/\eta)^v}{(A+v)!B!}
                   (\Theta^vD^BH_{A+v})(O),
 \qquad P_{0,A,B}=C_{A,B}.                                             \tag{4}
$$
There are two estimates on the same summands. Direct integrality in (4) and $v_p(n!)\le n/(p-1)$ give
$$
             v_p P_{v,A,B}\ge \frac{p-2}{p-1}v-\frac{A+B}{p^2-1}.  \tag{5}
$$
Expanding $p^v\Theta^v=(D^p-\eta L)^v$ in (4), using the exact lowering factor $(A+v)!/(A+t)!$, gives identically
$$
 P_{v,A,B}=\sum_{t=0}^v(-1)^{v-t}\binom vt\eta^{-t}
        \frac{(B+pt)!}{B!\xi^{(p+1)t}} C_{A+t,B+pt}.                   \tag{6}
$$
For the factorial quotient in (6) we have the lower valuation $-s_p(t)/(p-1)$ after the $\xi$ power, since $(B+pt)!/B!$ is a multiple of $(pt)!$ and $s_p(pt)=s_p(t)$. These estimates apply to moving $A,B$.

## Two shifts through the interior of the true reference array

First put $A=B=0$, $J=j=p^h$ in (3). The $v\ge1$ terms in the original unscaled expansion of $\eta^{-j}h_{j,pj}/j!$ are all divisible by $p$, since each has factor $(p/\eta)^v/v!$ times an integral binomial and integral geometric evaluation. Its constant term $h_{0,0}$ is a unit. Thus $v_p C_{j,pj}=1/(p-1)$, by $v_p((pj)!)=(pj-1)/(p-1)$. The true transposition yields $v_p C_{pj,j}=1/(p-1)$.

For the second shift use $A=pj$, $B=j$, $J=j$. The sum in (3) is $C_{A,B}$ plus an error of valuation strictly greater than $1/(p-1)$, for all large $h$. To prove this, for $v>2j/(p-2)$ apply (5), since $A+B=(p+1)j$. It gives $v_pP_{v,A,B}>j/(p-1)$; the outer binomial is integral.
For $1\le v\le 2j/(p-2)$ we have $v<3p^{h-1}$ and $v<j$ when $p\ge7$. In (6) at $t=0$, $\binom jv$ is divisible by $p$ and the remaining factor is simply $C_{A,B}$. For $t\ge1$ use
$$
  v_p\left(\binom jv\binom vt\right)
  =v_p\left(\binom jt\binom{j-t}{v-t}\right)\ge h-v_p(t).
$$
Indeed $\binom{p^h-1}{t-1}$ is a unit by Lucas. If $u=v_p(t)$, then $u\le h-1$ and $t/p^u<3p^{h-1-u}$. Its leading digit is at most two above the final $h-1-u$ digit positions. Consequently $s_p(t)\le2+(h-1-u)(p-1)$. The true bound $v_p C_{A+t,B+pt}\ge-\lambda$ and (6) now show that each such contribution including the outer binomial has valuation at least
$$
                       1-2/(p-1)-\lambda>1/(p-1)
$$
for $p\ge7$. This checks the possible large carries in both directions; an entrywise congruence with an absolute, constant number of digits before factorial scaling would not suffice for this shift.

The $v=0$ term in (3) therefore controls its valuation exactly. Also $v_p R_{j,j}=1/(p-1)$ because $s_p(j)=1$ and $s_p((p+1)j)=2$. This gives $v_p C_{m,m}=2/(p-1)$. Restoring $m!^2$ and $\xi^{2m}$ yields (1) by Legendre's formula.

## The signed absolute reading

Return to the specified original $d$. [R5 supplement (1)](R5-supplement-signed-diagonals-and-noncentral-congruences.md) establishes
$$
              C\, h_{m,m,d}=A^{\rm geom}_{d,p}(\vartheta^m)h_{m,m,b_0}
$$
with the complete reference at its actual primitive conductor. Its proof uses the original R69 factor $-4m! A_\Lambda^{-m}\alpha_a^{m+1}/(\beta\bar\alpha_a^m)$ on each source and the exact R33 factor $C\sqrt\ell\,\ell^{-m}(R_m^\theta)^2$ with the fixed good twist comparison. The reference and target use their respective complete markings; no new Euler factor is inserted or discarded here. The finite-mark constant $C$ is a unit outside a fixed finite exceptional set. In particular (1) proves the reference on these weights is nonzero.

On the true signed one-dimensional Iwasawa algebra this scalar is nonzero, integral and has finite order $r_{d,p}$ at augmentation, by the signed comparison and finiteness of the order used in R5 supplement and #17 R16. Choose a topological anticyclotomic generator with $y=\vartheta(\gamma)\in1+p\mathcal O$ and $\log y\ne0$. Its weight coordinate is $T_m=y^m-1$ with
$$
       v_p(T_m)=h+v_p(\log y)\qquad(m=(p+1)p^h).
$$
Indeed $p+1$ is a unit and the linear term of the exponential dominates on $p\mathcal O$. Writing $A^{\rm geom}_{d,p}(T)=T^{r_{d,p}}(a+O(T))$ with $a\ne0$, its value at $T_m$ has valuation $r_{d,p}h+r_{d,p}v_p(\log y)+v_p(a)$ for all sufficiently large $h$. Subtracting $v_p(C)$ and using (1) proves (2). This calculation treats the high central entry at its full absolute precision. It gives no upper bound on the valuation of the R4 pivot determinant, where other entries and their cancellations also contribute.
