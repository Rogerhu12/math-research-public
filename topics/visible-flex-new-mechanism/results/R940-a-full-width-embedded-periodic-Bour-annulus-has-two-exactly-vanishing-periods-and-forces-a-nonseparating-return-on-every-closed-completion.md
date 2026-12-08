# One full-width periodic Bour annulus with a fixed metric

There is an analytic one-parameter family of embedded mixed-curvature annuli with one and the same metric on the full product \( [-1/2,1/2]\times(\mathbb R/2\pi\mathbb Z) \). It has an actual change of spatial geometry. Its two boundary curves link once in absolute value. An embedded closed completion would have to retain a nonseparating annulus; two separate closing disks are impossible. The particular constants of this first example violate the diameter-scaled focal requirement.

## Two periodic primitives

Write \(f=3+0.7\sin 2u,\ m=1-0.5\cos 2u,\ g=K\sin u,\ \omega_0=2.8,\ K=\pi/(2\omega_0)\). For small real \(v\) put
\[
 \omega(v)^2=\max_u {f^2 f'^2\over m^2(f^2-v^2)},\qquad
 r={\sqrt{f^2-v^2}\over\omega},\qquad h^2=m^2-r'^2 .
\]
At zero the maximum is strict and nondegenerate at zero modulo \(\pi\). Indeed \(r'/m=(1-a)\cos(2u)/(1-a\cos(2u))\) there, with \(a=1/2\); the negative extremum has smaller absolute value. Compactness and the analytic implicit function theorem continue that unique maximizing station \(u_*(v)\) on an open interval around zero. The squared radicand vanishes exactly to second order at that station in each half-period. Factor \(h^2=(u-u_*)^2 b(u,v)\) near it with \(b>0\). Choose the signed analytic square root positive on the following half-circle. It has \(h(u+\pi)=-h(u)\). Define
\[
 \phi'={v h\over r f},\qquad z'=-{\omega r h\over f},\qquad \phi(0)=z(0)=0.
\]
Each derivative is antiperiodic, so its full integral vanishes exactly. The transverse closed curve has zero winding about the screw axis. With \(c=s+g(u)\), the physical position is
\[
 X_v=\big(r\cos(\phi+\omega c),r\sin(\phi+\omega c),z+v c\big).
\]
Its literal metric, including the two boundary traces, is \(f^2(ds+g'\,du)^2+m^2du^2\), since \(\omega r^2\phi'+v z'=0\) and \(r'^2+r^2\phi'^2+z'^2=m^2\). This is a periodic specialization of the local Bour representation. A modern statement of the local result is in [Domingos, Onnis and Piu, §4.2](https://doi.org/10.1007/s00025-026-02615-6).

## An embedded strip of width one

At \(v=0\) the first half has strictly decreasing \(z\), the second has strictly increasing \(z\), and \(h(\pi-u)=h(u)\) on the first half. A material point \(u\in(0,\pi)\) and a point \(\pi+w\) on the second half can lie on the same rotation orbit only if \(w=\pi-u\) and \(f(w)=f(u)\). The sole distinct pair is \(u=\pi/2,\ \pi+w=3\pi/2\). The endpoint extrema are single points of the closed material circle. In the distinct pair the difference of the two phase offsets \(\omega_0 g\) is \(\pi\). For a fixed transverse label a repeat would require axial separation \(2\pi/\omega_0\); for that one crossing it requires at least \(\pi/\omega_0>1\). Thus the stated compact annulus is injective, even after slightly enlarging its two ends. The common metric is positive definite, so these are embedded regular annuli. Compact \(C^1\) openness gives a common nonzero interval of \(v\) on which the full width remains embedded.

Its Gaussian curvature is \(-((f'/m)')/(mf)\). This is nonconstant, so it has an open interval of regular values. The regular curvature-level curves are trajectories of the screw motion. At zero they are plane circle arcs; for nonzero \(v\) they have nonzero space torsion \(\omega v/f^2\). This distinguishes the annular images even without a material registration.

## The return must be nonseparating

At zero the meridian projection \((r,z)\) has exactly the one crossing just proved. There the two \(r'\) are equal and nonzero and the \(z'\) have opposite nonzero signs, giving a transverse double point. The projection is an immersion everywhere. The center transverse loop and its small axial push lie in a cylindrical angular chart of span less than \(2\pi\). Use coordinates \((r,z,\theta)\) on that chart. The axial push is a translation in the diagram-height coordinate. Its transverse vector field is homotopic in the normal plane to the blackboard normal: projecting the height vector onto the curve normal plane gives a nonzero vector orthogonal to that planar diagram normal. The planar push has linking number equal to the signed crossing count of the regular diagram, here \(+1\) or \(-1\). Equivalently a small planar push gives two mixed crossings near the original double point with the same sign, contributing one to the linking number. Growing the two axial offsets to the actual ends is an isotopy inside the embedded strip. The same linking number persists for small \(v\). If the core separated a closed orientable completion, one parallel curve would bound a subsurface disjoint from the other parallel curve, contradicting the nonzero linking.

The boundary curves themselves change their marked chord lengths. Remove the common screw motion at a given end. Set \(J=\int_0^{\pi/2} h(u,0)\,du\). At zero the derivative in \(v\) of half the squared chord between the labels \(0,\pi/2\) is
\[
 (3/\omega_0)^2\omega_0\int_0^{\pi/2}h/f^2\,du-KJ< (1/\omega_0-K)J<0.
\]
Here \(r,\omega,h\) are even in \(v\); the first-order vertical displacement of the second label is \(K\). This excludes attachment to rigid pre-existing marked ends.

## Local torus realization and actual deficit

A smooth closed geometric carrier can preserve the full annulus as an open patch. Enlarge the axial interval slightly and use its normal coordinates \(X_v(s,u)+yN_v(s,u)\). Compact embeddedness and smooth dependence give a uniform positive coordinate thickness after shortening the \(v\) interval. In the \((s,y)\) rectangle take any smooth simple rounded boundary with a straight side \(y=0,\ |s|\le1/2\) and its remaining sides inside the coordinate tube. Its product with the \(u\)-circle embeds as a torus. The metric on the return section of this explicit construction generally changes because of the moving second fundamental form.

For this first profile, at \(v=u=0\) the meridian principal curvature has absolute value \(2/(1-a)^{3/2}=4\sqrt 2\). This follows by expanding \(dr/d\ell=(1-a)\cos(2u)/(1-a\cos(2u))\) in meridian arclength \(d\ell=m\,du\). The axial arc at \(f=3.7\) supplies a hard chord \(2(3.7/2.8)\sin(1.4)>2.60\). Thus any closed body containing the whole initial band has reach at most \(1/(4\sqrt2)<0.177\), below one tenth of its diameter. This parameter set serves as an exact periodic, positive-width flex and a topological restriction. A smaller \(a\), a new complete return metric, and a whole-body rolling and displacement proof are separate problems.

## Why a simple meridian of an ordinary ring torus does not substitute

In the same regular Bour branch, allow a shear coefficient \(A(u)=G_{su}/f^2\) whose average is unrestricted. Then the axial and angular derivatives are \(vA-\omega r h/f\) and \(\omega A+v h/(rf)\). When the maximizer is nondegenerate the speed \(\omega\), radius and signed square root are even functions of \(v\), with the zero and its sign continued from the reference branch. Differentiating the two exact cycle conditions at zero first gives \(\oint A\,du=0\), and then \(\oint h\,du/f^2=0\). The initial winding is therefore zero. Since \(dz=-h\,du\) and \(r=f/\omega_0\) at zero, the second condition says \(\oint dz/r^2=0\) on the initial meridian diagram. Green's theorem makes this impossible on a simple closed meridian in \(r>0\): the integral is, up to orientation, \(-2\iint r^{-3}\,dr\,dz\), of strict sign. In the constructed immersed meridian diagram the two lobes cancel because the signed primitive is antiperiodic. This first derivative test concerns helicoidal variation through a rotational reference with the above even, regular branch. It does not exclude general bendings of a torus or branches based at nonzero pitch.

## Mean curvature and the two opposite pitches

In the orthogonal variables \(c=s+g(u)\) and \(d\ell=m\,du\), write \(k\) for the normal curvature of a screw orbit and \(\mu\) for the mixed component in the orthonormal frame. In the orientation \(X_c\times X_u\),
\[
 k={\omega^2rh\over mf^2},\quad \mu={\omega v\over f^2},\quad
 f^4k^2=f^2(\omega^2-f_\ell^2)-\omega^2v^2,\quad
 2H={\omega^2-f_\ell^2-ff_{\ell\ell}\over f^2 k}.
\]
The last identity follows from the Gauss equation and is used on the open set \(k\ne0\), then continued when appropriate. Consequently the two opposite pitches have the same signed mean curvature and first form. The mixed term changes sign. This is a pair of end states, rather than mean-curvature preservation along the whole path. If a fixed nonzero \(H(u)\) existed on the continuous regular family, then with \(W=\omega^2\) the identity
\[
 Wv^2=f^2(W-f_\ell^2)-(W-f_\ell^2-ff_{\ell\ell})^2/(4H^2)
\]
would hold. On any open interval of values of \(W\), comparing the quadratic coefficients for different \(u\) forces \(|H|\) constant wherever nonzero. Analytic continuation and \(H(u+\pi)=-H(u)\) rule out a nonzero constant. If \(W\) is constant on the family, the same identity excludes a nonzero \(H\) as \(v^2\) varies. The remaining case \(H=0\) would imply \((ff_\ell)_\ell=W>0\) on a complete periodic transverse circle, which contradicts integration. Thus a parallel return with common metric based on mean-curvature preservation on the entire time interval has no such premise on this band.
