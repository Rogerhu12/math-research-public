# R525. A complete frequency bound from the true radial impedance to the Airy line

**已证明。** This result supplies a previously missing scalar part of the R520-to-R518 boundary comparison. Let $t$ be inward distance in the conformal material time on a positive collar, $L=1/16$, and let its actual common curvature be $k(t)$. Let $D_0(\nu^2)$ be the entrance Dirichlet-to-Neumann number for
$$
 y''=\nu^2 k(t)y,\qquad y(0)=1,\quad y(L)=0.
$$
Write $k(t)=\kappa_1t+\kappa_2t^2+O(t^3)$, so $\kappa_2=k''(0)/2$. Put $r_A=-\operatorname{Ai}'(0)/\operatorname{Ai}(0)>0$. Both $\kappa_1$ and $\kappa_2$ below are the actual fixed metric coefficients, not rounded surrogate roots.

On the current cap Sturm order $j$ we have $\nu_j^2\ge8j^2$ and $D_0(\nu_j^2)\ge d_e\nu_j^{2/3}$, where $d_S=1.94$, $d_N=.939$. The following are strict whole-tail bounds:
$$
 \sup_{j\ge J}\frac{j}{D_0(\nu_j^2)}
 \left|D_0(\nu_j^2)-r_A\kappa_1^{1/3}\nu_j^{2/3}
                      -\frac{\kappa_2}{5\kappa_1}\right|
 < C_e(J).
$$

| $J$ | $C_S(J)$ | $C_N(J)$ |
|---:|---:|---:|
|131072|.004328|508.478|
|262144|.003404|.506098|
|524288|.002702|.164399|
|1048576|.002145|.130483|

The large northern first row is retained as a valid but ineffective bound. This is a complete radial comparison, including the far collar, not an Airy replacement made from a limiting formula. The whole-tail error tends to zero at rate $O(J^{-1/3})$ in these two-halfweight normalized units. It does not by itself price the angular conformal change or the entire two-dimensional physical turning potential.

## Exact local change of variable

For $0\le t\le a=.0005$ put
$$
 x(t)=\left(\frac32\int_0^t\sqrt{k(u)}\,du\right)^{2/3},\quad
 p=x',\quad Z=\sqrt p\,y,\quad \lambda=\nu^{2/3}.
$$
The coordinate is smooth at zero and strictly increasing. Since $k=xp^2$, direct differentiation gives
$$
 Z_{xx}=(\nu^2x+Q(x))Z,\qquad
 Q=\frac{p''}{2p^3}-\frac{3(p')^2}{4p^4}.
$$
The primes in the formula for $Q$ are derivatives in $t$. In particular
$$
 p(0)=\kappa_1^{1/3},\qquad
 \frac{p'(0)}{2p(0)}=\frac{\kappa_2}{5\kappa_1},\qquad
 D_0=\kappa_1^{1/3}D_Z+\frac{\kappa_2}{5\kappa_1}.
$$
$D_Z$ is the entrance impedance of the transformed whole problem, normalized to entrance value one. This identity fixes both the coefficient convention and the order-zero sign.

The true continuation from $t=a$ to $L$ has a nonnegative impedance, since $k\ge0$ there. Therefore its transformed Robin coefficient at $A=x(a)$ is bounded below by $-R$, where $R$ may bound $\max(p',0)/(2p^2)$ at $a$. Its upper bound is the Dirichlet limit. The complete far collar can thus be kept by comparing with Robin $-R$ and Dirichlet at $A$.

## Directed local coefficients

The metric controls used in R511 vanish on these collars; constant displacement $c$ leaves $k$ unchanged. The R516 change therefore enters only through the actual angular spectral parameter $\nu$, whose previously proved bounds remain valid. The same actual root brackets and fixed metric data are used.

There are 256 closed time cells on each interval $[0,.0005]$. The directed metric model encloses its normalized Taylor coefficients through degree four on every cell. All local flat-tail error flags are zero on these chosen intervals. To remove division by $t$ at zero use the exact identity
$$
 \frac{\kappa^{(j)}(t)}{j!}
 =(j+1)\int_0^1r^j
       \frac{k^{(j+1)}(rt)}{(j+1)!}\,dr,\qquad \kappa(t)=k(t)/t .
$$
Thus each jet of $\kappa$ lies in the hull of the next normalized jet of $k$. Next write
$$
 x=t\,a_0(t),\quad
 a_0=\left(\frac32\int_0^1r^{1/2}\sqrt{\kappa(rt)}\,dr\right)^{2/3}.
$$
For the $j$-th normalized derivative under this integral, the positive weight has mass $3/(2j+3)$. Directed square-root, logarithm and exponential jet operations now enclose $a_0$ and its first three derivatives. Finally
$p=a_0+ta_0'$,
$p'=2a_0'+ta_0''$,
$p''=3a_0''+ta_0'''$.
All interval operations are outward at Q160.

The resulting convenient constants are:

| quantity | south | north |
|---|---:|---:|
| lower $A$ | .001369249464719 | .000657458355467 |
| upper $\kappa_1^{1/3}$ | 2.738515 | 1.314920 |
| upper $|Q|=V$ | 1.097297 | 67.316863 |
| upper $R$ | .411811 | 3.224214 |

The actual root shifts lie respectively in
$(1.1254670303984662,1.1254670303984666)$ and
$(4.210195166524159,4.210195166524160)$ after outward display. The exact root potentials satisfy
$$
 Q(0)=\kappa_1^{-2/3}
 \left(\frac{3\kappa_3}{7\kappa_1}
             -\frac{9\kappa_2^2}{35\kappa_1^2}\right),
 \quad k(t)=\kappa_1t+\kappa_2t^2+\kappa_3t^3+\cdots .
$$
They are near $-1.088372584502$ and $-65.905378259440$. This $Q$ is on the right of the elliptic equation. In a two-sided equation with the potential on the left its sign is reversed.

A wider $.0008$ northern interval was attempted but the standard time model there invokes flat-tail error terms without the high jets required by this local calculation. No wider interval is claimed or used. The certified $.0005$ interval is enough for the table.

[Directed local source](../notes/2026-12-07-e68bc6c3-R525-langer-germs.mjs) · [Local receipt](../notes/2026-12-07-e68bc6c3-R525-langer-germs-receipt.json)

## A whole far-end comparison with a bounded potential

Set $P(x)=\operatorname{Ai}(\lambda x)/\operatorname{Ai}(0)$. Let $S(X)$ solve
$S''=XS$, $S(0)=0$, $S'(0)=1$.
The Wronskian identity
$P_1S'-P_1'S=1$ for $P_1(X)=\operatorname{Ai}(X)/\operatorname{Ai}(0)$ gives
$$
 0<P_1(X)\le\frac1{S'(X)},\qquad
 0<-P_1'(X)\le\frac1{S(X)} .
$$
Moreover
$\int_0^\infty P_1^2=r_A^2<9/16$.
The integral identity follows by integrating
$(P_1'^2-XP_1^2)'=-P_1^2$.
The variational trial $e^{-X}$ gives
$r_A<\int_0^\infty(e^{-2X}+Xe^{-2X})\,dX=3/4$.

For a zero entrance trace $v$ on $[0,A]$, provided $\lambda A\ge1$, split at $1/\lambda$. The inequalities
$$
 \int_0^{1/\lambda}|v|^2
 \le\frac1{2\lambda^2}\int_0^{1/\lambda}|v'|^2,\qquad
 \int_{1/\lambda}^A|v|^2
 \le\frac1{\lambda^2}\int_{1/\lambda}^A\nu^2x|v|^2
$$
show that the Airy energy $E_0$ dominates $\lambda^2\|v\|_2^2$. Also
$|v(A)|^2\le2\|v\|_2\|v'\|_2\le2E_0/\lambda$.
Hence the energy with $|Q|\le V$ and terminal Robin $-R$ satisfies
$$
 E[v]\ge\alpha E_0[v],\qquad
 \alpha=1-\frac{2R}{\lambda}-\frac{V}{\lambda^2}>0 .
$$

Put $X=\lambda A_{\min}$ and
$b=\lambda/S(X)+R/S'(X)$.
Testing against $P$ in the lower Robin comparison gives
$$
 \left|E(P)-r_A\lambda\right|
 \le \frac{9V}{16\lambda}+\frac{b}{S'(X)} .
$$
The linear residual on the zero-entrance subspace is
$\int QPv+[P'(A)-RP(A)]v(A)$.
Its norm in the $E_0$ energy is at most
$$
 \frac{3V}{4\lambda^{3/2}}+b\sqrt{\frac2\lambda}.
$$
Minimizing the exact quadratic form subtracts at most the square of this quantity divided by $\alpha$. This proves the required lower comparison.

For the upper comparison, the pure Airy Dirichlet solution on $[0,A]$ is
$P_D=P-P(A)S(\lambda x)/S(\lambda A)$.
It is between zero and $P$, and its entrance impedance exceeds $r_A\lambda$ by
$\lambda P_1(\lambda A)/S(\lambda A)
 \le\lambda/[S(X)S'(X)]$.
Adding $Q$ costs at most $9V/(16\lambda)$ in this test. Combining both sides gives
$$
 |D_Z-r_A\lambda|\le B(\lambda):=
 \frac{9V}{16\lambda}+\frac{b}{S'(X)}
 +\frac{\left[3V/(4\lambda^{3/2})+b\sqrt{2/\lambda}\right]^2}{\alpha}. \tag{1}
$$
No sign assumption on $Q$ or unknown far Robin coefficient was inserted.

## Every frequency above the displayed threshold

For numerical upper bounds replace $S,S'$ by their positive 32-term partial sums:
$$
 S(X)=\sum_{n\ge0}
 \frac{X^{3n+1}}{\prod_{i=1}^n(3i)(3i+1)},\qquad
 S'(X)=\sum_{n\ge0}
 \frac{(3n+1)X^{3n}}{\prod_{i=1}^n(3i)(3i+1)} .
$$
Only lower bounds for these series are used, so no omitted positive tail needs an upper truncation estimate.

For either partial sum, $XS'/S\ge1$ in its first logarithmic growth comparison. For the derivative polynomial $D(X)$, $XD'(X)\ge3(D(X)-1)$ and $D(X)\ge4/3$ when $X\ge1$, so its logarithmic growth is at least $3/4$. It follows term by term that $\lambda^{1/2}B(\lambda)$ is nonincreasing for $X\ge1$: the boundary term $\lambda^{3/2}/(SD)$ decreases, as do $R\lambda^{1/2}/D^2$ and the squared residual after multiplication by $\lambda^{1/2}$. The reserve $\alpha$ increases.

Since $\lambda\ge2j^{2/3}$,
$$
 \frac{j\,|D_0-r_A\kappa_1^{1/3}\lambda-\kappa_2/(5\kappa_1)|}{D_0}
 \le\frac{\kappa_1^{1/3}}{2\sqrt2\,d_e}\,
             \lambda^{1/2}B(\lambda).
$$
Evaluate the right side at $\lambda=2J^{2/3}$ using outward Q160 arithmetic. This proves the whole-tail table, not merely the pointwise values at $J$. It also proves the stated decay.

[Directed whole-tail calculator](../notes/2026-12-07-e68bc6c3-R525-radial-airy-price.mjs) · [Full price receipt](../notes/2026-12-07-e68bc6c3-R525-radial-airy-price-receipt.json) · [Replay](../notes/2026-12-07-e68bc6c3-R525-radial-airy-replay.mjs)

The normalized diagonal error is therefore compact after the two cap-index halfweights. Its low complement remains in the full Schur calculation. Combining this with the actual angular change, the complete raw/gripped cap and the common two-sided physical potential still requires their exact common trace convention; a one-dimensional $Q$ does not represent every angular term of that potential.
