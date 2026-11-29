# R347 — A transverse axial flow certifies the whole closed normal tube

**Status: proved.** The following global criterion applies to any specified connected closed $C^2$ immersion satisfying its inequalities. Its application to an interpolating bridge remains conditional until that bridge is verified.

## The closed-surface criterion

Set $h=.78$, $w=.02$ and define an odd $C^1$ function $\lambda$ by, for $z\ge0$ and $t=z-h$,
$$
 \lambda(z)=
 \begin{cases}
 0,&t\le0,\\
 t^2/(2w),&0\le t\le w,\\
 t-w/2,&t\ge w.
 \end{cases}
$$
Then $W(x,y,z)=(x,y,\lambda(z))$ is globally one-Lipschitz. Let $X:M\to\mathbb R^3$ be a $C^2$ immersion of a connected compact oriented surface without boundary. Suppose, for one continuous unit normal $\nu$ and $r>0$,
$$
 |\kappa_i|<1/r,\qquad W(X)\cdot\nu>r
$$
at every material point. Then $X$ is embedded and the reach of its complete image is at least $r$.

For $|v|<r$ the normal offset $X_v=X+v\nu$ is an immersion with the same normal. The Lipschitz estimate gives
$$
 W(X_v)\cdot\nu\ge W(X)\cdot\nu-|v|>0.
$$
Choose a sphere of radius $B>\max(h+w,\sup|X|+r)$. The zero set of $W$ is the axis segment $x=y=0$, $|z|\le h$; the displayed inequality excludes it from every offset. Along any other flow line
$$
 \frac d{d\tau}|X|^2=2(x^2+y^2+z\lambda(z))>0.
$$
If its horizontal radius is positive, that radius grows exponentially. Otherwise $|z|>h$ and its axial modulus grows without bound. Each positive-time trajectory from an offset point therefore meets the reference sphere exactly once and transversely. The globally Lipschitz $C^1$ field has a unique complete flow with $C^1$ dependence. Flow projection onto the sphere is a submersion near the offsets whose kernel is the line spanned by $W$.

Its restriction to each $X_v$ is a local diffeomorphism because $W(X_v)\cdot\nu>0$. Compactness makes it a covering of the sphere: the image is both open and closed. Connectedness of $M$ and simple connectedness of the sphere make this covering one-sheeted. Thus each offset is an embedding.

The offsets are also mutually disjoint. For a fixed reference-sphere point $q$, write their unique points on its orbit as
$$
 X_v(p(v))=\Phi_{\tau(v)}(q).
$$
The inverse function theorem gives $C^1$ dependence on $v$. Differentiate and take the dot product with $\nu(p(v))$; the offset tangent contribution vanishes, leaving
$$
 1=\tau'(v)\,W(X_v)\cdot\nu(p(v)).
$$
Hence $\tau'(v)>0$. Different values of $v$ give distinct points even when their material labels differ. The complete normal-coordinate map is injective on $M\times(-r,r)$. Every point at distance less than $r$ from the compact image has a nearest point and its displacement is normal. This injectivity proves uniqueness of that nearest point and the claimed reach.

The proof uses a global flow and ordering of every offset, so it pays the nonlocal part of reach as well as the curvature part. A positive ordinary three-dimensional radial support is not required.

## Quantities already paid for the exact R346 input

The [R346 continuation](R346-exact-transmitted-strong-mother-full-reach.md) has, along each fixed material line,
$$
 \nu\cdot N_0>.394,\qquad |\nu\cdot T_0|<.375.
$$
Thus for any two radii on that line,
$$
 \nu_{xy}(s,u)\cdot\nu_{xy}(x,u)>.394^2-.375^2>0.
$$
The true meridional normal curvature is $l=-\mu^2H\le0$, where $H$ is the positive harmonic mean of its Riemann variables. Gauss–Weingarten and the initially vertical tangent give
$$
 D_{xy}(x,u):=X_{xy}(x,u)-\gamma(u)
 =\int_0^x(x-s)(-l(s,u))\,\nu_{xy}(s,u)\,ds .
$$
Consequently $D_{xy}\cdot\nu_{xy}\ge0$. With R346's actual support bounds $h_\gamma>.854$ and $|h_\gamma'|<.440$,
$$
 X_{xy}\cdot\nu_{xy}>.854(.394)-.440(.375)>.1714.
$$
Both true collars satisfy $|z|\le.770001<h$, so this is also $W(X)\cdot\nu>.1714$. The unperforated retained R327 central mother has $X\cdot\nu>.58545$ and $|z|\le.350001$; hence its horizontal support is $>.2354$.

On the complete original R329/R332 M15 disk translated to mean height $1.55$, the registered bounds are
$$
 z>1.547,\quad \nu_z\ge(1+.00201^2)^{-1/2},\quad
 |\nu_{xy}|<.00201,\quad |X_{xy}|<.675001.
$$
Here $\lambda(z)=z-.79>.757$, giving $W(X)\cdot\nu>.755$. Reflection gives the same result for the lower disk.

These exact pieces satisfy the transverse inequality for $r=.115$ and already have the necessary curvature bounds. A specified physical bridge that matches their true two-jets and satisfies $W(X)\cdot\nu>.115$ and $|\kappa_i|<1/.115$ would therefore give a complete closed mother with reach at least $.115$. Restoring the original arms additionally uses their established tangent-ball height separation, so the bridge must remain in the appropriate upper/lower slab. The same bridge must also pay its own diameter bounds and common-metric error.

No interpolated field, sampled bridge or new endpoint is certified merely by this criterion. The actual finite bridge and its same-metric refinement are the remaining problem.

The detailed derivation is also recorded in [the axial-offset note](../notes/2026-11-29-3f95-strong-axial-normal-offsets.md). Astra-visible-flex-3f95e8ce-20261129; 2026-11-29.
