# R1108. The full metric fixes every strictly nested convex parallel section, even for a nonrotational cap metric

R1072 classified the parallel planar sections of its particular translated nonround wall; R1057 used the rotational metric of a registered annulus. The restriction here concerns a different, genuinely shrinking cap. Its fixed metric may have arbitrary angular dependence in both the radial and mixed entries. No rotational symmetry, initially circular section, prescribed axis speed, or congruence of the sections is assumed. At a strictly nested convex section the full turning number determines the unknown squared axis speed. It then determines the complete marked curvature of the section. On a band of such sections a strongly continuous isometric family is a single rigid motion.

This rules out repairing the two unpaid cap rows of the planar oval clock in R1106 by adjusting only its common axis height, radial clock, in-plane registration, or oval parameters while retaining those planar terminal sections. It does not rule out a truly spatial correction to that cap, a tilted-plane foliation, or a different complete input. It is an exact statement, with no asserted \(10^{-6}\) lower bound.

## 1. One actual material circle and all three metric entries

Let \(I\times\mathbb R/(2\pi\mathbb Z)\) carry the fixed positive metric
\[
 g=E(r,\theta)\,dr^2+2B(r,\theta)\,dr\,d\theta+b(r)^2\,d\theta^2,\qquad b>0.       \tag{1}
\]
The full angular arclength clock is fixed; \(E\) and \(B\) need not be independent of \(\theta\). Consider a \(C^2\) immersion whose entire angular circles are strictly convex embedded curves in mutually parallel planes:
\[
                  F(r,\theta)=h(r)e+C(r,\theta),\qquad C(r,\theta)\in e^\perp . \tag{2}
\]
Here \(e\) is a fixed unit vector for this one realization, and the section includes any unknown in-plane translation. A different realization can choose a different \(e\); a single ambient orthogonal change first places its common plane normal at the same \(e\). Orient the plane so its signed curve curvature \(\kappa\) is positive. Set
\[
 T=C_\theta/b,\quad N=JT,\quad T_\theta=b\kappa N,\quad
 C_r=wT+vN,\quad w=B/b .
\]
Thus \(N\) is the inward normal of the positively oriented convex loop. Since \(|C_\theta|=b(r)\), differentiation of the real mixed Cartesian derivative gives
\[
 b'=T\cdot(C_r)_\theta=w_\theta-b\kappa v.
\]
All signs in this identity refer to the actual planar normal. Define the known fixed-metric functions
\[
              f={w_\theta-b'\over b},\qquad A=E-w^2 .                         \tag{3}
\]
The exact three rows say
\[
                         \kappa v=f,\qquad v^2=A-h'^2 .                      \tag{4}
\]
These are identities on the full circle, not integrals or selected points. They permit arbitrary unknown axis speed and do not suppose that the radial coordinate is physical arclength.

Fix one \(r\) for which \(f(r,\theta)\ne0\) for every \(\theta\). This is the strict nesting condition: in any realization satisfying (1), the normal velocity of the whole strictly convex section has one nonzero sign. In particular \(A-h'^2>0\). Writing \(c=h'^2\), (4) implies
\[
          \kappa(r,\theta)={|f(r,\theta)|\over\sqrt{A(r,\theta)-c}},
          \qquad c<\min_\theta A(r,\theta).                                  \tag{5}
\]
The entire simple convex curve has one positive tangent turn. Therefore
\[
       {\cal T}_r(c):=
         b(r)\int_0^{2\pi}{|f(r,\theta)|\over\sqrt{A(r,\theta)-c}}\,d\theta
                       =2\pi .                                              \tag{6}
\]
The turning identity follows, for example, by parametrizing the strictly convex curve by its outward support angle: its positive curvature takes that angle once around \(S^1\), and \(ds=b\,d\theta\). It is a whole-curve constraint.

On the admissible open interval,
\[
                  {\cal T}_r'(c)
       ={b(r)\over2}\int_0^{2\pi}{|f(r,\theta)|\over(A(r,\theta)-c)^{3/2}}
                                                            \,d\theta>0.    \tag{7}
\]
Differentiation is legitimate on every compact subinterval because \(A-c\) has a strictly positive minimum on the compact circle. Thus there is at most one possible value of \(h'(r)^2\). Existence of one reference realization supplies that value; no new existence assertion is hidden in (6). Equations (5) and (4) then fix both the complete marked curvature \(\kappa(r,\theta)\) and the signed normal velocity \(v(r,\theta)\).

Consequently any two such exact realizations have congruent marked sections at this material value of \(r\). Integrate \(T_\theta=b\kappa JT\) from one marked tangent and then \(C_\theta=bT\) from one marked position. A choice of those two initial data is exactly an in-plane rigid motion. Angular reparametrization has not been discarded: a changed registration must still satisfy the same marked entries (1). In particular an arbitrary angular shift that alters the marked curvature is not allowed by (5).

## 2. A whole strict-nesting band is rigid along a continuous family

Suppose \(f\) is nowhere zero on \(I\times S^1\), and \(F_t\) is a strongly \(C^2\)-continuous family of exact realizations of (1), each of the form (2) with strictly convex loops. For a parameter interval, the plane normals and their orientations can be chosen continuously from the loop planes and aligned by one time-dependent ambient rotation. Their orientation cannot flip without losing regularity. We may therefore work with the common oriented \(e^\perp\) above.

At every fixed \(r\), (6) gives \(h_t'(r)^2=h_0'(r)^2\). If the right side is positive, continuity in \(t\) fixes its sign. If it is zero, every \(h_t'\) is zero there. It follows pointwise that
\[
                         h_t'=h_0',\qquad h_t=h_0+a(t).                      \tag{8}
\]
No monotonicity of \(h\) in \(r\) is needed; in particular adding axial counterturns does not remove this conclusion.

By the marked curvature conclusion, write
\[
                         C_t(r,\theta)=Q_t(r)C_0(r,\theta)+d_t(r),
                         \qquad Q_t(r)\in SO(2).
\]
The poses can be recovered from the marked position and unit tangent, so are \(C^1\) in \(r\). The fixed \(w\) and \(v\), together with \(T_t=Q_tT_0\), \(N_t=Q_tN_0\), give
\[
 (C_t)_r=wT_t+vN_t=Q_t(C_0)_r .
\]
Differentiating the displayed pose instead gives
\[
                            Q_t'(r)C_0(r,\theta)+d_t'(r)=0
                                                \quad\hbox{for every }\theta.
\]
Subtract at two distinct points of the loop. A nonzero planar infinitesimal rotation has zero kernel, so \(Q_t'=0\), and then \(d_t'=0\). In conjunction with (8), this proves that the whole band undergoes one ambient rigid motion.

The strict nesting hypothesis is essential to the conclusion as stated. On a true cylinder one may have \(f\equiv0\), \(v=0\); then (6) is not an equation for \(c\), and a common planar profile can bend while remaining independent of the axial variable. R1104 approaches precisely such a cylinder in its small-\(k\) limit, and its nonzero-\(k\) side also has genuinely spatial section data. Nor is a claim made here for angular arcs on which \(f=0\), nonconvex loops, or a nonparallel family of section planes. These cases cannot be put into (5) by division.

## 3. Apply the condition to the real oval-clock part of a cap

The limiting full loops used in R1104 and the planar regions of R1106 are
\[
 c_\tau(\psi)=
 \left(\sin\psi+\tau\sin^3\psi,\quad
       Z_\tau(\cos\psi)\right),\qquad
 Z_\tau(\eta)=\int_0^\eta R_\tau(v)\,dv,
\]
\[
                   R_\tau(\eta)^2
        =1-6\tau\eta^2-9\tau^2\eta^2(1-\eta^2),\qquad
                   -.32\le\tau\le .15 .                                     \tag{9}
\]
They are regular strictly convex unit-speed loops with a common period \(2\pi\), and their centers are in their interiors. Their curvature is
\[
                  k_\tau(\eta)
                   ={1+3\tau-9\tau\eta^2\over R_\tau(\eta)}>0 .                \tag{10}
\]
These are the actual plane loops; the expression is not a bound imported for the weakly nonplanar R1104 boundary.

In any open region of the planar cap where its time clock is identically one, a scaled section has the form
\[
                          F_t(r,\psi)=h_t(r)e+\rho(r)c_{\tau(t)}(\psi),
                          \qquad \rho>0,\quad \rho'\ne0 .                    \tag{11}
\]
More generally a common angular-arclength registration may be used. Fix the initial full metric of this actual region. Its angular entry is \(\rho^2\), and its initial planar normal velocity is
\[
                   v_0=\rho' c_{\tau_0}\cdot N_{\tau_0}.
\]
Since each initial loop is strictly convex and contains the origin, its outward support function is positive at every angle. Thus \(c_{\tau_0}\cdot N_{\tau_0}<0\); \(v_0\), and hence \(f=k_{\tau_0}v_0/\rho\), is nowhere zero on the complete circle. The metric may be very nonrotational: in the unshifted clock
\[
        E=h_0'^2+\rho'^2|c_{\tau_0}|^2,\qquad
        B=\rho\rho'\,c_{\tau_0}\cdot c_{\tau_0}' .
\]
Both angular dependencies are retained in (3)--(7).

The initial and final ovals are not congruent. This can be seen without choosing a material point or a plane pose. For \(\tau_0=3/20\), put \(x=\eta^2\in[0,1]\). Then
\[
 k_{3/20}^2={ (29-27x)^2\over400-441x+81x^2}\ge {1\over10},
\]
because subtracting the right side and multiplying by the positive denominator is equivalent to
\[
       10(29-27x)^2-(400-441x+81x^2)
                       =(1-x)(8010-7209x)\ge0 .
\]
At \(\tau_1=-8/25\), the actual equatorial curvature is \(k_{-8/25}(0)=1/25\). After the same scale \(\rho\), the first loop has minimum curvature at least \(1/(\sqrt{10}\rho)\), whereas the second has a point of curvature \(1/(25\rho)\). No rotation, reflection or arclength shift can identify them.

It follows from §1 that (11) cannot have all three initial metric rows at the final phase, even when its common axis height is completely free. This uses a full circle in an actual constant-clock, shrinking part of the cap. It does not make a planar assumption on the separate finite nonplanar bridge at the R1104 seam. If a corrected cap changes the shapes in this planar region, its geometric constraints must be recomputed; if it lets the circles become spatial or their planes cease to be parallel, (2) no longer applies and this restriction has been escaped.

The negative meridian curvature introduced in R1106 is compatible with (3)--(7): it concerns variation of the axial tangent along \(r\), whereas (7) fixes \(h'^2\) using the full angular turn. Its presence cannot make the two different ovals in (11) share the full metric. The fixed open grip and whole-image geometry of that comparison surface remain the conclusions stated in R1106; they did not claim equality of its two unpaid cap rows.

## 4. What the spatial continuation must retain

For this cap, changing only a radial clock or a common axis height cannot eliminate the full metric residual while retaining the prescribed oval family in the strict-nesting region. A correction should release the actual Cartesian angular sections and solve the remaining complete boundary problem; the scalar height must be allowed to depend on angle, or the section planes themselves must vary in space. The genuine full-circle boundary operators of R1107 are an available way of representing free closed cups, within their stated neighborhood, rather than enforcing a false plane-section reduction.

The argument is about exact equality of the full marked metric. A small \(C^0\) bound on metric error alone does not bound the angular derivative occurring in \(f\); no positive-tolerance obstruction is inferred by differentiating such an error. No claim is made that every free spatial cap is rigid, that a conditional Dirichlet operator solves the whole shoulder, or that the full closed-surface completion and numerical refinements have been obtained.
