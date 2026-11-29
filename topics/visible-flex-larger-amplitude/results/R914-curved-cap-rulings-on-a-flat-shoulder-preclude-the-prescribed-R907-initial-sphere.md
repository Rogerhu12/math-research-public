# R914. Curved cap rulings on a flat R907 shoulder preclude continuity at the prescribed initial sphere

The R907 prescribed middle and cap surfaces and their complete marked transverse shooting result have the stated metric components and macro displacement. On its specific unmodified initial sphere there is nevertheless **no continuous-in-position exact isometric completion through positive times accumulating at zero**, even if each shoulder is freely redesigned. A nonempty part of the original straight plateau has its cap rim physically *outside* the corresponding plateau in the cap's horizontal coordinate. At every positive time this cap part is genuinely cylindrical and nonplanar. Its rulings continue a fixed positive distance into the intrinsically flat shoulder and select a planar extension in the zero-time limit. That extension differs from the actual curved radial profile of the original physical sphere.

The obstruction uses neither the R907 shooting ansatz, an angular derivative of the strain, an embedding assumption on a competing exact immersion, nor a normal-tube bound. A fixed small positive metric tolerance without convergence to a continuous exact family is a different question.

## One actual cap point, one material strip

Use the right half of the upper long arm on the \(+y\) side. Let \(s\) denote increasing physical angular arclength of the original section, \(u\in[0,L]\) original transverse arclength, \(x(s),z_0(s)\) the original central section. On the open R907 plateau the tangent angle is \(p=.12\) and the cap-angle input is \(\gamma=1.16\). In particular
\[
    x'(s)=\cos p,\qquad z_0'(s)=\sin p,\qquad \kappa_0=0.
\]
The original horizontal width is \(4.5\). Write \(x_b\) for the larger endpoint in the horizontal coordinate. The actual shoulder is
\[
 F_0(s,u)=(x(s)+d(u)\sin p,\; B+p_r(u),\; z_0(s)-d(u)\cos p).
\]
Its intrinsic metric is precisely \(ds^2+du^2\) on this whole open strip. The actual flat cap starts at \(u=L\), \(d_L=d(L)>0,\ p_*=p_r(L)\). Use the following *material development* of the flat shoulder into the original cap plane, with coordinates \(X,Z\):
\[
 \begin{split}
   X&=x(s)+d_L\sin p+(u-L)\sin p,\\
   Z&=z_0(s)-d_L\cos p-(u-L)\cos p .
 \end{split}                                                           \tag{1}
\]
The two columns \((\cos p,\sin p)\) and \((\sin p,-\cos p)\) are orthonormal. At \(u=L\) these coordinates agree pointwise with the real planar cap coordinates, and the transverse column points into its bounded planar disk for increasing \(u\). The actual source has \(\alpha(L)=\pi/2,\alpha'(L)=0\), so its first and second jets match that cap. Thus (1) and the cap coordinates together form a single locally Euclidean material chart across the true physical interface. Inside the shoulder, (1) is its intrinsic coordinate development; it does not assert that its physical axial height is constant.

Select
\[
                      X_*=x_b+\tfrac12 d_L\sin p .                     \tag{2}
\]
This abscissa lies strictly inside the right outer transition of the prescribed cap profile. Indeed \(d_L<1.107\) and \(p=.12\), so its excess over \(x_b\) is less than .067, whereas the outer transition has width at least the ideal \(\gamma\) contributed by \(|d\psi|\). The softened traversal clock has positive derivative at every interior point, and the ideal derivative \(dX_*/|d\psi|\) of that transition is finite and positive there (the \(X_*\) of this sentence is the R907 *ideal clock*, unrelated to (2)). Thus the cap input \(\psi'(X_*)\ne0\).

The rim point at abscissa (2) has *angular foot* \(x(s_L)=x_b-d_L\sin p/2\), strictly inside the original straight plateau. Follow the vertical material line \(X=X_*\) in (1) to \(u=L-h\) for \(0\le h\le .30\). Its actual angular feet satisfy
\[
                    x(s)=x_b-\tfrac12 d_L\sin p+h\sin p .
\tag{3}
\]
They are all strictly inside that same original plateau. To see the lower margin on \(d_L\), use \(\alpha(L)=\pi/2,\ 0\le\alpha'\le1\) as proved for this actual profile in R907. For \(0\le z\le\pi/2\), \(\sin\alpha(L-z)\ge\cos z\); integrating gives \(d_L\ge1\). Thus the upper bound in (3) stays below \(x_b\) by at least \(.20\sin p\), and the opposite end of the plateau is more than four horizontal units away. The line can be continued a small positive distance past \(u=L\) into the genuine cap, where it is also \(X=X_*\). These strict margins give a planar open neighborhood of the whole compact line segment in the single flat material region. They also allow \(X_*\) to vary on a fixed open interval around (2), while the corresponding segments still stay inside that region and \(\psi'\ne0\).

## The continuation at each positive phase

The actual prescribed cap there is the cylindrical immersion
\[
         C_t(X,Z)=(f_t(X),B+p_*-G_t(X),Z),\qquad
         f_t'=\cos(\tau\psi),\quad G_t'=-\sin(\tau\psi).
\]
For every \(0<t\le.9\), \(\tau=S_5(t/.9)>0\). At a slight interior cap point on \(X=X_*\) its Cartesian \(XX\)-derivative has magnitude \(\tau|\psi'(X_*)|>0\); its \(XZ,ZZ\)-derivatives vanish. Hence at that point it is nonplanar on every neighborhood, and the only direction in which its spatial gradient can be constant along a nontrivial line interval is the \(Z\)-direction.

For a \(C^2\) exact immersion of a planar open domain, the complete connected component of a line through a nonlocally-affine point carries constant gradient for at least one line direction. This follows from De Lellis and Pakzad, *The geometry of \(C^{1,\alpha}\) flat isometric immersions*, 2020 authors' preprint, Definition 1 and Theorem 1, p. 3 (equivalent formulations in Proposition 2.1). The \(C^2\) regularity here supplies \(C^{1,\alpha}_{\rm loc}\) for \(2/3<\alpha<1\). Apply that statement on a thin planar open neighborhood containing the whole segment above, with the chosen point in the open cap. Its one possible ruling is \(X=X_*\) by the actual second derivative there. The connected component includes the point at \(u=L-.30\). Therefore the *actual physical gradient throughout the segment* is the cap gradient there. Integrating along \(Z\) gives physical position \(C_t(X_*,Z)\), in particular
\[
                   (F_t(s,L-.30))_y=B+p_*-G_t(X_*),
\tag{4}
\]
where \(s\) is the single fixed mark (3) with \(h=.30\). Using each nearby \(X\) as well shows that the physical solution equals \(C_t(X,Z)\) on an open strip, and not just in value on one generator. [Authors' primary preprint, Definition 1 and Theorem 1](https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/Holder-developable-arxiv.pdf)

The R907 data give \(G_t(X_*)\to0\) as \(t\downarrow0\). The limit of (4) is \(B+p_*\); the prescribed initial immersion at that same mark has \(y=B+p_r(L-.30)\). Their gap is the strictly positive independent number \(\int_{L-.30}^L\cos\alpha(u)\,du\). In particular the obstruction survives for a sequence of arbitrarily small positive phases, without presupposing time differentiability or analytic continuation in phase.

The original constants give a visible lower estimate for the jump in this component. Write \(e=10^{-6}\), \(\rho=1.02,\ \epsilon=.008\) as in R907. The softened quarter starts at zero with slope at most \(1/\rho\), has parameter width \(\rho\pi/2+e\), and the other summand of \(\alpha\) is at most \(\epsilon\). At \(u=L-z\) in the quarter this gives
\[
       \pi/2-\alpha(L-z)\ge
         (1-2\epsilon/\pi)(z-e)/\rho\qquad(e\le z\le .30).
\]
The contribution of \(z\in[.15,.30]\) alone is larger than .021. Moreover on the open strip identified above the true positive-phase \(u\)-derivative of the \(y\) coordinate is \(\sin(\tau\psi(X))\sin p\), tending to zero, whereas the prescribed initial derivative at \(L-.30\) is \(\cos\alpha(L-.30)>.28\). These are amplitude-independent consequences of the positive-phase ruling direction; the positive cap curvature itself may tend to zero.

## What changes when choosing another fixed initial shoulder

For a straight original open angular interval of angle \(p\), its projected cap rim is the interval \(x(I)+d_L\sin p\), not \(x(I)\). To avoid this particular obstruction one can require that its projected interior meet no cap abscissa of nonzero curvature at arbitrarily small positive phases. Alternatively one can change the original metric so that the shoulder has no intrinsically flat open plateau there. The lower-order fact that curvature vanishes at isolated angular endpoints does not give a Euclidean open chart through such an endpoint. Neither change on its own supplies an isometric completion or a normal tube.

There is also a mouth-side version of this selection test. If the original shoulder is flat on \(I\) but its prescribed middle is a nonplanar directrix cylinder on an angular subinterval at arbitrarily small positive phases, the only rulings from the true middle point run in its axial direction. In the common developed mouth coordinates the line keeps the same angular mark while traversing the \(u\)-direction. Its continuation forces the initial limiting shoulder on that ray to be the straight axial continuation of the middle, different from the strictly turning initial radial profile. Here too it is overlap with an open flat initial strip and a germ with actual nonzero cylinder curvature that matters.

The R907 pointwise isometric disks, exact middle, one-component transverse shooting and whole-image witnesses stay within their proven scope. The contradiction excludes an exact continuous solution on those specific data, regardless of all remaining words or local frames. A positive-tolerance computation has a separate finite question. An exact limit with the original \(F_0\), cap data, phase interval and the required continuity would contradict (4). The separate R915 choice of a varying original angle on the long plateau changes the initial metric and does not inherit the argument above merely by being close to the old profile.
