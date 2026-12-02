# Changing an inverse cap inside one shoulder while preserving its full exterior, diameter and reach

Consider a closed rotational reference from the [inverse construction](R938-a-functional-inverse-construction-of-closed-inputs-with-an-exact-waist-mode.md). Use its canonical variable \(s\), a fixed waist half-width \(h\ge0\), and the unit planar waist harmonic \(k=2\). The three profiles used below are the archived inputs [from the inverse run](https://github.com/Rogerhu12/math-research-public/actions/runs/46933999476/job/143650469067). They are row 2336 and the two reported interpolants \((1010,1864)\), \((2336,2306)\). The archived decimals or their stored binary64 values work in all the strict inequalities below. No compatibility root is needed to define these three inputs.

**Theorem.** Each of these three initial spheres admits arbitrarily many independent, arbitrarily small changes of its *material metric* in the interior of the first varying shoulder, reflected in the opposite cap. The entire initial embedding outside those two annuli, the two poles and their heights, the complete unit-frequency transfer matrix, the prescribed regular \(k=2\) first shape trace at both ends, the actual initial diameter and the actual initial reach all stay exactly equal to their starting values. The shoulder controls form locally a smooth level set of codimension three in an infinite-dimensional space of first-mode-preserving controls. This theorem concerns the choice of a reference for a fixed-metric bending problem. The cubic and fifth seam equations on the changed metric are separate equations.

## Existence of the three closed inputs

Write \(S(x)=10x^3-15x^4+6x^5\). The six successive canonical pieces of \(w\) are a zero collar of length \(0.006\), a smooth step from 0 to \(a\) of length \(i\), a plateau at \(a\) of length \(p_l\), and steps \(a\to b\to c_0\to1\). A step from \(u\) to \(v\) has value \(u+(v-u)S(x)\) on its unit parameter. Beyond the last step \(w=1\). The script and exact receipt identify the ordering and eight profile parameters. [Source](../scripts/r938_generated_regular_waist_metrics_and_their_true_cubic_trace.py)

Set \(q=w^2-w'/2\), \(Y''=qY,\ Y(0)=1,\ Y'(0)=0\). For the two interpolants the peaks \(a\) belong respectively to \((-0.658,-0.655)\) and \((-0.911,-0.908)\), and both following plateaus belong to \((0,1)\). Thus \(|w|\le1\); the comparison argument in the inverse construction gives \(Y>0\) and \(d=Y^2-Y'^2>0\) on the spherical tail.

For 2336 the more negative peak requires a separate comparison. Here
\[
 -3.9<a<-3.8,\quad .69<b<.70,\quad .85<c_0<.87,\quad
 i<.101,\quad p_l<.011,\quad 0<j<.427,
\]
where \(j\) is the length of the step from \(a\) to \(b\). Use the scalar equation
\[
 B'=\tfrac34w^2+wB-B^2,\quad B(0)=0,\qquad
 Y=\exp\!\int_0^s(B-w/2).
\]
The zero barrier gives \(B\ge0\). Through the first ramp and its plateau \(w\le0\), so \(B'\le3w^2/4\). Direct polynomial integration gives
\(\int_0^1S^2=100/7-300/8+345/9-180/10+36/11<.4\).
At the start of the returning step,
\[
 B\le\tfrac34(3.9)^2(.101\cdot .4+.011)<.59 .
\]
On its first third \(w\in[-3.9,0]\). As long as \(B\le1.5\), convexity in \(w\) and comparison at the endpoints give
\[
 B'\le(1.95-B)(B+5.85).
\]
Consequently \((B+5.85)/(1.95-B)\) stays below
\((.59+5.85)/(1.95-.59)\exp(7.8\cdot.427/3)<4.74\cdot3.1<15\).
The value at \(B=1.5\) exceeds 16. This proves the required bound throughout that first third by first contact. For instance the exponential estimate follows from \(7.8\cdot.427/3<1.111\), \(e<2.72\), and \(\exp(.111)<1/(1-.111)\).
Since \(S(1/3)=17/81\), the returning value there already exceeds \((-3.9)(64/81)+.69(17/81)>-3\). All subsequent values lie in \([-3,1]\). At \(B=1.5\) the vector field \(w^2-(1.5-w/2)^2\) is nonpositive on that interval. Scalar comparison and local Lipschitz continuity keep \(B<1.5\) up to any finite tail point. On the tail \(Y'/Y=B-1/2\in[-1/2,1)\), hence \(d>0\). The construction gives a genuine embedded closed rotational surface for all three profiles.

## Compact changes preserving the first waist trace

Take the origin \(t=0\) at the start of the first varying shoulder, so \(s=.006+t\) locally. There \(w=\gamma t^3+O(t^4)\) with \(\gamma=10a/i^3<0\). The functions here are polynomial or analytic on the interior side of this junction. For a compactly supported \(C^2\) shoulder function \(f\) set
\[
 q_f=q-w f'+\tfrac14(f''+f'^2).
\]
If \(A=\exp(-2\int_0^s w)\), then \(A_f=e^fA\) solves \(A_f''=4q_f A_f\). It has the same actual normalized value and derivative at the waist and everywhere beyond the support. As soon as the physical tail scale is restored below, these are the same physical shape traces in the canonical-to-physical conversion. The original regular spherical polar solution therefore extends the changed first mode.

Let \(C,S_1\) be the \(q\)-solutions with \((C,C')(0)=(1,0)\), \((S_1,S_1')(0)=(0,1)\) in shoulder coordinates. Their Wronskian is 1. For a fixed short shoulder endpoint \(t_1>0\), denote by \(M_f\) the transfer from 0 to \(t_1\) for \(v''=q_fv\). It belongs to \(\mathrm{SL}_2(\mathbb R)\). Differentiating the first-order fundamental matrix gives
\[
 M_0^{-1}DM_0[f]=\int_0^{t_1}
 \begin{pmatrix}-S_1C&-S_1^2\\ C^2&CS_1\end{pmatrix}
 Lf\,dt,\qquad Lf=f''/4-wf' .
\]
The compact supports remove both boundary terms in the integrated pairing. The three derivative weights for test functions \(f\) are, up to signs, \(L^*(C^2),L^*(CS_1),L^*(S_1^2)\) with \(L^*H=H''/4+(wH)'\).

In fact \(q=-3\gamma t^2/2+O(t^3)\),
\(C=1-\gamma t^4/8+O(t^5)\), \(C'=-\gamma t^3/2+O(t^4)\), and \(S_1=t+O(t^5)\). For any two \(q\)-solutions \(V,W\),
\[
 L^*(VW)=\tfrac12V'W'+(\tfrac12q+w')VW+w(V'W+VW').
\]
Substitution gives the successive weights
\[
 \tfrac94\gamma t^2+O(t^3),\qquad
 3\gamma t^3+O(t^4),\qquad
 \tfrac12+O(t^4).
\]
Their leading orders \(2,3,0\) prove linear independence on every sufficiently short right-neighborhood of zero. Hence there are three interior points whose weight vectors are independent: otherwise their span would lie in a proper fixed plane. Three unit-integral smooth bumps supported in disjoint sufficiently small neighborhoods of those points still have independent derivative columns. Enclose the bumps in a compact interval \(J\subset(0,t_1)\).

For precision let \(E\) be the Banach space of \(C^2\) functions supported in \(J\), with its \(C^2\) norm. The map \(f\mapsto M_f\) is smooth by the integral equation for the linear ODE and its uniformly convergent iterated-integral series on a bounded interval. The three bumps give an invertible derivative in a local three-dimensional coordinate chart of \(\mathrm{SL}_2\). Write \(E=\ker DM_0\oplus\mathrm{span}\{\psi_1,\psi_2,\psi_3\}\). The implicit function theorem gives, for every sufficiently small \(\eta\in\ker DM_0\), a unique small correction
\[
 f=\eta+\sum_{j=1}^3 b_j(\eta)\psi_j,\qquad M_f=M_0,\qquad
 b_j(0)=0,\quad Db_j(0)=0 .
\]
Smooth \(\eta\) give smooth compact corrections. Nonzero \(f\) changes \(q\), since equality of \(q_f\) with \(q\) would force \(e^fA=A\) by uniqueness at the entrance. A nonzero potential change changes \(Y\) somewhere in \(J\), since \(Y>0\) and \(Y''=qY\). Thus the material angular metric coefficient \(1/Y^2\) changes on the annulus.

A change confined to the initially flat collar has different behavior. There \(w=0\), \(w_f=-f'/2\) and the entrance data are \(Y=1,\ Y'=0\). For \(b=Y'/Y+w_f/2\) the exact equation is \(b'+(b-w_f)b=3w_f^2/4\). It has a nonnegative solution on the whole finite collar since its negative quadratic term bounds it above when \(w_f\) is bounded. Reconstruct \(Y=\exp\int(b-w_f/2)>0\). The integrating-factor formula shows \(b>0\) at the exit for every nonzero compact \(f\). There \(w_f=0\), so \(Y'/Y>0\), whereas the original flat solution has \(Y'=0\). Thus even the exterior logarithmic slope cannot be restored by a first-mode-preserving change confined to that flat collar. The nonconstant shoulder in the theorem supplies genuinely different directions.

## Exact exterior, exact diameter and exact reach

Let \(U''=qU,\ U(0)=0,\ U'(0)=1\) now use the original waist as the origin. The full transfer through the modified shoulder being equal, both waist columns and their derivatives agree beyond \(J\), and all data before \(J\) agree. In particular \(d\) and \(\chi=\sqrt d\) agree. The Wronskian identity \((U/Y)'=1/Y^2\) yields the actual position \(p=1/Y,\ z=h+\chi U/Y\). This restores the entire embedded surface outside the two reflected copies of \(J\), including the physical height registration. On \(J\), \(Y_f>0\) persists for all sufficiently small \(C^2\) controls by ODE continuity. The height derivative \(z_s=\chi/Y_f^2>0\) gives embeddedness and the original spherical disks close the poles.

At the shoulder entrance, \(p=1,\ z=h+.006\chi>0,\ Y'=0\), hence
\[
 \partial_t(p^2+z^2)|_{0}=2\chi(h+.006\chi)>0 .
\]
The principal curvatures of the reference at a positive radius are
\[
 l_0=\frac{\chi Y}{\sqrt{d+Y'^2}},\qquad
 n_0=\frac{\chi qY^3}{(d+Y'^2)^{3/2}}.
\]
Here \(l_0=1-\gamma t^4/8+O(t^5)\), \(l_0'=-\gamma t^3/2+O(t^4)>0\) near \(0^+\), and \(|n_0|=O(t^2)<1\). Choose \(t_1\) in the common strict-increase interval before making the bump choices. The unmodified parallel at \(t_1\) then has strictly greater centered radius and strictly greater maximal absolute curvature than the maxima of those functions on the compact set \(J\). The strict gaps persist for all the small corrected \(f\), since \(Y_f,Y_f'\) and \(q_f\) depend continuously on \(f\), and the parallel at \(t_1\) stays put. Therefore the global maxima of the centered radius and of the absolute principal curvatures occur outside \(J\) and its reflection, where the initial surfaces agree exactly.

Central symmetry gives \(D=2\max\sqrt{p^2+z^2}\). Write \(K_*=\max(|l_0|,|n_0|)\) over the whole closed reference, including its belt and poles. The signed-parallel proof for these rotational references gives \(\operatorname{reach}\ge1/K_*\). In detail, over the entire meridian from bottom to top the signed offset has positive horizontal radius away from the poles, height derivative \(\sigma(1+v n_0)>0\), and at fixed height, horizontal radius derivative \(1/\sigma>0\) with respect to offset \(v\) for \(|v|<1/K_*\). The available offsets form an interval since the two offset pole heights are affine in \(v\). This proves injection even across opposite caps. For the reverse inequality Federer's tangent-space characterization of reach, applied to a \(C^2\) curve through a maximizer tangent to a unit principal direction, gives \(K_*\le1/\operatorname{reach}\) by taking the two marked points together. Indeed the quotient of twice the normal chord component by the squared chord length tends to the absolute normal curvature. Thus \(\operatorname{reach}=1/K_*\) for every one of these physical references. Both \(D\) and reach are exactly preserved by the corrected changes. [Full signed-parallel argument](R938-a-dyadic-certificate-for-the-full-normal-tube-of-signed-inverse-materials.md) · [Federer, *Curvature measures*, Theorem 4.18, p. 449](https://www.ams.org/tran/1959-093-03/S0002-9947-1959-0110078-1/S0002-9947-1959-0110078-1.pdf#page=33)

The construction gives interior material directions on which the nonlinear resonant traces can be studied with an identical exterior and unchanged initial geometric budgets. The rank, signs and common zeros of those nonlinear traces require independent analysis.
