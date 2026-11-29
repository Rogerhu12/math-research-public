# Exact isometric disks with a physical three-lobed outlet

Take the flat material disk \(D_R=\{x\in\mathbb R^2:|x|\le R\}\). Its three unit directions \(v_i=(\cos(\pi/3+2i\pi/3),\sin(\pi/3+2i\pi/3))\), \(0\le i<3\), define depths \(q_i=x\cdot v_i-b\). If \(2b>R\), at most one depth is positive since \(|v_i+v_j|=1\). Put \(S(t)=35t^4-84t^5+70t^6-20t^7\) for \(0\le t\le1\), extend by zero and one outside that interval, and write \(\theta_s(q)=-saS(q/d)\), \(0\le s\le1\). Set
\[
 C_s(q)=\int_0^q\cos\theta_s(v)\,dv,\qquad Z_s(q)=\int_0^q\sin\theta_s(v)\,dv.
\]
On the sector \(q_i>0\), define the physical map
\[
 X_s(x)=\big(x+(C_s(q_i)-q_i)v_i,\ z_0+Z_s(q_i)\big).
\]
Set \(X_s=(x,z_0)\) elsewhere. The derivatives across all sector boundaries agree through order four. In the basis \(v_i,v_i^\perp\), the two first derivatives are orthonormal, hence the fixed metric is exactly Euclidean. The principal curvatures have magnitudes \(0,|\theta_s'|\le K=35a/(16d)\). The horizontal part of the differential is symmetric with eigenvalues \(1,\cos\theta_s\). Integration along each material segment proves global horizontal co-Lipschitz constant \(\cos a>0\) for \(a<\pi/2\). Thus these are embeddings, including the boundary, continuous in the \(C^2\) topology.

## A strong open-disk family

Take the exact parameters \(R=1.04,\ b=.523,\ d=.200,\ a=1.42\). The initially planar disk has \(D=2R=2.08\). Its stationary central disk \(|x|\le b\) has diameter \(1.046\). At phase one, the tips \(Rv_i\) have common height \(z_0-h\) and horizontal coordinates \(r_*v_i\), where \(h=-Z_1(R-b)\) and \(r_*=b+C_1(R-b)\). The entire cap lies between these two horizontal levels. The interval checker gives
\[
 .42402626<h<.42421937,\qquad .69935351<r_*<.69951949.
\]
The tip's distance to the initial plane is \(h\). For the quotient distance, consider any unit direction \(n\), reversing it to have \(n_z\ge0\). The highest support in this direction is at least \(z_0 n_z+b|n_{xy}|\), using the fixed central disk. At least one of the three equilateral tip directions has \(v_i\cdot n_{xy}\le-|n_{xy}|/2\). Consequently the total width is at least
\[
 h n_z+(b+r_*/2)|n_{xy}|\ \ge h
\]
since \(b+r_*/2>h\) and \(n_z+|n_{xy}|\ge1\). Equality is attained for the vertical width. Whatever rigid motion is applied to the cap, at least one point remains at distance \(\ge h/2\) from the initial plane, by half this width. In particular \(\delta_{\rm hold}/D>.20385878\) and \(\delta_{\rm E}/D>.10192939\) for this disk.

## Nonlocal thickness at every phase

Set \(\rho=1/16\), so \(K=15.53125<1/\rho\). For any pair with physical chord shorter than \(2\rho\), join its material endpoints by their straight segment. It is a surface geodesic, since the metric is exactly Euclidean and the disk is convex. We bound its material length \(L\) by \(\pi/K\).

If both endpoints are in the same sector or at least one is outside all sectors, then the straight segment meets at most one active sector. For its unit material velocity \(e=\lambda v_i+\mu v_i^\perp\), compare the spatial tangent with the fixed unit vector
\(\lambda(\cos(a/2)v_i-\sin(a/2)e_z)+\mu v_i^\perp\).
The dot product is \(\lambda^2\cos(\theta_s+a/2)+\mu^2\ge\cos(a/2)>.7583\) everywhere, including the flat part. Thus \(L<2\rho/\cos(a/2)<\pi/K\).

For different occupied sectors \(i,j\), put \(u=(v_i-v_j)/\sqrt3\). At depth \(q\) in sector \(i\), write \(x=(b+q)v_i+yv_i^\perp\), so \(|y|\le\sqrt{R^2-(b+q)^2}\) and \(v_i\cdot u=\sqrt3/2,\ |v_i^\perp\cdot u|=1/2\). The physical projection on \(u\) is at least
\[
 L_*(q)=\tfrac12\left[\sqrt3\,(b+C_1(q))-\sqrt{R^2-(b+q)^2}\right],
\]
since \(\cos\theta_s\ge\cos\theta_1\). In sector \(j\) the projection is at most \(-L_*(q)\). This lower bound increases with \(q\); \(L_*(0)>0\) and \(L_*(.104)+L_*(0)>.12713249>2\rho\). Both endpoints of a short chord therefore have depths \(<.104\). Each \(q_k\) is affine on the segment, so every positive depth on the segment also satisfies \(q_k<.104\). The horizontal differential has smallest eigenvalue at least \(\cos(a S(.104/d))>.71649\) along the whole path. Its projection along the material segment yields \(L<2\rho/.71649<\pi/K\).

The short-geodesic normal-cone argument used in R333 applies directly. Parametrize the geodesic with unit speed. Ambient curvature is bounded by \(K\), so the chord has length at least \(2\sin(KL/2)/K\) by projection on the midpoint tangent. Its initial tangent makes angle at most \(KL/2\) with the chord. Indeed project the whole tangent field on any vector making angle \(\pi/2+KL/2\) with the initial tangent and integrate the upper bound \(\cos(\pi/2+KL/2-Kt)\), whose integral is zero. Every unit proximal normal \(N\) at the initial point has \(N\cdot T(0)\le0\), including the outward boundary conormal. Consequently \(2N\cdot(Q-P)\le K|Q-P|^2\) for every short pair. For all other pairs Cauchy–Schwarz gives \(2N\cdot(Q-P)\le |Q-P|^2/\rho\). Two distinct closest points at any distance below \(\rho\) contradict this inequality. The proof is uniform on all material points and phases. Thus reach\(/D\ge.0625/2.08>.03004807\) throughout the exact disk family.

Reproduce expressions, rigorous monotone trigonometric integrals and numerical constants with
`python scripts/3f95_short_strong_disk_bounds.py`. The checker uses 1024 panels with interval endpoint sums, 45-digit directed arithmetic and outward-rounded displayed endpoints. The open surface has boundary. Norms in this section use the standalone disk diameter.

## A lower-curvature outlet for a closed shell

Another physical outlet uses \(R=1.04,b=.68,d=.35,a=.9\), with arbitrary vertical translation \(z_0\). Here \(K\le5.625\). For every physical chord shorter than \(2(.173)\), the global horizontal co-Lipschitz bound already gives \(L<2(.173)/\cos(.9)<\pi/K\). Applying the same normal-cone proof gives all-phase reach at least \(.173\). The actual vertical third cosine Fourier coefficient of its outer rim at full amplitude belongs to \([.08107293,.08137284]\), including all harmonics and the non-sinusoidal sector transitions. Indeed on one half-sector \(z(u)=Z_1(R\cos u-b)+z_0\) in the sector-centered angle \(u\in[0,\pi/3]\). The sign is reversed for the lab Fourier mode since the axis is \(\pi/3\); integration by parts yields the positive coefficient
\[
 \frac{2R}{\pi}\int_0^{\pi/3}\sin(aS((R\cos u-b)/d))\sin u\sin(3u)\,du .
\]
The accompanying checker bounds this integral with 2048 intervals. The full two-jet physical outlet is given by differentiating the displayed exact map. Radial patch coordinates are unscaled material radius, and the angular derivatives in the implementation are Cartesian derivatives expressed in a rotating basis. This cap supplies an exact noncircular external boundary for ongoing two-port closing computations. Attaching to the W040 mother while simultaneously making the intermediate annulus isometric for a phase-invariant metric remains a separate problem.
