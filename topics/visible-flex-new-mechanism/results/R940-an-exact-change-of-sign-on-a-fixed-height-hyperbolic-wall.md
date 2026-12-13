# An exact change of sign on a fixed-height hyperbolic wall

**Proved.** Fix $V,w>0$, $\sigma=\pm1$ and a sufficiently large finite $k$, for example $k>1000(1+V/w)$. For every sufficiently small $\mu>0$ there is a smooth immersion of
$$
      -w\le x\le2w,\quad |v|\le V,\qquad
            dv^2+\cosh^2(\mu v)dx^2                                \tag{1}
$$
whose signed longitudinal and mixed second form entries on $v=0$ are **exactly** $(-\sigma k\mu,0)$ near the left end and $(\sigma k\mu,0)$ near the right end. The full end germs are the ordinary constant-data solutions. All second form entries are $O(\mu)$ on this fixed strip, and the mixed entry on the central geodesic has absolute value at most $2\mu$. The immersion, after fixing one pose, tends smoothly to a planar rectangle. In a central neighborhood where the sign changes there is no straight segment. On the entire strip no constant-$x$ curve has a straight subarc. The data on $v=0$ divided by $\mu$ have smooth limits as $\mu$ decreases to zero.

This supplies a replacement for the short static interface in [Section 3 of the negative-wall construction](R940-more-than-22-units-of-one-negative-metric-including-the-moving-change-of-seam.md), this time with exact $K=-\mu^2$ throughout. The metric (1) and all its derivatives pass through the sign change. One cannot divide by the longitudinal second form entry there.

## 1. Asymptotic coordinates through the interior

We use the classical sine-Gordon equations and include the needed construction. On a fixed bounded rectangle of auxiliary coordinates $\alpha,\beta$ put
$$
 I=d\alpha^2+2\cos\theta\,d\alpha d\beta+d\beta^2,\qquad
 II=2\mu\sin\theta\,d\alpha d\beta,\qquad
 \theta_{\alpha\beta}=\mu^2\sin\theta,\quad 0<\theta<\pi .           \tag{2}
$$
Indeed the only possibly nonzero Christoffel pairs have equal lower indices. In the order $\alpha,\beta$ they are
$$
 (\cot\theta,-\csc\theta)\theta_\alpha,\qquad
 (-\csc\theta,\cot\theta)\theta_\beta .
$$
These give $K=-\theta_{\alpha\beta}/\sin\theta$ and the Codazzi identities for (2) by substitution. Also $\det II/\det I=-\mu^2$. Thus integration of the compatible frame system gives the immersion on the rectangle, with smooth dependence whenever the data vary smoothly. For instance one can integrate first on one coordinate axis and then along parallel lines of the other family. The discrepancy in the first differential equation solves a homogeneous linear equation by Gauss and Codazzi. The position is obtained by integrating the two frame derivatives of the position, which have equal cross derivatives. Any straight segment on the surface must follow a coordinate line by the second form. Neither family contains a geodesic subarc if both $\theta_\alpha,\theta_\beta$ are everywhere nonzero by the displayed Christoffel symbols.

To choose data, start with
$$
 \varphi(\alpha)=\sigma\arctan(k/2)\tanh(\alpha/r),\qquad
 \omega(\beta)=\epsilon(\beta_*-\beta),\qquad
 \beta_*=\sigma\, .65kw,
$$
where $r>0$ is small and then $\epsilon>0$ is sufficiently small. At $\mu=0$ set $\theta=\pi/2+\varphi+\omega$. The metric then develops into the plane by the sum of two curves starting at the origin with derivatives
$$
         (\cos\varphi,-\sin\varphi),\qquad(-\sin\omega,\cos\omega).
                                                                    \tag{3}
$$
First set $\epsilon=0$. The plane coordinates will be denoted by $x,v$. The inverse is given by
$$
         x=\int_0^\alpha\cos\varphi,\qquad
         \beta=v+\int_0^\alpha\sin\varphi .
$$
It is defined over a neighborhood of the closed rectangle (1), with image inside a bounded auxiliary rectangle since $\cos\varphi$ has a positive lower bound for fixed $k$. These choices can be made uniformly for small $r$. Choose the auxiliary rectangle with a little additional room and containing both coordinate axes up to its edges. On $v=0$ as $r\to0$ we have uniformly on any compact range away from $x=0$
$$
       2\tan\varphi(\alpha(x))\longrightarrow \sigma k\,\operatorname{sign}x,
       \qquad \beta(x,0)\longrightarrow \sigma k |x|/2 .            \tag{4}
$$
The first limit uses the bound $|\alpha|\ge |x|$. The second follows by integrating the bounded tangent of $\varphi$ in the $x$ coordinate.

Use the two collar intervals
$$
                  [-w,-.70w],\qquad [1.70w,2w].                    \tag{5}
$$
At the left collar the limiting signed $\sigma\beta$ is at most $.50kw$, and at the right collar it is at least $.85kw$. Fix $r$ so the inequalities with $.55kw$ and $.80kw$ respectively hold and the first limit in (4) is within $.01k$ there.

Now take $\epsilon>0$ small. The developing map (3) remains invertible on the required set. This follows for example by composing with the unperturbed inverse on a slightly larger closed plane rectangle. The resulting map is close to the identity in one derivative there, and the inverse at the requested points follows by contraction in the extra margin. We can impose $\cos(\varphi+\omega)>0$ throughout the auxiliary rectangle. On both collars at $v=0$, $\omega$ and $\varphi$ have strictly opposite signs by (4)–(5). This is the use of the unequal lengths of the two halves.

The tensor $II/\mu$ has a well-defined limiting expression in the plane, with coefficients
$$
    \left(
      \frac{2\cos\omega\sin\varphi}{\cos(\varphi+\omega)},\
      \frac{\cos(\varphi-\omega)}{\cos(\varphi+\omega)},\
      \frac{2\cos\varphi\sin\omega}{\cos(\varphi+\omega)}
    \right).                                                        \tag{6}
$$
In fact the two rows of the inverse differential of (3) are $(\cos\omega,\sin\omega)$ and $(\sin\varphi,\cos\varphi)$ divided by $\cos(\varphi+\omega)$. For sufficiently small $\epsilon$ the first coefficient in (6) is within $.02k$ of $-\sigma k$ and $\sigma k$ on the respective collars at $v=0$. The middle one is strictly between zero and one there by the opposite signs, with a uniform strict margin for fixed choices. Over the whole rectangle it can be kept within $.1$ of one.

## 2. Exact metric at positive $\mu$

On the same auxiliary rectangle solve
$$
 \theta(\alpha,\beta)=\pi/2+\varphi(\alpha)+\omega(\beta)
     +\mu^2\int_0^\alpha\int_0^\beta\sin\theta(u,t)\,dt\,du .
$$
This is a contraction in the uniform norm for sufficiently small $\mu$. Differentiation of the integral identity gives smoothness and convergence to the original data in every fixed derivative norm, including smooth dependence at $\mu=0$. In particular $0<\theta<\pi$, and $\theta_\alpha,\theta_\beta$ retain their nonzero signs on this fixed compact rectangle. Their original minimum absolute values can be very small.

Take the unit speed geodesic starting at the origin with initial direction given by the horizontal direction in (3) there. The metric at the origin is unchanged. Take Fermi coordinates along the geodesic using the transverse direction that corresponds at the origin to the positive vertical direction in (3). At $\mu=0$ this gives the previous inverse on a neighborhood of (1). Smooth dependence of the geodesic equations on a compact set with the chosen extra margin ensures that (1) stays in the auxiliary domain with regular Fermi coordinates, and that the maps converge in every fixed derivative norm. The Jacobi equation $J''=\mu^2J$, $J(0)=1,J'(0)=0$ gives **exactly** (1) for all the positive $\mu$ here. The second form after division by $\mu$ converges smoothly to (6).

In particular the central geodesic data $a,b_1$ in the unit frame in order $x,v$ obey on (5)
$$
     .97 k\mu < |a| <1.03 k\mu,\qquad
     0<b_1/\mu<1-\delta_*                                         \tag{7}
$$
for some $\delta_*>0$ independent of sufficiently small $\mu$. The signs of $a$ there are the prescribed ones. At the origin $a=0$ since the horizontal direction in (3) is along the first asymptotic line there. On the whole geodesic $|b_1|<2\mu$. The immersion so far is free of straight segments by (2).

## 3. Returning to constant end data

Modify the geodesic entries in each collar (5), keeping them on its inner half and interpolating with smooth cutoffs on the next quarter to the required constant pair, which is retained on the outer quarter. In each case (7) with the lower inequality on $b_1$ relaxed to zero holds there. Use the [horizontal continuation equations](R940-fixed-width-for-oscillating-curvatures-on-the-intersecting-closed-annuli.md), Section 1, on that collar with normal chosen to give positive first entry. For clarity put
$$
 z_\pm=\mu W_\pm=(b_1\pm\mu)/a
$$
in the resulting normal convention. Then $z_+>0>z_-$ and their two absolute values are between $\delta_* /(1.03k)$ and $2/(.97k)$ initially. Extend the collar data smoothly to the line with slightly relaxed strict bounds. One can first extend a little by the original data and then interpolate to constants. The characteristic sources are $-(J'/J)z_\mp(1+z_\pm^2)$ and the speeds are $-z_\mp/J$. Thus on $|v|\le V$ the two absolute values stay separated from zero and below $3/k$ by the fixed-width estimate, since the sources are $O(\mu^2)$ in this box.

The new solutions agree with the old immersion up to placement through the height on an open interval in the inner half of each collar. To justify uniqueness there we must also know that the old immersion has a regular longitudinal first entry in the domain of the comparison. At $\epsilon=0$, $\mu=0$ the first entry of (6) is $2\tan\varphi$, independent of height in plane coordinates, and has the stated collar margins. The second is one. Hence for the sufficiently small fixed $\epsilon$ and subsequently small $\mu$, throughout (5) and $|v|\le V$ the old $a$ has its sign and magnitude at least $.95k\mu$ and $|b_1|<1.2\mu$. The characteristic equations are regular there with both speeds below $3/k$, regardless of whether the old $|b_1|$ everywhere stays below $\mu$. To see uniqueness it suffices to subtract the two diagonal systems on this region and integrate the differences along one set of characteristics. Since $3V/k<.003w$, an open interval centered in the inner half of the collar has its full backward cones inside that half. This proves agreement. On a smaller interval at the exterior end the data are constant through their domains of dependence, so the same argument gives the claimed constant germs.

Fix the frame and position of each new piece by its agreement with the old one. The new pieces have second form $O(\mu)$ by the formulas in terms of $z_\pm$, and the third entry is nonzero there since it is $(b_1^2-\mu^2)/a$ and the two $z$ signs stay strict. Hence no vertical geodesic in the attached pieces can contain a straight subarc. This property also holds in the retained center by Section 1. Smooth convergence on the attached pieces follows from the scaled equations, whose initial values and coefficients vary smoothly including at $\mu=0$ with the two scaled values separated. After restoring the chosen normal this proves the result.

One can therefore take a sign change of arbitrarily short prescribed length, followed by ordinary geodesic data on both sides, and retain the exact metric (1). The choices of $k$ and of the smallness threshold for $\mu$ can depend on that length. The construction uses a fixed pose up to spatial rigid motion during the arm clocks. The motion of the surrounding material and its attachment to the closed body require their own checks.
