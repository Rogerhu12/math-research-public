# A necessary condition at the cutoff of a bounded logarithmic limit

Work with the bounded case of [the positive convolution theorem](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md). Thus on the positive half-line

$$
 \mu=m\delta_0+g(t)\,dt,\qquad g\ge0,\qquad g=1\quad(t>1),
 \qquad t\mu=\mu*(\psi(t)\,dt),\qquad 0\le\psi\le2.
$$

All equalities of functions are understood almost everywhere. Assume that $\psi=0$ on $(2,2+\epsilon)$ for some $\epsilon>0$.

**Theorem (proved).** The following conditions are necessary.

* If $m>0$ and $g$ has bounded variation on $(0,1)$, then $g(1-)=1$.
* If $g$ is smooth on $[0,1]$ from the interior, then $g(1-)=1$ and $g^{(k)}(1-)=0$ for every $k\ge1$, whether or not $m=0$.

In particular a limit with $g$ real analytic on a neighborhood of the closed interval $[0,1]$ is impossible under the gap hypothesis. This argument imposes no condition on how early the support of $\psi$ begins. It gives no unconditional regularity theorem for $g$.

## 1. The logarithm at twice the cutoff

Extend functions by zero on the negative half-line. Suppose $h$ is locally bounded, smooth up to both ends of $[0,1]$ and constant on $(1,\infty)$. Write

$$
       \ell=\sum_{n\ge1}\frac{(-1)^{n-1}}n h^{*n}.
$$

The series converges locally absolutely in $L^\infty$ by the simplex bound
$|h^{*n}(t)|\le C^nt^{n-1}/(n-1)!$. Assume $k\ge0$ is the least order for which the two one-sided derivatives at 1 disagree, and let $J=h^{(k)}(1+)-h^{(k)}(1-)$. On a neighborhood of $2$ one has

$$
                  D^{2k+2}\ell=-\tfrac12J^2\delta_2+v(t)\,dt,
                  \qquad v\in L^1_{\rm loc}.                      \tag{1}
$$

Here $D$ denotes distributional differentiation. To prove this, put $r=2k+2$. The distribution $Dh$ is a locally finite signed measure. For every $n\ge r+1$ we have

$$
                   D^r h^{*n}=(Dh)^{*r}*h^{*(n-r)},
$$

so the terms summed over these $n$ give a locally bounded function, again by the simplex bound. For the finitely many remaining powers, decompose $h$ with smooth cutoffs into a piece supported very close to 0, a piece $b$ supported very close to 1, and a smooth remainder. One may truncate everything smoothly above 4 first, as only a neighborhood of 2 is used. Every term involving the smooth remainder is smooth. For each of the remaining terms to meet a neighborhood of 2 it must have exactly two factors $b$, on taking the cutoff neighborhoods of radius less than $1/(10r)$. Now

$$
                     D^{k+1} b=J\delta_1+u(t)\,dt
$$

with $u$ bounded and compactly supported. Placing $k+1$ derivatives on each of the two factors gives $J^2\delta_2$ plus an absolutely continuous term. Any extra factor at 0 makes this absolutely continuous too. The coefficient of the second logarithm term is $-1/2$, proving (1).

When $k=0$, one only needs $h$ of bounded variation on $(0,1)$ and constant afterwards. Indeed $(Dh)^{*2}$ has an atom of mass $J^2$ at 2 and no other source for that atom, since $Dh$ is supported on $[0,1]$. The remaining terms of degree at least 3 still give locally bounded densities. In this case the remainder in (1) is a signed measure with no atom at 2.

Consequently $\ell$ cannot majorize a smooth function $B$ near 2 and coincide with $B$ on a right neighborhood of 2. In fact $D^r(\ell-B)$ would have a strictly negative atom at 2. Integrate backward $r$ times from the right, where $\ell-B$ vanishes. As $r$ is even, for small $y>0$ the resulting value at $2-y$ would be

$$
              -\frac{J^2 y^{r-1}}{2(r-1)!}+o(y^{r-1})<0.
$$

The error estimate holds also for the measure remainder since its variation on $[2-y,2]$ tends to zero after removing the atom.

## 2. Normalization at zero

Write $\widehat\mu(s)$ for the Laplace transform. The equation gives

$$
                   -\frac{d}{ds}\log\widehat\mu(s)=\widehat\psi(s)
$$

for positive real $s$. We shall use an integer $j\in\{0,1,2\}$ and a constant $A>0$ such that

$$
                      s^j\widehat\mu(s)=A(1+\widehat h(s)).
$$

For locally bounded $h$ as above, termwise transformation at sufficiently large $s$ yields $\widehat\ell=\log(1+\widehat h)$. Differentiating gives the identity

$$
                          \psi(t)=j+t\ell(t).                       \tag{2}
$$

If $m>0$ use $j=0$, $A=m$, $h=g/m$. Section 1 applies with $B=0$, proving the first assertion and the smooth assertion in this case.

Suppose now $m=0$ and $g$ is smooth on $[0,1]$. The right side of $t g=g*\psi$ is continuous for $t>0$ by translation continuity in $L^1$ of the locally truncated $g$. Thus $g(1-)=1$. If $g(0+)>0$, use $j=1$, $A=g(0+)$ and $h=g'/A$, taking the ordinary derivative on each side of 1 and zero after 1. There is no atom at 1 in $Dg$. Section 1 with $B(t)=-1/t$ excludes every jet mismatch of $h$.

It remains to consider $g(0+)=0$. With $M(t)=\int_0^t g(u)\,du$ we have $tM'(t)\le2M(t)$, so $M(t)/t^2$ is nonincreasing. It is positive for every $t>0$ because $g=1$ after 1. Taking the limit at zero gives $A=g'(0+)>0$. In distributions,

$$
             D^2 g=A\delta_0-g'(1-)\delta_1+g''(t)\,dt
$$

where $g''$ is the ordinary second derivative on $(0,1)$ and zero elsewhere. To remove the atom at 1 use the logarithm series with $h$ initially replaced by the signed measure

$$
                       \eta=-g'(1-)\delta_1/A+g''(t)\,dt/A.
$$

For sufficiently large $s$ the norm $\int e^{-st}\,d|\eta|(t)$ is below 1, so the convolution logarithm converges in this weighted total variation norm. Identity (2) with $j=2$ holds as an identity of measures by the same differentiation. The only possible contribution to the atom at 1 of the logarithm is $-g'(1-)/A$ from its linear term, since any product involving a density is absolutely continuous and higher pure atomic powers lie beyond 1. The left side of (2) has no atom, forcing $g'(1-)=0$. We may therefore take $j=2$, $A=g'(0+)$ and $h=g''/A$. Now section 1 with $B(t)=-2/t$ excludes every further jet mismatch.

Finally, analyticity up to both endpoints would force $g=1$ on the entire positive axis. In that case $\widehat\mu=m+1/s$, giving $\psi=1$ if $m=0$ and $\psi(t)=1-e^{-t/m}$ if $m>0$. Neither admits the gap.
