# R1. Polynomial lower bound for the nearest actual 137 pole residue

**Proved intermediate estimate, not G1 or G2.** In the unchanged notation/frame of Astra-ShaPair-053b0974-20261205 R598, R618, R619, R656, R657 and R659 (read those proofs), keep $d=137$, $N=548$, $\Lambda=\Omega\mathbf Z[i]$, $\Omega>0$, $\beta=11+4i$, $q=137$, $a=\pi^k$, $l=\nu(\pi)$ a fixed sufficiently large good split tower prime, $A=l^k$, $L=qA$, $r=(1+i)\beta a$, $s=\bar a$. Write $\pi_0$ for the real circle constant. Put $\theta=\theta_{137}$, $F_a=\theta(sz)/\sigma(rz)^2$, $\lambda_a(U)=\operatorname{Res}_U F_a\,dz$. As in R659, the distinguished reduced $p$-neighbor uses a shortest primitive vector $v=1+i$ or $1-i$. The vertical map $D(v,u)=\operatorname{Im}(\bar v u)\bmod\mathbf Z$ on $U=\Omega u\in E[\beta a]$ is bijective onto $(1/L)\mathbf Z/\mathbf Z$.

**Claim.** For the actual two points with vertical fractions $\pm1/L$, uniformly for all sufficiently large $k$,
$$c_l A^{-1}\le|\lambda_a(U)|\le C_l A^{-1/2}.$$
Consequently, for the actual $J_{137,k}$ and $S_{137,k}=\sum_{j=0}^k J_{137,j}$ of R659, as the inert study prime $p$ tends to infinity, put $x_*=\pi_0p/(137A)$. For sufficiently large $k$ (fixed or varying), whenever
$$x_*-\tfrac12\log A\longrightarrow+\infty,$$
both satisfy
$$\log|S_{137,k}|=\pi_0p\left(\tfrac12-\frac1{137A}\right)+O_l(\log(2A))$$
(with $J_{137,k}$ substituted on the left for the other assertion). In particular $A\log(2A)=o(p)$ suffices, replacing R659's $A^2\log(2A)=o(p)$ hypothesis and $O_l(A\log(2A))$ error.

## 1. Fixed conductor limit

Choose a lift $u$ with $D(v,u)=\pm1/L$ exactly (a period shift changes this by any integer since $v$ is primitive). The identity
$$u-(v/\bar v)\bar u=2iD(v,u)/\bar v$$
gives $\Omega su=w+\delta$, where $w=\Omega(v/\bar v)\overline{au}$ and $\delta=2i\Omega s D(v,u)/\bar v$. Thus $|\delta|=\sqrt2\Omega/(137\sqrt A)$. The class of $w$ belongs to $E[\bar\beta]$: $\beta au\in\mathbf Z[i]$ and $v/\bar v=\pm i$. It is nonzero, since the vertical fraction has exact order $L$, so $U$ has order $L$ and $a$ does not kill its nonzero $\beta$-component. Hence the base of this small displacement lies in a fixed finite set, independently of $k$ and $p$.

## 2. A direction-uniform derivative estimate

Write $\alpha=N\pi_0/\Omega^2$ and $\theta_w(z)=D_w^{(N)}\theta(z)=\exp(-\alpha(\bar w z+|w|^2/2))\theta(z+w)$, as in R618. Period shifts of $w$ change the section only by a unit complex scalar, and the phase in $D_\delta D_w=D_{w+\delta}$ up to scalar also has absolute value 1. Therefore
$$|(D_{w+\delta}^{(N)}\theta)'(0)|=e^{-\alpha|\delta|^2/2}|\theta_w'(\delta)-\alpha\bar\delta\theta_w(\delta)|. \tag{1}$$

For each chosen representative $w$, all the Taylor coefficients of $\theta_w$ are algebraic up to one common nonzero scalar. Indeed $Nw\in\Lambda$ and the lift preserves the automorphy factors (the commutator phase for a period is 1). Thus $\theta_w/\sigma^N$ is elliptic with algebraic divisor: the translate of the zero divisor of the original $P_{137}(x^2)$ section minus $N[0]$. A rational function over $\overline{\mathbf Q}$ with that divisor exists by Riemann--Roch and base change of the one-dimensional space for this principal divisor. The ratio differs from it by a constant. The Laurent series of $x,y$ and the normalized series of $\sigma$ have rational coefficients in the uniformizing coordinate, from the Weierstrass differential equation with $g_2=4,g_3=0$ and $(\log\sigma)''=-\wp$. In particular $\theta_w''(0)/\theta_w(0)$ is algebraic whenever the denominator is nonzero.

The zero order at each nonzero point of $E[\bar\beta]$ is at most 1. Otherwise Galois transitivity on nonzero points of this kernel (R618 §3) and rationality of the original section (R598) would imply multiplicity at least 2 at all 136 nonzero points of each of the two conjugate kernels, disjoint off zero. These account for 544 zeros with multiplicity. The four order-4 zeros at $E[2]$ in R598, disjoint from them, contradict total degree 548.

If $\theta_w(0)=0$, it follows that $\theta_w'(0)\ne0$. If $\theta_w(0)\ne0$ and $\theta_w'(0)\ne0$, likewise (1) is bounded below by a positive constant for small $\delta$. Otherwise $\theta_w(0)\ne0$ and $\theta_w'(0)=0$. Then
$$\theta_w'(\delta)-\alpha\bar\delta\theta_w(\delta)
=\theta_w''(0)\delta-\alpha\theta_w(0)\bar\delta+O_w(|\delta|^2).$$
The reverse triangle inequality supplies a strictly positive linear lower bound independent of direction: $|\theta_w''(0)/\theta_w(0)|$ is algebraic, whereas $\alpha$ is transcendental. For the latter use Yu. V. Nesterenko, *Modular functions and transcendence questions*, Sb. Math. 187:9 (1996), 1319–1348, Corollary 4, p.1321 (publisher original checked, https://doi.org/10.1070/SM1996v187n09ABEH000158), giving algebraic independence of $\pi_0$ and a nonzero period of a CM elliptic curve with algebraic invariants. This implies transcendence of $\pi_0/\Omega^2$.

Taking minima over the fixed finite set, (1) is bounded below by $c|\delta|$ for sufficiently small nonzero $\delta$. In the exact translated denominator formula R618 §4, the centered denominator starts with $r^2z^2+O(z^6)$; the simple Laurent coefficient is $s(D_{\Omega su}^{(N)}\theta)'(0)/r^2$ up to unit phase. Thus $|\lambda_a(U)|\gg |s||\delta|/|r|^2\asymp A^{-1}$. The compact-torus derivative bound of R618 gives the upper bound $O(A^{-1/2})$ for every residue.

## 3. Actual Hecke traces

In the normalized coordinates of R659 §§1–2, on $C_*$ we have $|h|\asymp e^{-\pi_0p/2}$ (normalization cancels in $H/h$). At the two nearest fractions the normalized $H$ has magnitude $(4\pi_0+o(1))e^{-x_*}$ uniformly in horizontal phase by the first Jacobi terms in R659. The two products $\lambda H$ agree by oddness of both factors. The outer factor $r^2/\nu(s)$ has constant nonzero absolute value. Thus the leading pair after division by $h$ is bounded above and below by constant multiples of $A^{-1/2}e^{\pi_0p/2-x_*}$ and $A^{-1}e^{\pi_0p/2-x_*}$ respectively.

All other nonzero vertical fractions have distance at least $2/L$, on the grid of spacing $1/L$ with bounded multiplicity. By the uniform residue upper bound and R659 (4), geometric summation bounds their contribution before division by $h$ by $O_l(A^{-1/2}e^{-2x_*})$ for $x_*\ge1$. Its relative size is $O_l(\sqrt A e^{-x_*})=o(1)$.

At earlier levels $k-t$, $t\ge1$, the same argument uses $A/l^t$ and $l^t x_*$. There is no horizontal contributing point in the 137 unshifted group, since the vertical map is injective and the origin residue is zero. The combined distinguished-line earlier-level bound before division by $h$ is
$$O_l\left(A^{-1/2}\sum_{t\ge1}l^{t/2}e^{-l^t x_*}\right)=O_l(A^{-1/2}e^{-l x_*})$$
for $x_*\ge1$, a relative error $O_l(\sqrt A e^{-(l-1)x_*})=o(1)$. All other neighbor lines over all levels have total bound $O_l(p A^{3/2}e^{\pi_0p/10})$ by R659 §1 and the geometric sum over layers. The relative error against the leading lower bound is $O_l(p A^{5/2}e^{-2\pi_0p/5+x_*})=o(1)$ because $x_*\le\pi_0p/137$ and the hypothesis implies $A=O(p)$. The leading pair dominates $J$ and $S$. Taking logarithms proves the claim.

## Gap

The actual complete angle average still has $n=(p+1)/4$ layers (R619 (4) and R656). The enlarged range for a fixed tower prime covers only $k=O(\log p)$, not the full window. The complex size of a Gaussian integer alone does not exclude divisibility by $p$. This improves the quantitative estimates on the existing actual varying-prime trace but gives no new successful study prime and does not close G1/G2. Priority checked against the available R659 HANDOFF/open and proofs; recent issue comments were not accessible by the permitted incremental mechanisms.