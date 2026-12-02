# R473. A full reach criterion from short material paths or long world chords

Let X immerse a compact connected closed C² surface M in Euclidean three-space, with the metric induced by X. Let K>0 bound both absolute principal curvatures and let 0<r≤1/K. Suppose that for each pair of distinct parameters p,q, at least one of the following holds:

* A rectifiable surface path from p to q has length at most π/K.
* The world chord from X(p) to X(q) has length at least 2r.

Then X is an embedding and its image has reach at least r. This test uses a positive length π/K for all nearby pairs, including when the focal margin 1−rK is small. It needs no fitted centerline or global radial graph.

**A space-curve comparison.** Let γ:[0,L]→R³ have unit speed and curvature at most K, where 0<L≤π/K. Write T=γ′ and d=γ(L)−γ(0). On the unit sphere, the path traced by T between parameters s and v has length at most K|s−v|. Therefore its endpoints have spherical distance at most K|s−v|≤π. Taking cosines and integrating twice gives

$$
|d|^2=\int_0^L\!\int_0^L T(s)\cdot T(v)\,ds\,dv
\ \ge\ 2\int_0^L (L-z)\cos(Kz)\,dz
=\frac{2(1-\cos KL)}{K^2}.
$$

For L<π/K, put a=KL/2 and fix any unit e perpendicular to T(0). Set b=−sin(a)T(0)+cos(a)e. The spherical distance from b to T(0) is π/2+a. The spherical triangle inequality implies

$$
d_{S^2}(b,T(s))\ \ge\ \pi/2+a-Ks.
$$

Its right side lies in [π/2−a,π/2+a] contained in [0,π]. Consequently b·T(s)≤sin(Ks−a). The last expression integrates exactly to zero over [0,L]. We obtain cos(a)e·d≤sin(a)T(0)·d for every such e. Also T(0)·d≥∫cos(Ks)ds=sin(KL)/K>0. Choose e along the orthogonal projection of d onto T(0) perpendicular, unless that projection vanishes, in which case the angle is zero. It follows that the angle from T(0) to d is at most a. These spherical-distance comparisons place no restriction on how the tangent turns in three dimensions. For every unit n perpendicular to T(0),

$$
|n\cdot d|\ \le\ |d|\sin(a)\ \le\ K|d|^2/2.
$$

At L=π/K the double-integral inequality gives |d|≥2/K, which implies the same bound immediately. In particular, d never vanishes for positive L in this range.

**Application to a surface.** A short connecting path implies that a shortest geodesic in the induced metric has length 0<L≤π/K. Such a geodesic exists on the compact surface, also for an immersion with repeated world positions. Parameterize by arclength. Its world acceleration is normal and has norm equal to the absolute normal curvature, hence at most K. Apply the comparison with the unit surface normal at p to obtain |nₚ·d|≤K|d|²/2≤|d|²/(2r). For the long-chord case, the Cauchy inequality gives |nₚ·d|≤|d|≤|d|²/(2r). Both alternatives exclude d=0, giving a compact injective immersion and therefore an embedding.

For any z at positive distance ρ<r from the image, take a nearest point X(p), which exists by compactness. The displacement z−X(p)=s nₚ is normal, with |s|=ρ. If q≠p is another nearest point, expanding its equal squared distance gives |d|²=2s nₚ·d≤(ρ/r)|d|², impossible. Points on the image already have a unique nearest world point. This proves the reach bound.

For a fixed comparison metric g and a proved global relative-Gram upper bound ε, every specified material path of g-length Lg has induced length at most sqrt(1+ε)Lg. Such path bounds can cover short pairs uniformly across time. The remaining distant pairs may be covered by lower enclosures of their world chord norms. A finite sampled chord or a numerical shortest path on a point mesh alone does not certify the required complete covering.
