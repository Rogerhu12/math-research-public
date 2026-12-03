# A quantitative curvature-gradient condition between the genuine J12 shoulder and an exact even-harmonic polar disk

Consider a half-turn symmetric cap with material metric $dt^2+p(t)^2du^2$ and a second form satisfying both Codazzi equations. The true J12 shoulder ends at the original material time $T_B=5882007452315891/18014398509481984+\operatorname{binary64}(0.028)$. Its curvature-gradient balance at that section satisfies
$$
                    \mathcal W(T_B)-1>0.0045 .
$$
For every member of the even-harmonic polar-disk family in the parameter box below, including any positive uniform spatial rescaling, its rim satisfies
$$
                 0\le\mathcal W_{\mathrm{rim}}-1<0.002 .
$$
Consequently any continuation between these genuinely prescribed pieces which satisfies angular mean Gauss throughout and has no active resonant frequency must fulfill
$$
         \int_{T_B}^{\mathrm{rim}} p^2 K'\,\|h_*\|^2\,dt>0.0025 .
$$
The derivative here is taken towards the pole. The strict lower bound applies to the intervening annulus, including all of its sign changes. It uses neither a truncated numerical shoulder trace nor a sampled solution on the annulus.

## Normalization and the true initial mode amplitudes

Use $v=p'$, $K=-p''/p$, $A=pp''-v^2$ and the conventions of the [signed balance](R938-a-signed-curvature-gradient-balance-for-a-complete-waist-to-pole-annulus.md). Thus $L=p\ell$ has one-sided nonconstant coefficients $L_k$, and $M=p^2m$ has coefficients $iB_k$ for positive even $k$. Set $H_k=(v/p)B_k-kL_k$ and $h_k=H_k/(k^2+A)$. Write $\|h_*\|^2=\frac12\sum_{k>0}|h_k|^2$, with the same sequence norm for other coefficients. For a mean-Gauss-exact tensor the two identities used here are
$$
          \mathcal W'= A'\|h_*\|^2,\qquad H_k'=(k^2+A)B_k/p^2.
$$
The formula is valid on piecewise $C^3$, globally $C^2$ meridians as in the signed balance, with derivatives almost everywhere and no jump term. All Fourier series below on either genuine end are smooth. Uniform scale, reversing the longitudinal coordinate, changing the common normal, or rigidly shifting the angular label preserve the scalar $\mathcal W$. For scale this follows because $p\ell,p m,v,A$ have scale degree zero, and hence so do $(v/p)B_k$ and $M_0/p$. For longitudinal reversal both $v$ and the mixed component change sign.

On the actual [J12 waist](a-finite-turning-angle-waist-for-a-thick-whole-sphere-with-a-rotational-polar-marker.md), $p=1$, $v=p''=m=0$ and $L=\pm\kappa$, where the planar curvature satisfies $\kappa=d\theta/du$. Here $\theta$ is the outward normal angle, $u=0$ is the right axial tip, and the arclength mean of $\kappa$ is one. The odd periodic mean-zero function $\theta(u)-u$ is the primitive of $\kappa-1$. Hence at the waist
$$
 \|h_*(0)\|^2=\langle(\theta(u)-u)^2\rangle_u .
$$
Write the exact inverse change of variable as $u=\theta+P(\theta)$, $du/d\theta=1+P'(\theta)>0$, with means taken with the normalized full-circle measure. Periodicity gives $\langle P^2P'\rangle=0$. Using the integer Fejér coefficients $a_j=\sum_i(12-|i|)_+(12-|j-i|)_+$ in the actual waist,
$$
  P(\theta)=\frac{16}{25\cdot1156}\sum_{j=1}^{22}
                 \frac{(-1)^j a_j}{j}\sin(2j\theta),\qquad
  \|h_*(0)\|^2=\frac{(16/25)^2}{2\cdot1156^2}
                   \sum_{j=1}^{22}\frac{a_j^2}{j^2}.
$$
The three terms $a_1=1144$, $a_3=1060$ and $a_5=916$ alone give a number greater than $(237/500)^2$ by integer comparison. In particular $\|h_*(0)\|>0.474$.

For another convex waist with the same two mirrors and registration, the same primitive formula gives a geometric lower bound. If the semiaxes are $a,b$, then $a-b=\int_0^{\pi/2}(\sin\theta(u)-\cos\theta(u))\,du$. Subtract the zero integral with $\theta(u)$ replaced by $u$. The integrand as a function of its argument is $\sqrt2$-Lipschitz, and the quarter-circle mean square of $\theta(u)-u$ equals its full-circle mean square. Thus $\|h_*(0)\|\ge\sqrt2\,|a-b|/\pi$. The stronger numerical bound above uses the actual J12 coefficients.

## Propagation to the registered shoulder end

On the [genuine quartic solution](R938-an-analytic-mass-strip-and-all-original-arclength-derivatives-at-the-genuine-J12-outlet.md), $p=1+t^4/64$ and
$$
             A=3t^2/16-t^6/1024 .
$$
Over $0\le t\le T_B$ this increases from zero to a value in $(0.0234,0.024)$, as follows using $0.354<T_B<0.355$. Integrating the equation for $H_k$ gives
$$
 h_k(t)=\frac{k^2}{k^2+A(t)}h_k(0)+
       \int_0^t\frac{k^2+A(s)}{k^2+A(t)}
                  \frac{B_k(s)}{p(s)^2}\,ds .
$$
Every integral multiplier lies in $[0,1]$, while each initial multiplier is at least $4/(4+0.024)$. On this specific natural solution the real Riemann variables $r,s$ are positive, $C=(r+s)/2$, $Z=(r-s)/2$ and $m=qZ/C$, where $q=\sqrt{p''/p}$. Thus $\|B/p^2\|_*\le\|m\|_{L^2}\le q$. Since $p\ge1$,
$$
 \int_0^{T_B}q\,dt\le \sqrt3\,(0.355)^2/8<0.0274,\qquad
 \|h_*(t)\|>\frac4{4.024}\,0.474-0.0274>0.443 .
$$
It follows from $\mathcal W(0)=1$ that $\mathcal W(T_B)-1>0.0234(0.443)^2>0.0045$.

## What a genuine even-harmonic disk can supply

Use the [exact disk](an-exact-even-single-harmonic-polar-cap-with-variable-gaussian-curvature-and-both-normal-balls.md) with outward polar radius $0\le r\le1$, even $k\ge2$, $0.8\le c\le1.1$, $0\le d\le0.15$ and $|a|\le0.15$. Here $p=r e^{h(r)}$, $e=r h_r$, $q=(1+dp^2)^{-1/2}$, $Y=ar^k$, and $v=p_t$ in the outward arclength orientation. This $q$ is the disk's factor, distinct from the shoulder's hyperbolic speed. The disk bounds give
$$
 -c^2 r^2/4\le h\le0,\quad -c^2r^2/2\le e\le0,\quad
 0<p_r=e^h(1+e)\le1,\quad 0<v=q(1+e)\le1 .
$$
The only nonconstant harmonic has $L_k=Y/(pq)$, $B_k=-Y$. Therefore
$$
   \mathcal W_{\rm rim}-1=\frac{a^2}{2}\int_0^1
          r^{2k}(-K_r)\left(\frac{v+k/q}{k^2+A}\right)^2 dr.       \tag{1}
$$
Indeed at this regular pole $v\to1$, $A\to-1$, $p\ell$ and $vp m$ are $O(p)$, so $\mathcal W\to1$. Furthermore $K=c^2q^4-a^2 r^{2k-4}e^{-4h}$ decreases outwards, and $A_r=-p^2K_r$. This also covers $d=a=0$ and the umbilic case $a=0$.

For a uniform denominator bound use $p_{tt}=-c^2p q^4+Y^2/p^3$. The decreasing $q$ and the cancellation of the two terms proportional to $c^2p p_rq^4$ imply
$$
 \frac{d}{dr}(v^2+c^2p^2q^4)
       \le 2Y^2p_r/p^3\le 2a^2e^{3c^2/4}r^{2k-3}.
$$
Since the first expression inside parentheses starts at one, $A=-(v^2+c^2p^2q^4)+Y^2/p^2>-1.057$. For every $k\ge2$ it follows that
$$
 0<\frac{v+k/q}{k^2+A}\le
     \frac{1+k\sqrt{1.15}}{k^2-1.057}
     \le\frac{1+2\sqrt{1.15}}{4-1.057}<1.071 .
$$
The middle rational function decreases for $k\ge2$ by differentiation.

Differentiating the two terms of $K$, with $p\le r$, $-h_r\le c^2r/2$ and $e^{-4h}<3.36$, gives
$$
 \int_0^1r^{2k}(-K_r)\,dr
 \le \frac{4c^2d}{2k+2}
     +3.36a^2\left(\frac{2k-4}{4k-4}+\frac{2c^2}{4k-2}\right).
$$
This is $<0.152$ for $k=2$. For $k\ge4$ use $2k+2\ge10$, $(2k-4)/(4k-4)<1/2$ and $4k-2\ge14$, giving $<0.124$. Formula (1) is at most $(0.15)^2(1.071)^2(0.152)/2<0.002$. These estimates apply to a true disk with varying $K$ as well as a constant-curvature disk.

## A condition on a proposed bridge

If the bridge only satisfies Codazzi, its actual mean Gauss error $E=\ell n-m^2+p''/p$ enters the exact relation
$$
 \int_{T_B}^{\rm rim}p^2K'\|h_*\|^2\,dt
   =\mathcal W(T_B)-\mathcal W_{\rm rim}
          +2\int_{T_B}^{\rm rim}vp\langle E\rangle\,dt .
$$
For an exact mean solution between the prescribed ends this proves the claimed lower bound. For a prospective meridian one also has a shape-independent necessary test if both principal curvatures must have magnitude at most $B$. Put
$$
 d_1(t)=\sup_{k=2,4,\ldots}\frac{k}{|k^2+A(t)|},\qquad
 d_0(t)=\sup_{k=2,4,\ldots}\frac{1}{|k^2+A(t)|}.
$$
Whenever these are finite, Parseval and the triangle inequality give
$\|h_*\|\le pB(d_1+|v|d_0)$. Thus the full requested bridge would require
$$
       B^2\int_{T_B}^{\rm rim}p^4(K')_+
                    (d_1+|v|d_0)^2\,dt>0.0025 .
$$
For a closed surface with diameter $D$ and reach at least $D/10$, the curvature bound $B=10/D$ is necessary. Neither this meridian test nor the signed condition proves that a given bridge exists. A resonance on the bridge requires the undivided identity for those specific modes; the divided inequalities above make no claim across such a resonance.
