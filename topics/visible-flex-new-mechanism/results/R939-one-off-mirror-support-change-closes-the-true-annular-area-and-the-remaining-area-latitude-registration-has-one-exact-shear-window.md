# Closing the area of a physical support bridge and comparing its two registered stretch factors

Consider a smooth family of embedded annuli between marked collars with periodic angular coordinate $u$. The two collars, with their original material coordinates, induce the same area forms throughout the family. The specific candidate in [run 47510244146](../notes/2026-12-05-47510244146-two-released-outer-meridians-match-at-smaller-diameter-and-five-complete-positive-surfaces-pass-the-sampled-ball-orders-as-their-metrics-move.md) had annular areas $12.87623$ and $13.24397$ at its endpoints, despite matching both crossed meridian lengths. The following construction moves the spatial surface while preserving those meridians. It also gives an exact spectrum test for a class of subsequent registrations. Numerical attainment of its scalar roots and differential inequalities requires evaluation on each candidate.

## Moving the physical area with fixed meridians

On the free bridge, use physical height $z$ and horizontal outer normal angle $\phi$. With $n=(\cos\phi,\sin\phi)$ and $e=n_\phi$, take
$$
 X=(hn+h_\phi e,z),\qquad \rho=h+h_{\phi\phi}>0,\qquad
 p=h_z,\quad a=\sqrt{1+p^2},\quad b=h_{z\phi},\quad k=h_{zz}.
$$
Its area density relative to $dz\,d\phi$ is $\rho a$. Add a smooth function $s d(z,\phi)$ to $h$, supported strictly inside the free height interval. If both $d$ and $d_\phi$ vanish on each of the four physical mirror rays, this preserves the four complete spatial meridians with their Cartesian positions and lengths. For example every cosine polynomial times $\chi(z)\sin^2(2\phi)$ has these two zeros. Take $d$ even about each mirror if that symmetry is to be preserved. Let $\rho_d=d+d_{\phi\phi}$. Including the fixed outer pieces in the starting area gives the exact finite change
$$
 A(s)-A(0)=\int\!\left[(\rho+s\rho_d)\sqrt{1+(p+s d_z)^2}-\rho a\right]\,dz\,d\phi .
$$
Thus a root of a single scalar equation enforces equality to the current initial annular area. If the pieces beyond the two marked rims have the common prescribed metric, their areas already agree, as do the areas of the reflected halves when reflection is part of the family.

For any smooth compactly supported change $v$, integration twice in $\phi$ and once in $z$ gives
$$
 A'_h[v]=\int \{a+a_{\phi\phi}-\partial_z(\rho p/a)\}v\,dz\,d\phi
 =\int \left\{\frac1a+\frac{b^2-\rho k}{a^3}\right\}v\,dz\,d\phi . \tag{1}
$$
With $dN=+S\,dX$, the coefficient is $\rho\,\mathrm{tr}\,S$. In particular a nonzero nonnegative $d$ supported on the open set where that coefficient is positive gives a transverse area change. The local sign condition is sufficient. Any other $d$ with nonzero integral in (1) also works. For a rigorous finite interval $|s|\le s_*$ one may use
$$
 |A''(s)|\le M=\int \left[(|\rho|+s_*|\rho_d|)|d_z|^2+
                      2|\rho_d d_z|\right]\,dz\,d\phi .
$$
If $|A'(0)|>s_*M$, every target between the two endpoint areas has a unique root in this interval. A direct bound on $A'$ throughout the interval may give a larger range. The interval must also keep $\rho+s\rho_d>0$ and the geometric conditions being claimed. The area derivative alone controls none of these. When additional parameters change each physical frame and the initial reference, differentiate $A_j(h_j+s_jd_j)=A_0(h_0)$ with fixed $d_j$. For independent infinitesimal changes $v_j$ and $v_0$ the eliminated coefficient is
$$
 ds_j=\frac{A'_{h_0}[v_0]-A'_{h_j+s_jd_j}[v_j]}{A'_{h_j+s_jd_j}[d_j]}.
$$
Each finite trial solves its own physical area equation. A uniform lower bound on the denominator and common strict root brackets give continuous roots throughout a continuous family, with the differentiability of the data.

## Two cumulative coordinates on the true area form

Write each annular area as $\omega_i(x,u)\,dx\,du$ on $[0,1]\times\mathbb R/(2\pi\mathbb Z)$, with $\omega_i>0$ and common total $A$. Define
$$
 P_i(x)=\int_0^{2\pi}\omega_i(x,u)\,du,\qquad
 r_i(x)=A^{-1}\int_0^x P_i(y)\,dy,\qquad
 v_i(x,u)=\frac{2\pi}{P_i(x)}\int_0^u\omega_i(x,w)\,dw .
$$
Both cumulative maps are strictly increasing in their inversion variables. Their Jacobian is $2\pi\omega_i/A$, so that the true area form in $(r,v)$ is $c\,dr\,dv$ with $c=A/(2\pi)$. At the lower collar the input densities agree and cumulative integrals from zero agree. At the upper collar equality of the total and equality of the remaining tail integrals give the same radial coordinate. The angular coordinates agree on both collars by the identical densities there. Hence the composition of the inverse chart of frame $j$ with the chart of frame $0$ fixes both open material collars. Smooth positive densities yield smooth charts. For finite regularity, $C^2$ densities suffice for $C^2$ charts. Any spline or quadrature approximation to $\omega_i$ has to be compared with the actual induced area density before using this identity for the physical metric. Within one annulus the $r$ coordinate is its normalized cumulative area from the marked left boundary. Its level sets depend on the starting material foliation.

## The complete shear budget within these area latitudes

In these coordinates write the initial metric as $(E,F,G)$ and another as $(e,f,g)$, with $EG-F^2=eg-f^2=c^2$. All orientation-preserving area-preserving maps that preserve $r$ take the form $(r,v)\mapsto(r,v+\theta(r))$, since exact preservation implies $\partial_v(v+\theta)=1$. The phase is zero modulo $2\pi$ on the required hard collars. Evaluate $(e,f,g)$ at $(r,v+\theta(r))$, and put $w=\theta'(r)$. Direct multiplication gives
$$
 \operatorname{tr}_{I_0}(\Phi^* I_j)=
 \frac{Gg}{c^2}\left(w-\frac FG+\frac fg\right)^2+\frac Gg+\frac gG. \tag{2}
$$
The generalized eigenvalues are reciprocal. For $\Lambda\ge1$, containing both in $[\Lambda^{-1},\Lambda]$ is equivalent to bounding (2) by $\Lambda+\Lambda^{-1}$. At each $(r,\theta)$, a negative value of
$$
 U=\Lambda+\Lambda^{-1}-G/g-g/G
$$
at any angle rules out that phase. Otherwise intersect over the entire angle circle the closed intervals
$$
 \frac FG-\frac fg-\frac{c\sqrt U}{\sqrt{Gg}}
 \ \le\ w\ \le\
 \frac FG-\frac fg+\frac{c\sqrt U}{\sqrt{Gg}}. \tag{3}
$$
A continuously differentiable phase with derivative in this intersection at each $r$, and the prescribed constant values on the open collars, gives exactly the claimed spectrum everywhere. Conversely every such registration in the fixed cumulative-area latitudes obeys (3). For a $C^2$ material movie take the phases and charts of the corresponding regularity. At $\Lambda=1$ the equations require $g=G$ and one common shear $w=F/G-f/g$ at all angles. The determinant then supplies the remaining coefficient. For a relative error $\varepsilon$ in this equal-area gauge one may set $\Lambda=1+\varepsilon$, since its lower reciprocal exceeds $1-\varepsilon$. A failure of (3) leaves the option of changing the physical bridges or their material foliations.

The [earlier released-cap construction](R938-released-three-dimensional-caps-with-the-original-pole-to-seam-distance-and-area-form.md) matched a different family's area forms by a relative Moser map. Equations (1)–(3) give the actual horizontal support change preserving the matched mirror curves and the two-sided remaining stretch budget of the present cumulative chart.
