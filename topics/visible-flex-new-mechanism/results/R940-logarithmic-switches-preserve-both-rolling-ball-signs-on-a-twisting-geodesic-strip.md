# Logarithmic switches preserve both rolling-ball signs on a twisting geodesic strip

**Proved.** Use the [turning and twisting geodesic construction](R940-turning-and-twisting-a-whole-geodesic-strip-with-prescribed-end-frames-at-unit-curvature-cost.md) with
$$
                Y'=E,\quad E'=aN,\quad T'=mN,\quad N'=-aE-mT,
         \qquad a\ge0,\qquad a^2+m^2<B^2.
$$
As there, the framed curves have equal length and continuous controls over a compact family of poses, with $a$ nonzero somewhere on each curve. Put $r=1/B$. Assume that at every pose any two **distinct** stations of the given curve satisfy
$$
              |Y(u)+rN(u)-Y(v)+rN(v)|>2r .                                \tag{1}
$$
For periodic data count each station of the circle only once. The resulting exact common-metric strips can be chosen so that for **all** distinct material points $p,q$ of each strip,
$$
             |X(p)+rN(p)-X(q)+rN(q)|>2r .                                 \tag{2}
$$
Both orders are included. This is the separation needed between interior and exterior rolling balls of a closed completion. For an open strip its own reach controls uniqueness of nearest points, while (2) also controls points of opposite signed balls far from the strip. This proof retains the approximations, the exact end seats and the optional reach assertion of the cited construction.

## 1. Preparing strictly positive longitudinal curvature

One may first arrange $a>0$ with arbitrarily small uniform error while keeping the prescribed positions and frames at the two ends. In the Gram construction in Section 1 of the cited proof use the weight $a^2$ times a fixed continuous factor positive inside the interval and zero at both ends. The columns still span on an open arc at every pose, hence the Gram matrix remains uniformly invertible. Add a small positive constant $\epsilon$ to $a$ before making the correction. The six coefficients needed to restore the endpoint are uniformly $O(\epsilon)$, and the change they cause at any station is bounded by $C\epsilon a^2$ with $a$ the old curvature. Thus the new curvature is at least $\epsilon$ for small enough $\epsilon$. It is enough to work with the resulting strictly positive data. In fact one can restore the endpoint directly during the final correction by the same six variations.

Here are details of how to order the smallness choices. Choose $\rho<B$ exceeding the largest original $\sqrt{a^2+m^2}$. All perturbed controls used below can be kept strictly inside this disk. The local estimates in Section 3 will need a prescribed small mean oscillation on intervals of some fixed length $l_0$ or less. The required tolerance depends only on $B,\rho$. By uniform continuity of the original controls choose $l_0$ small enough for that oscillation with room, and for the curvature estimates there. This choice precedes the positive shift and all six-parameter perturbations, which can be uniformly small compared with the tolerance. On pairs at distance along the parameter of at least $l_0$, (1) has a fixed positive margin by compactness. Use sufficiently small shifts, perturbations and approximation errors for this margin. Periodic distances are understood on the circle.

## 2. Profiles with small mean oscillation in the first entry

Write $a_*,m_*$ for the two positive-first-coordinate controls at a cell midpoint, including any of the small six-parameter perturbations used for endpoint correction. Take sufficiently small coefficient balls for the shifted data. The normalized quantities
$$
            m_0=\sqrt{\rho^2-a_*^2},\qquad
            c=(1-m_*/m_0)/2
$$
then have $m_0$ bounded away from zero and $c$ in a compact subinterval of $(0,1)$.

Use one active interval per cell, surrounded by two equal flat gaps. Normalize the full cell to length one and take the gaps of length $\gamma$ each. Let $s\in[0,1]$ be the affine coordinate on the active interval. Put $d=s(1-s)$ and use a smooth function $\Phi$ on $[0,\infty)$ with $\Phi(v)=v$ near zero, $0<\Phi(v)\le1$ for $v>0$, and $\Phi(v)=1$ for $v\ge1$. Let $\eta>0$ be small. Define
$$
 \begin{split}
 D(s)&=\Phi\!\left(\eta\log(1+d/\gamma)\right),\\
 \chi(s)&=\operatorname{sgn}(s-c)\,
       \Phi\!\left(\tfrac{\eta}2\log(1+(s-c)^2/\gamma^2)\right)
             \quad\hbox{away from } |s-c|<\gamma .
 \end{split}
$$
Inside $|s-c|<\gamma$ use a smooth odd continuation about $c$ of size at most $C\eta$, agreeing in a neighborhood of the two ends. For example replace $\operatorname{sgn}(s-c)$ in that formula by a smooth odd cutoff in $(s-c)/\gamma$ bounded by one and already equal to the sign for absolute argument $\ge1/2$. At fixed $\eta$ choose $\gamma$ so small that the regions where $D\ne1$ and $|\chi|\ne1$ are disjoint, with the latter region separated from either end of the pulse by a fixed positive amount.

On the middle geodesic use second form entries
$$
 k=D^2\sqrt{\rho^2-m_0^2\chi^2},\qquad
 b=D^3m_0\chi,\qquad n=-D^4\sqrt{\rho^2-m_0^2\chi^2}.                         \tag{3}
$$
All entries are zero on the gaps. The determinant is $-\rho^2D^6$ independent of pose and of the endpoint parameters. The norm is at most $\rho$. The cell means of the first two entries tend to $a_*,m_*$ as $\gamma$ tends to zero, uniformly with their first parameter derivatives. Indeed on the translated switching interval the weight $D$ is one. The integrals of corrections relative to the step at $c$ are independent of its location. Their derivatives in $m_0$ tend to zero since the square root is bounded away from zero for the fixed shifted data, and the support length tends to zero. Near the pulse ends the factors depending on the switch already have their constant values. Thus the derivative with respect to $c$ gives exactly the derivative of the step integral there and on the translated transition together, up to the fixed cell-to-pulse length factor. The gaps tend to zero in relative length.

The metric is $H^2du^2+dx^2$ with $H=1+\rho^2x^2D^6/2$ on pulses and $H=1$ in gaps. The short-width transport of Section 4 of the cited proof applies verbatim on using $\Lambda=\rho(D/d)^3$. Indeed $D/d$ extends positively and smoothly across both ends for this fixed $\gamma$, the quotients of (3) by $d^2,d^3,d^4$ are smooth, and $k/d^2$ is bounded away from zero throughout each closed pulse. Thus the Gauss curvature profile is exactly common across the resulting positive width. The cell averaging, endpoint adjustment and flat joining of that proof apply. The number of cells is taken large after fixing $\eta,\gamma$.

We detail the oscillation estimate. For an interval $I$ and function $f$, let
$$
                 {\rm osc}_I(f)=\inf_c \frac1{|I|}\int_I |f-c| .
$$
For each $\gamma>0$ the function $\log(1+|s-s_0|/\gamma)$ has mean oscillation bounded by an absolute constant on **every** interval. If the distance of the interval to $s_0$ exceeds its length, the range has length at most $\log 2$. Otherwise, writing $l=|I|$, compare to $\log(1+2l/\gamma)$ and integrate $\log(2l/|s-s_0|)$ on $|s-s_0|\le2l$. Replacing the logarithm by $\tfrac12\log(1+(s-s_0)^2/\gamma^2)$ changes it by a bounded amount. Near a pulse end $d$ is comparable to the distance from that end. Across the flat gap between two cells, the logarithm of $1+d/\gamma$, extended by zero over the gap, differs by a bounded amount from the logarithm computed with distance from the common cell boundary, in full cell coordinates. This uses the gap length $\gamma$ on each side and $1-2\gamma$ bounded below. The same estimate holds at the outermost gaps.

Since composition with a Lipschitz function multiplies this oscillation by at most its Lipschitz constant, on any small neighborhood meeting only a pulse endpoint transition or only a switch we get mean oscillation $O(\eta)$ for the variable factor of $k$. The constant at the switch can depend on the positive lower bound on $a_*$, since the square root in (3) is used there. Across a gap the adjacent cell values $a_*$ contribute at most their difference in addition to the bounded multiple of $\eta$. To apply the estimate uniformly, use a small fixed fraction of a cell length, chosen below a quarter of the minimum separation between a switch center and a cell boundary. For shorter intervals at most one type of transition is met when $\gamma$ is sufficiently small. Near a cell boundary both end transitions are handled by the common logarithm above. For longer intervals the total average error from replacing $k$ by the piecewise cell constants tends uniformly to zero with $\gamma$, by summing the cell $L^1$ errors including at most two partial cells. The original control variation over $l_0$ plus two cell lengths is small by the choice in Section 1, and so are the uniform control perturbations. Hence by taking $\eta$ small, then $\gamma$ small, then the cells short, one can make
$$
                    \sup_{0<|I|\le l_0}{\rm osc}_I(k)
$$
as small as required in Section 1. For periodic data the same estimate holds across the identified gap.

## 3. A uniform quadratic separation

On the new middle curve write $\Delta X=X(v)-X(u)$, $\Delta N=N(v)-N(u)$, $h=v-u>0$. From (3) one has $|E'|\le\rho$, $|N'|\le\rho$. Thus
$$
           |\Delta X|^2\ge h^2-\rho^2 h^4/12,\qquad
           |\Delta N|^2\le\rho^2h^2 .
$$
The first inequality integrates $E(s)\cdot E(t)\ge1-\rho^2(s-t)^2/2$ twice. Also
$$
 \left|\Delta X\cdot(N(u)+N(v))
               -\int_u^v (u+v-2s)k(s)\,ds\right|\le\rho^3h^4/2 .
$$
Indeed for $E(t)\cdot N(u)$ integrate $E'=kN$ forward from $u$, and for $E(t)\cdot N(v)$ integrate it backward from $v$. Replacing each normal dot product by one costs at most $\rho^2h^2/2$. The moment of $k$ has absolute value at most $h^2{\rm osc}_{[u,v]}(k)$ because constants cancel. For either ordering the squared center distance minus $4r^2$ is consequently at least
$$
         h^2\left[1-r^2\rho^2-2r\,{\rm osc}_{[u,v]}(k)
                             -h^2(\rho^2/12+r\rho^3)\right].
$$
This is bounded below by a positive multiple of $h^2$ on the chosen short intervals. All other middle pairs are covered by the positive margin from Section 1 and the position and frame approximation.

Fix these pulse choices and the exact endpoint solution. On sufficiently short pairs of the two-dimensional strip the same strict separation follows from its $C^2$ regularity and the principal rate bound strictly below $B$. In detail, for a parameter difference $v$ the leading difference of squared center distance from $4r^2$ is
$$
                  |dX[v]|^2-r^2|dN[v]|^2 .
$$
The mixed term has vanishing quadratic part by differentiation of $dX\cdot N=0$. The remainder is uniformly $o(|v|^2)$ over the compact pose family at fixed pulse choices. Now shrink the width. Every pair outside this short-pair neighborhood has longitudinal parameters separated by a fixed positive amount for small widths. The already proved strict separation on the middle therefore covers them by compactness. This proves (2) including the end seats, with the same periodic interpretation if applicable.

The switches in this argument exploit the nonnegative first control. The larger signed disk mixtures of the geodesic construction preserve its open-strip assertions. No extra two-sign separation for those mixtures follows here.
