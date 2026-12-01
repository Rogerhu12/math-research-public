# Closed isometric surfaces with two temporal Fourier harmonics

Let $X$ be a $C^2$ immersion of a compact connected oriented surface without boundary in $\mathbb R^3$. Suppose the spatial differential of $Y_t$ is a real trigonometric polynomial of degree at most two in a common time angle, with $dY_0=dX$ and $dY_t^\top dY_t=dX^\top dX$ on an open time interval. The coefficients of $dY_t$ have one continuous material derivative, and the corresponding spatial positions have two. Then every $Y_t$ is congruent to $X$ by a proper Euclidean motion. Translations may depend arbitrarily on time when only the differentials have prescribed degree.

The proof uses the degree-one theorem and the quaternion polynomial for finite coframes in [the finite-frequency material-frame result](R940B-finite-temporal-Fourier-coframes-and-their-material-rotation-axes.md). It gives no rigidity conclusion for three or more temporal frequencies, unequal noninteger clocks, or arbitrary material-dependent rational poles.

## The closure equations on a stratum with two distinct axes

Use $Q_a(t)$ for ordinary right-handed rotation about a unit vector $a$. First consider
$$
 dY_t=R_t\,dX,\qquad R_t=Q_a(t)Q_b(t),\qquad h=a\cdot b,\qquad -1<h<1.
$$
The axes here need only be $C^1$ on this open stratum. Write $n$ for the oriented unit normal of $X$. At one material label identify a positively oriented orthonormal tangent pair with its images $e_1,e_2$ under $dX$. For any material direction $u$ there is a unique $\Gamma(u)\in\mathbb R^3$ such that
$$
 da(u)=\Gamma(u)\times a,\qquad
 db(u)=\Gamma(u)\times b+h_u d,\qquad d=\frac{a-hb}{1-h^2}.
$$
Indeed, after subtracting $h_ud$ from $db(u)$, the two variations preserve both unit lengths and their mutual dot product. An independent pair with fixed Gram matrix has precisely the three rotational variations, and no common nonzero infinitesimal stabilizer.

Write $[A]_\times v=A\times v$. The axial vector of $R_t^\top\partial_u R_t$ is
$$
 A_u(t)=(R_t^\top-I)\Gamma(u)+h_u U_t,\qquad
 U_t=\sin(t)d-(1-\cos t)b\times d.
$$
The first term follows by varying both axes by common conjugation. For the second term differentiate Rodrigues' formula for $Q_b$ with $db=d$, then multiply on the left by $Q_b^\top$. Closure of $R_t dX$ gives $A_1\times e_2-A_2\times e_1=0$. Its three scalar components are
$$
 n\cdot A_i=0\quad(i=1,2),\qquad
 e_1\cdot A_1+e_2\cdot A_2=0.                                      \tag{1}
$$
In particular
$$
 \Gamma(u)\cdot(R_t n-n)=-h_u\,n\cdot U_t.                          \tag{2}
$$

If $n\ne\pm b$, then $\operatorname{span}_t(R_t n-n)=\mathbb R^3$. To see this, set $a=e_z$, rotate the horizontal coordinates so $b=(s,0,h)$ with $s=\sqrt{1-h^2}$, and choose the positively oriented basis $e=(h,0,-s)$, $f=(0,1,0)$ in $b^\perp$. Decompose $n=(n\cdot b)b+A e+B f$ with $A^2+B^2>0$. Identify the horizontal projection with a complex number. Its second temporal harmonic in $R_t n$ is $(1+h)(A+iB)e^{2it}/2$, whose real coefficient vectors span $a^\perp$. Any vector annihilating all differences is consequently parallel to $a$. Its remaining first harmonic in $a\cdot R_t n=a\cdot Q_b(t)n$ has nonzero amplitude $s\sqrt{A^2+B^2}$. Hence the annihilator vanishes. This concerns the differences from $n$ even when the curve itself is affine-planar in one of the excluded cases.

It follows from (2) that wherever $n\ne\pm b$ and $h_u=0$, one has $\Gamma(u)=0$ and $da(u)=db(u)=0$. At a regular label the two axis fields therefore factor locally through the single scalar $h$ in $C^1$ submersion coordinates. Their differentials each have rank at most one there.

If $n=\pm b$, the last term of (2) vanishes since $U_t\perp b$. Now $R_t n=Q_a(t)n$ and the differences span $a^\perp$. Thus $\Gamma(u)=\lambda(u)a$ and $da=0$ at this label. Put $p=a-hb$, $q=b\times a$, $s=\sqrt{1-h^2}$. The vectors $p/s,q/s$ are an orthonormal tangent pair, with either orientation. Identify $\lambda$ and $dh$ with their tangent vectors using $dX$. Since
$$
 (R_t^\top-I)a=-(1-\cos t)p-\sin(t)q,\qquad
 U_t=\big(\sin(t)p-(1-\cos t)q\big)/s^2,
$$
the last equation of (1) gives
$$
 \lambda\cdot p=-\nabla h\cdot q/s^2,\qquad
 \lambda\cdot q=\nabla h\cdot p/s^2.
$$
Using $db=-\lambda q+dh\,p/s^2$, the two-by-two matrix of $db$ in that tangent pair is
$$
 \frac1s\begin{pmatrix}h_1&h_2\\ h_2&-h_1\end{pmatrix},
 \qquad (h_1,h_2)=(dh(p/s),dh(q/s)).
                                                                    \tag{3}
$$
This is pointwise. No prior identification of $db$ with $dn$ is needed. It has rank two whenever $dh\ne0$, and vanishes for $dh=0$. Together with (2) this settles the critical labels as well.

## Regular non-normal levels cannot terminate in a compact surface

Suppose $dh\ne0$ and $n\ne\pm b$ at one label. On this open set the axes depend locally only on $h$. Along a local level curve, the matrix $R_t$ and its derivative with respect to $h$ are constant. At $t=\pi/2$, quaternion multiplication gives $\operatorname{tr}R_t=(1-h)^2-1$. Its derivative with respect to $h$ is nonzero. Thus $R_t^\top\partial_h R_t$ is a nonzero skew matrix throughout the level component. Closure, evaluated on any transverse direction and any level tangent $v$, gives $(\partial_h R_t)dX(v)=0$. The one-dimensional kernel is locally constant along the level curve. Consequently its image is a straight line segment.

Here is a continuation argument with only $C^1$ axes. Start on that line, choose a unit world vector $e$ along its image, and use $v=e\cdot(X-X_*)$ as the axial parameter. In a neighborhood of the initial label, $(h,v)$ are $C^1$ coordinates. The nearby level segments give
$$
 X=A(h)+vB(h),\qquad e\cdot B(h)=1.
$$
The functions $A,B$ are $C^1$: they are read from the two transverse sections $v=0,\epsilon$. At every compact subsegment of the chosen regular level, $(h,v)$ still give nonsingular local coordinates, and a finite chain of overlapping such strips continues the displayed identity to its far end near the chosen level value $c$. On an overlap the affine functions of $v$ agree on an interval, so both $A$ and $B$ and their derivatives at $c$ agree. In particular at every point of this same level component,
$$
 1\le |\nabla h|_g\big(|A'(c)|+|v|\,|B'(c)|\big).                 \tag{4}
$$
The two derivatives on the right are fixed from the initial transversal. This step prevents loss of regularity at a possible endpoint without appealing to Sard's theorem for a merely $C^1$ scalar.

The axial parameter is bounded because $X(M)$ is compact. Along the chosen level the material curve has unit intrinsic speed in $v$, since $B(c)=e$. At a finite upper endpoint it converges to a label of the compact surface. The value $h=c$ lies strictly between $-1$ and $1$. By (4) its gradient stays nonzero there. It cannot have $n=\pm b$, since on the approaching regular arcs $\operatorname{rank}db\le1$ while (3) would give rank two at that label. The endpoint consequently still has ordinary $(h,v)$ coordinates of the same straight-line type. This contradicts maximality. Thus the hypothesized open set is empty.

We obtain on the full nonparallel stratum that $da=0$. On its regular part $n=\pm b$; on its critical part both $da$ and $db$ vanish pointwise. In particular if the axes are everywhere nonparallel, $a$ is constant on the whole connected surface. Removing this one ambient rigid rotation leaves the single-frequency problem.

## Degeneracies and the whole closed immersion

For completeness consider any Cartesian trajectory of temporal Fourier degree at most two. The original Gram identity extends to the full time circle by the trigonometric identity theorem. The unique proper relative rotation of the two oriented tangent frames is $R_t$. The previously established quaternion representation has constant degree parity on the connected material. Odd parity reduces to degree one. In the even sector its normalized time lift has the global homogeneous formula
$$
 q_t=(1-\tfrac12 s^2|w|^2,\ cs\,w+s^2 v),\qquad
 s=\sin(t/2),\quad c=\cos(t/2),\qquad
 w\cdot v=0,\quad |v|^2=|w|^2(1-|w|^2/4).
$$
Both $w,v$ are $C^1$ in the material. Define $h=|w|^2/2-1$ globally. On $-1<h<1$ the axes
$$
 a=w/2+(w\times v)/|w|^2,\qquad
 b=w/2-(w\times v)/|w|^2
$$
have unit lengths and give exactly this lift. No choice of axes on $h=\pm1$ is required. Since the level in the continuation proof stays at a fixed interior $h$, it cannot exit through an axis degeneracy.

On a nonparallel neighborhood with $dh\ne0$, the preceding results give $a$ constant and $b=\pm n$. Equation (3) then gives $\operatorname{tr}(dn)=0$, so the original patch is minimal. The new normal is $Q_a(t)n$ and the two pushed tangents, after removing the constant proper rotation $Q_a(t)$, are $\cos(t)dX\ \pm\sin(t)n\times dX$. The trace of their pairing with $dn$ is zero: the original shape operator is symmetric and traceless, and its pairing with a quarter turn has zero trace. All these new patches remain minimal. At $dh=0$ in the nonparallel stratum, both axis derivatives vanish pointwise. Hence $dR_t=0$ there and the two second fundamental forms at that label agree.

On the interior of $h=-1$ the spatial differential is constant in time. On the interior of $h=1$, $v=0$ and $R_t=Q_k(2t)$ with $k=w/2$ of unit length. In this one-axis case the normal parts of closure give $n\cdot dk(u)=n\cdot(k\times dk(u))=0$, since $\sin(2t)$ and $1-\cos(2t)$ are linearly independent. If $n\ne\pm k$ then $dk(u)=0$ for every direction, and the second forms agree. On an open patch with $n=\pm k$ the tangent trace in (1) gives $\operatorname{tr}dk=0$, and the same associated-family computation shows both surfaces are minimal there. The interiors of this normal coincidence and its open complement are dense together. Continuity extends the conclusions to their boundary. The nonparallel stratum together with the interiors of $h=\pm1$ is also dense in $M$, since those are disjoint closed level sets. We have proved everywhere
$$
 H_t=H_0,\qquad II_t=II_0\quad\text{on the open set where }H_0\ne0.
$$
Here all mean curvatures and second forms use the consistently transported normal. The second conclusion follows by continuity from the same open subdivision, since nonzero-mean-curvature points have a neighborhood avoiding the minimal patches.

At least one such open set exists. Otherwise $\Delta_g X=2H_0n=0$ makes every Cartesian coordinate constant on the closed connected surface. The continuous tensor $II_t-II_0$ is traceless and weakly Codazzi for the same $C^1$ metric. As in the [one-mean-curvature reconstruction](R940B11-one-mean-curvature-field-on-the-fixed-material-sphere-and-recovery-of-the-full-position.md), in oriented isothermal coordinates its quadratic differential is weakly holomorphic, hence holomorphic. On any genus, vanishing on a nonempty open set implies it vanishes identically. The Gauss–Weingarten equations now give $dR_t=0$ on the whole surface. Integration gives a single proper rotation and translation for each $t$. On a nonorientable material the same argument applies on its compact orientable double cover and descends.

The argument concerns exact families. Its application to the H88 fit is specific: a nonrigid genuine Jacobi first velocity, even after a nonzero scalar rescaling and adding an ambient rigid velocity, cannot be the first derivative of a closed, exactly isometric two-frequency family. Two-axis fits may still generate finite proposals. Actual higher harmonics or material-dependent time denominators release this restriction. Neither the statement nor the proof gives an explicit $10^{-6}$ lower bound for approximate fits.
