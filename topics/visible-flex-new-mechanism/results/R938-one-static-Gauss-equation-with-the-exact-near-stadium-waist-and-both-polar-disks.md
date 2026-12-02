# A single static Gauss equation with the untruncated near-stadium waist and both genuine poles

Use the particular [new near-stadium waist and rotational material](R938-one-near-stadium-carrier-with-five-phase-marks-and-a-static-rotational-cap-equation.md). This is a spatial boundary problem for one embedding. Its material metric is $dt^2+p(t)^2du^2$, $u$ is genuine $2\pi$-periodic waist arclength, and the cap coordinate $t$ increases from its straight vertical waist toward the pole. At the genuine spherical join $p=p_s>0$, $p'=h_s$ and $p'^2+K_s p^2=1$; the new disk has $K_s=1$. The cylindrical waist has half-width $.01$ and the prescribed planar oval curvature is the smooth nonpolynomial function $\kappa(u)$. Its period is $\pi$ and its mean is one. It has two exact open subarcs of constant positive curvature $10^{-4}$. All of these are material data. The [implemented static fit](../scripts/r938_one_static_near_stadium_cap_with_exact_Codazzi_and_true_disk.py) retains those subarcs at every angular truncation.

We seek a centrally periodic, reflection-symmetric cap as a choice of candidate space. The symmetry is imposed on the candidate. It is not a uniqueness assertion for arbitrary $C^2$ caps with this waist. In the circular and inward meridional orthonormal frame write its signed shape entries as $l,m,n$. The two spatial Codazzi equations, including throughout the mixed-curvature shoulder, are
\[
  (pl)_t=m_u+p'n,\qquad (p^2m)_t=p n_u .
\]
Their true waist trace is $(l,m,n)=(\kappa(u),0,0)$. The remaining scalar equation is $ln-m^2=K=-p''/p$. In particular none of these equations divides by $l$ or prescribes a positive root of the scalar Gauss equation at a saddle.

## Retain the full marked curve exactly

The rotational second form $b_0$ on the same metric has $l_0=\sqrt{1-(p')^2}/p$, $m_0=0$, $n_0=K/l_0$, continued as the positive spherical second form on the disk. On the annulus add to $b_0$ the exact Codazzi tensor
\[
        ((\kappa(u)-1)/p(t),\,0,\,0).
\]
In particular the curvature of the prescribed planar belt is exactly the requested function, including the compact smoothing layers. To carry this term onto the actual disk, put
\[
  \beta(u)=\tfrac12\int_{u-\pi}^{u}\sin(u-v)(\kappa(v)-1)\,dv .
\]
It is the unique $\pi$-periodic solution of $\beta''+\beta=\kappa-1$, by differentiation at the two endpoints and exclusion of the frequency-one homogeneous kernel. On the round disk the tensor $B(\Phi)=\operatorname{Hess}_g\Phi+K_s\Phi\,g$ always satisfies Codazzi: alternating the Hessian derivative cancels the derivative of $K_s\Phi g$. Choose a smooth radial $\eta$ equal to one in a neighborhood of the annular join and zero in a neighborhood of the pole. With $\Phi=p\eta\beta$, the three entries of $B(\Phi)$ in the collar frame are
\[
  l=\eta(\kappa-1)/p+p'\eta_t\beta,\qquad
  m=\eta_t\beta',\qquad n=(2p'\eta_t+p\eta_{tt})\beta .
\]
This follows from $p''=-K_sp$ and the spherical first integral. Thus the complete tensor agrees on a collar with the annular lift and extends regularly through the pole. It need not itself satisfy Gauss; independent disk functions remain free even in the interior where this one cutoff is zero. The coded clipped quintic cutoff is $C^2$, piecewise smooth, sufficient for continuous second-form matching and weak Codazzi.

For the unsmoothed stadium, set $R=.36$, $d=\pi R/2$ and reduce $u$ to $s\in[-\pi/2,\pi/2]$ modulo $\pi$. The unperturbed $\beta$ on the two pieces is
\[
 \beta_{\rm st}(s)=
 \begin{cases}
 R^{-1}-1-R^{-1}\cos d\cos s,&|s|\le d,\\
 -1+R^{-1}\sin d\sin|s|,&d\le |s|\le\pi/2 .
 \end{cases}
\]
It has matching values and first derivatives at the joins. Convolution by the same normalized even bump and multiplication by $1-10^{-4}$ give the true $\beta$ for the new waist. Its arclength normal angle likewise comes from convolution of the continuous piecewise primitive: for $u=j\pi+s$ it is $j\pi+\mathrm{clip}(s,-d,d)/R$ before smoothing and addition of the linear $10^{-4}u$ component. The exact target is specified by these integrals. Floating quadrature of a knot-split integral is an approximation to them.

## A free annular normal component and the exact disk traces

For an even positive angular frequency $k$, take $l=L(t)\cos ku,\ m=M(t)\sin ku,\ n=N(t)\cos ku$. Any chosen incremental $N$ with zero inlet gives
\[
 (p^2M)'=-kpN,\qquad (pL)'=kM+p'N,\qquad (L,M)(0)=(0,0).
\]
Equivalently choose $F(0)=F'(0)=0$ and use
\[
 M=kF/p^2,\qquad N=-F'/p,\qquad
 L=\frac1p\int_0^t\left(\frac{k^2 F}{p^2}-\frac{p'}p F'\right)ds.
\]
This also gives the zero sector with $M=0$. Integrating $F'=-pN$ shows that no annular normal component of the indicated regularity is lost. The finite numerical basis uses increasing radial polynomials for $F$ and even $k$.

On the genuine spherical disk take $\Phi_k(t)\cos ku$. Its signed entries are
\[
 L=(K_s-k^2/p^2)\Phi_k+(p'/p)\Phi_k',\quad
 M=-k(\Phi_k'-(p'/p)\Phi_k)/p,\quad
 N=\Phi_k''+K_s\Phi_k .
\]
For $k\ge2$ all three prescribed seam entries therefore determine the true scalar two-jet uniquely:
\[
 \Phi_k=\frac{p_s^2}{1-k^2}(L+h_s M/k),\qquad
 \Phi_k'=h_s\Phi_k/p_s-p_s M/k,\qquad
 \Phi_k''=N-K_s\Phi_k.
\]
For $k=0$ choose $\Phi_0=L/K_s$, $\Phi_0'=0$, then $\Phi_0''=N-K_s\Phi_0$. This fixes the free gauge: adding a multiple of the spherical height harmonic changes no tensor and has nonzero normal derivative at a nonpolar seam. No frequency-one inverse has been used. On a round disk the potential representation also covers all smooth Codazzi tensors. In fact solving $\nabla\Phi=v^\flat$, $\nabla_i v^j=B_i{}^j-K_s\Phi\,\delta_i{}^j$ is a flat affine first-order system: in its first component the integrability condition is the symmetry of $B$, and in its second the curvature terms cancel by the constant sectional curvature formula, leaving exactly Codazzi. A simply connected disk has no additional monodromy. For the finite numerical columns only the forward formula is needed.

Put $r=\tan(\theta/2)$ with $\theta$ angular distance from the disk pole, $r_s$ its positive seam value and $y=(r/r_s)^2$. For each $k$ write
\[
 \Phi_k=y^{k/2}\,[a+b(y-1)+c(y-1)^2+(y-1)^3P_k(y)] .
\]
The three boundary jets fix $a,b,c$ by a nonsingular triangular system ($y_t\ne0$ at that join). The freely variable polynomial $P_k$ changes the disk shape while leaving all three traces exact. Each $r^k\cos ku$ times a polynomial in $r^2$ is a true Cartesian polynomial on stereographic disk coordinates, including its center. The source evaluates the tensor jets of these monomials without dividing by $p=0$. Infinite smooth radial freedom with the specified seam jets can instead use arbitrary smooth $P_k$ on the closed radial interval in the smooth fixed-frequency class. The above extension gives one spatial second form with exact matching of all entries and the actual waist even for a finite truncation. Codazzi holds distributionally through the joins; with continuous $b$, integration by parts cancels the two equal traces on each seam.


## Releasing the same true angular layer in all three tensor components

Keeping only the prescribed nontrigonometric lift in $l$ while fitting trigonometric polynomials in $m,n$ is too restrictive. At a positive-curvature annular latitude with $p>0$, let $l=(\kappa-1)/p+T_1$, $m=T_2$, $n=T_3$ with finite trigonometric polynomials $T_i$. If Gauss holds then $\kappa T_3$ is a trigonometric polynomial. On each of the two open arcs of different constant curvature, the corresponding trigonometric identity extends around the whole circle. Subtracting gives $T_3=0$ and hence $K=-T_2^2\le0$, a contradiction. The first scientific space therefore releases nontrigonometric variations in all three components.

For any one smooth even $\pi$-periodic real function $h(u)$ and any radial $f$ with $f(0)=f'(0)=0$, define
\[
 J(t)=\int_0^t f/p^2,\qquad I(t)=\int_0^t p'f'/p,\qquad
 (\delta l,\delta m,\delta n)
 =\left(-\frac{Jh''+Ih}{p},-\frac{f h'}{p^2},-\frac{f'h}{p}\right).
\]
Substitution verifies the two Codazzi equations with zero waist trace. Write $H$ for the genuine $\pi$-periodic Green solution $H''+H=h$, given by the same integral kernel as $\beta$. For the disk extend a scalar potential of the form $U(t)h(u)+V(t)H(u)$. At its annular boundary choose
\[
 U_0=-p_sJ,\qquad V_0=p_s(J-I)+h_s f,\qquad
 U_1=h_sU_0/p_s-f/p_s,\quad V_1=h_sV_0/p_s,
 \qquad U_2=-f'/p_s-K_sU_0,\quad V_2=-K_sV_0 .
\]
All right-hand quantities here are boundary values. In fact $(\Phi_t-h_s\Phi/p_s)_u=p_s\delta m$, and $(1+\partial_u^2)\Phi=p_s^2\delta l+h_sf h$, giving the first four formulas. The last two match the normal-normal component. Thus no high-frequency data are discarded at the sphere. The two radial extensions can be cut to zero on an inner disk and the independent regular disk potentials kept available. In the actual unit disk, for a prescribed jet $(a,b,c)$ one such extension uses
\[
 \eta(t)\left[a\cos\tau+b\sin\tau+\tfrac12(c+a)\tau^2\right],\qquad \tau=t-t_s.
\]
This preserves an exact radial harmonic solution when $c=-a$. The new angular columns are the true $\beta$, the difference between that $\beta$ and the width-$.08$ smoothing of the same stadium primitive, and $10^{-4}/\kappa$. The last profile uses the strictly positive true waist curvature. Its derivative varies through the entire compact smoothing layer, which is sampled separately when testing a trial. The localized primitive difference changes the sharp curvature contribution in $h''$ with smaller angular primitive and first derivative. The displayed equations are exact for the defining functions; their numerical values use knot-split quadrature.

The old sphere-seam obstruction is genuinely removable in this space, as an exact statement about that seam. Two radial $f$ columns for $h=\beta$ are positive smooth-piece bumps on $(.02,.06)$ and $(1.32,1.38)$ with value and first derivative zero at both endpoints (the implementation uses rescaled $x^3(1-x)^3$). Their $J$ integrals are strictly positive. By integration by parts $I/J$ is the weighted mean over their supports of
\[
 C(t)=(p')^2+Kp^2=v^2+\sin\theta\cos\theta\,v',
\]
with weights $f/p^2$ and $p=\cos\theta,\ v=\theta'$. On the first support $a=2t\le.12$, $v\le(10/4)a^3$, $v'\le15a^2$ and $\theta\le.015$, giving $C<.01$. On the second support $c=(t-.66)/.74>.89$ and $v=S(c)\ge1-10(.11)^3$, $v'\ge0$, giving $C>.97$. Thus the two real $(J,I)$ vectors are independent. A real linear combination has $J=I=1$ at the seam and $f=f'=0$ there. Its full annular increment at this seam is $(-(\kappa-1)/p_s,0,0)$. Its disk continuation is exactly $-p(t)\eta(t)\beta(u)$: the boundary radial jet has $V=0$ through degree two and $(U,U',U'')=(-p_s,-h_s,p_s)$, and $p''=-p$ on the unit disk. It cancels the entire original angular carrier on that disk. Independent interior polar columns and other nontrigonometric traces can still change the actual disk. This exact cancellation proves neither Gauss on the intervening shoulder nor the geometric budgets of its spatial development.

## What the remaining equation and the positions establish

If this global field satisfies $ln-m^2=K$ throughout, the full Gauss–Codazzi system develops to a genuine closed isometric immersion on the simply connected reflected material sphere. The initial waist position and its frame agree with the actual planar oval times a vertical interval. The opposite cap is its reflected copy glued to that belt; the collar data match to the required two-jets. Equivalently develop from the entire given closed belt, using flatness to identify meridian frames and the single Cartesian value at each pole. In a numerical trial the meridional development alone can have an angular mismatch or pole spread even when the prescribed frames stay orthonormal.

Thus the fitted Gauss residual is read on an independently displaced spatial grid and the global meridian positions are checked separately. Differentiating those *positions* gives the actual three sampled Gram components and the tested regular-latitude tangent normals; relying on the prescribed frame normal would give the wrong geometry before compatibility is achieved. A round-coordinate singular pole must be checked using true limits or a valid Cartesian chart. The returned finite samples and numerical curvature controls do not establish whole-surface reach, injectivity, or solver-accuracy convergence.

For an exact embedded solution of this single static boundary problem, shifting the marked material longitude by the quarter-phase path preserves the same rotational metric at every time. As unmarked sets all those basic images coincide. The separate localized rigid marks and strict actual geometry margins from the [phase construction](R938-one-near-stadium-carrier-with-five-phase-marks-and-a-static-rotational-cap-equation.md) are required to obtain changing unmarked images. The static solution has to supply its own initial diameter and its own normal tube; neither is inherited from the near-stadium comparison carrier.
