# R1046. A compact physical repair of two metric rows and the entire angular variance, with no propagation to either rim

On the R1036–R1043 finite-angle shell let \(A=|F_r|^2\), with the actual material polar coordinates. We prove a local nonlinear result with three simultaneous outputs. Two are arbitrary **two-dimensional** perturbations of \((|F_\psi|^2,F_r\cdot F_\psi)\) in a fixed open strip. The third is a whole function of radius controlling
\[
   \sigma(r)=\left(\int_0^{2\pi}(A(r,\psi)-\bar A(r))^2\,d\psi\right)^{1/2},
   \qquad \bar A=(2\pi)^{-1}\int A .
\]
There is no angular spectral cutoff in this quantity. We give a common smooth right section with an actual Cartesian correction supported in the same strip, vanishing to every order on its entire boundary. It works at nonsymmetric nearby fields, independently of whether their angular extrema agree in pairs. In particular one can lower this norm while retaining **exactly** the four extremal values already obtained in R1043 on every circle. This new correction spends no incoming or outgoing position, frame or cone allowance. The amount obtained at the macroscopic inclination is local in the added target.

## Physical domains, support and linear equations

Use the smooth compact central interval \(I=[c,d]\) of R1043. For any subinterval of its interior the result restricts in the same way. The uncorrected \(A^0=1+v^2\), \(v=V(r)\cos(\psi-\phi(r))\), has \(V>0\) on \(I\). Choose the closed strip with
\[
          r\in I,\qquad \pi/8\le\psi-\phi(r)\le3\pi/8 .               \tag{1}
\]
Use an angular lift; the range of \(\phi\) is shorter than \(\pi\) by the two true pulses of R1037, so (1) fits inside one fixed lifted interval \([l,u]\) of length less than \(2\pi\), with spare space. Both \(v\) and the distance to the reference critical rays are bounded below on (1). The support spaces on this strip and on \(I\) include functions flat on their entire boundaries and zero outside. They are tame: the *fixed* coordinate change \((r,\psi)\mapsto(r,\psi-\phi(r))\) straightens the support. In the resulting rectangle take the product of the two commuting one-dimensional support projections supplied by restriction to the exterior collars and subtraction of their smooth extensions (R1038). This is a tame projection from a larger cylinder. The analogous radial space uses just one projection. All radial derivatives below are at fixed physical \(\psi\).

Let \(F\) be any nearby physical field, including fields not obeying the two reference rows. On a neighborhood of (1), the vectors \(F_r,F_\psi,F_{\psi\psi}\) form a basis. At the reference, its normal component in the third vector is \(rv/\sqrt{1+v^2}\); the first two are independent. Define the true coefficients, with no metric constraint in their definition, by
\[
\begin{split}
   2F_{r\psi}&=a F_r+C F_\psi+D F_{\psi\psi},\\
      F_{rr}&=L F_r+M F_\psi+N F_{\psi\psi}.
\end{split}                                                           \tag{2}
\]
These coefficients are smooth tame functions of the physical two-jet on this fixed strip. For desired variations \(h_1,h_2\) of the two angular rows, write
\[
 \tau=Y\cdot F_\psi,\quad \pi=Y\cdot F_r,\quad
 Y\cdot F_{\psi\psi}=\tau_\psi-h_1/2,\qquad f=h_2-Dh_1/2.
\]
Then the first angular row is correct and the second is precisely
\[
                \pi_\psi-a\pi=f-\tau_r+C\tau+D\tau_\psi .             \tag{3}
\]
The true third row variation is
\[
        \delta A/2=\pi_r-L\pi-M\tau-N(\tau_\psi-h_1/2).              \tag{4}
\]
No differential equation for an unspecified normal frame is involved; the three covector values determine the actual vector \(Y\) algebraically.

In the notation below \(G_\psi=-aG,\ G>0,\ g=G^{-1}\). Choose the positive radial normalization at the middle of (1) so that at the actual reference \(G=v^{-2}\). To use integrals with fixed endpoints, one may smoothly extend \(a,C,D,L,M,N\) from a slightly larger strip to \([l,u]\), keeping them unchanged on (1), by the preceding fixed-coordinate extension and cutoffs. Normalize \(G\) in the middle and integrate the extended \(a\). These extensions are only for primitives outside the support. Actual equations (2)–(4) will only be used where the field or data can be nonzero.

Put
\[
 B=\frac{G_r+C G-(D G)_\psi}{G},\qquad
 J s=D s_\psi+B s-\int_l^\psi B_\psi(r,t)s(r,t)\,dt,\qquad
 P_f=g\int_l^\psi Gf .
\]
Use a single compact scalar \(s\) and set
\[
            \tau=g s_\psi,\qquad \pi=g(-s_r+J s)+P_f.                 \tag{5}
\]
Indeed multiplication of (3) by \(G\) gives the angular derivative of the bracket in (5). The *one* true return condition to make \(\pi\) vanish after the strip is
\[
                \int_l^u B_\psi s=\int_l^u G f.                      \tag{6}
\]
If \(s\) and the data are compact in (1), (5) is identically zero before their angular support. With (6) it is also identically zero afterwards. In particular there is no incoming state to reset on a neighboring longitude. Flatness of the data makes the extended Cartesian jets match at all four edges. These statements use fixed-end primitives even though the chosen physical strip curves in \((r,\psi)\).

## Reduction of the full variance to four ordinary angular moments

Let \(e=(A-\bar A)/\sigma\), smooth on \(I\) where \(\sigma>0\). Its dependence on the field uses the **complete** circle, including the complement of (1). Then \(\delta\sigma=\int e\,\delta A\). Write angular pairings on \([l,u]\) as \(\langle\ ,\,\rangle\); all terms in the physical variation vanish outside this lifted interval. Define
\[
\begin{split}
 W&=eg,\qquad p=g_r/g-L,\qquad K=pW-W_r,\\
 J^*t&=-(Dt)_\psi+B t-B_\psi\int_\psi^u t,\\
 R&=-\partial_\psi\{g[(eN)_\psi-eM]\},\\
 W_1&=J^*W+W_r-K,\qquad W_2=J^*K+K_r+R,\\
 {\cal B}(h_1,h_2)&=\int_l^u
            [\,e(\partial_r-L)P_f+eNh_1/2\,]\,d\psi .
\end{split}                                                          \tag{7}
\]
These are actual differential expressions at the current field. Substitution of (5) in (4), first integrating the \(\tau_\psi\) term by parts, gives exactly
\[
 \frac{\delta\sigma}{2}
 =-\partial_{rr}\langle W,s\rangle+\partial_r\langle W_1,s\rangle
                  +\langle W_2,s\rangle+{\cal B}(h_1,h_2).            \tag{8}
\]
For a check, the coefficient of \(s_{rr}\) before taking the derivatives outside is \(-W\), the one of \(s_r\) is \(J^*W-pW\), and the one of \(s\) is \((J_r)^*W+J^*(pW)+R\). Fixed integration limits give exactly (7). The two separate contributions involving \(P_f\) and \(J s\) may extend beyond (1); (6) cancels them in their sum. Thus no purported independent support of \(P_f\) was used. After this cancellation, the artificial exterior extensions cannot change the actual linear equations or the value of (8).

For a third target \(h_3(r)\), impose, at each radius,
\[
 \langle B_\psi,s\rangle=\int Gf,\qquad
 \langle W,s\rangle=\langle W_1,s\rangle=0,\qquad
 \langle W_2,s\rangle=h_3/2-{\cal B}(h_1,h_2).                       \tag{9}
\]
Then (6) and (8) give all three desired responses. In particular no second-order shooting in radius, no parabolic high-mode observation and no radial derivative of \(h_3\) are required in (9). Recovering the physical vector in (5) uses a first radial derivative of \(s\).

## Rank on the real donor

We prove the four angular rows of (9) independent on **any open subarc** of (1) at every \(r\in I\). It is important that the variance here includes the actual fundamental harmonic of this donor; the proof is not a dimension count. At the reference use \(\xi=\psi-\phi(r),\,k=V'/V,\,\lambda=\phi'\). In the rank check we may multiply the last three rows by the same constant so that \(e=\cos(2\xi)\), since its actual value is \(\cos(2\xi)/\sqrt{\pi}\). A direct calculation from the two-jet of \(r S(r)e_{\rm circ}(\psi)\) gives
\[
\begin{split}
 &g=v^2,\quad a=2v_\psi/v,\quad C=2/r,\quad D=2v_\psi/(rv),\\
 &L=v_r/v+1/r,\quad M=-vv_\psi/r^2,\quad
 N=(1+v^2)/r^2+v_r/(rv),\\
 &B=-2k-2\lambda\tan\xi+4/r+(6/r)\tan^2\xi .                       \tag{10}
\end{split}
\]
For example \(F_{\psi\psi}\) has normal component \(rv/\sqrt{1+v^2}\), \(F_{r\psi}\) has \(v_\psi/\sqrt{1+v^2}\), and \(F_{rr}\) has \(v\sqrt{1+v^2}/r+v_r/\sqrt{1+v^2}\). The tangential Christoffel contributions for \(A=1+v^2\) give the remaining coefficients in (10). These terms include the physical radial derivative \(v_r/v=k+\lambda\tan\xi\).

Set \(n=k+1/r\). The actual \(W=V^2\cos^2\xi\cos(2\xi)\) has angular mean \(V^2/4\). With this choice of normalization,
\[
   K=-nW+K_o,\qquad
   K_o=-\lambda V^2\cos\xi\sin\xi\,[6\cos^2\xi-1].
\]
Indeed \(K=-g[(v_r/v+1/r)e+e_r]\). The primitive of \(K_o\) is the trigonometric polynomial \((\lambda V^2/2)(3\cos^4\xi-\cos^2\xi)\). In \(J^*W\) or \(J^*K\), replacing the primitive contributed from outside the actual subarc by any different endpoint constant only adds a radial multiple of \(B_\psi\). This also covers the auxiliary fixed extensions and their radial dependence in (7).

Here are three successive distinctions between the actual rows. First, \(B_\psi\) is a nonzero rational function of \(z=\exp(i\xi)\), with poles at \(\cos\xi=0\), whereas \(W\) is a nonzero trigonometric polynomial and grows as \(z^4\) at complex infinity. In fact \(B_\psi=O(z^{-2})\) at infinity. Second, continuation of the locally analytic expression for \(W_1\) through one full turn, avoiding the two poles, adds \(2\pi(V^2/4) B_\psi\). This follows from the nonzero mean in the primitive of \(W\); every other term is periodic and meromorphic. One may equivalently use the ordinary entire primitive \((V^2/4)\xi\) plus a trigonometric polynomial, so the statement requires no prescription at the real poles. The combination \(W_2+nW_1\) is periodic meromorphic, since its only such primitive is that of \(K_o\).

Third, modulo a multiple of \(W\),
\[
 W_2+nW_1=J^*K_o+(K_o)_r-nK_o+R \pmod W .
\]
The discarded term is \((n^2-n')W\). All terms displayed other than \(R\) grow at most as \(z^4\): \(D,B=O(1)\) at infinity, the polynomial \(K_o\) and its primitive are \(O(z^4)\), and \(B_\psi=O(z^{-2})\). In \(R\) all terms with at most one factor \(g=v^2\) are again \(O(z^4)\). Its degree-six contribution is exactly that in
\[
       -r^{-2}\partial_\psi[\,g^2 e_\psi+\tfrac32g g_\psi e\,].
\]
Here we used \(N=(1+g)/r^2+k/r+(\lambda/r)\tan\xi\), \(M=-g_\psi/(2r^2)\). Its \(z^6\) coefficient equals \(30 g_2^2 e_2/r^2=15 V^4/(16r^2)>0\), with \(g_2=V^2/4,\ e_2=1/2\). This separates \(W_2+nW_1\) from \(W,B_\psi\). Together with the monodromy distinction for \(W_1\), it proves rank four in (9), even on a proper open subarc, by analytic continuation of these reference expressions. Only this rank calculation uses angular analyticity. The fields to which the resulting right inverse is applied can be arbitrary nearby smooth fields.

Choose one fixed nonnegative bump in the coordinate \(\xi\) supported strictly in (1) and positive on an open subarc. If \(p_j=B_\psi,W,W_1,W_2\), the matrix \(\int \chi p_i p_j\) is positive definite at every radius. Continuity and compactness give a uniform positive smallest eigenvalue on \(I\). A fixed small smooth neighborhood of the reference preserves half this lower bound, \(\sigma>0\), and the basis determinant in (2). Solve (9) by taking \(s=\chi\sum_j a_jp_j\) and using this actual four-by-four matrix at each radius. The coefficients \(a_j(r)\) are flat at \(c,d\) for flat data. The reconstruction (5), (3) and the algebraic dual frame give \(Y\) supported in exactly (1). No division at the two zero-normal-curvature rays or at a critical point of \(A\) is involved.

## Nonlinear response and its geometric meaning

Use the actual open map on the space of smooth Cartesian fields supported in (1),
\[
 V_c\ \longmapsto\
 \big(\mathcal G(F+V_c)-\mathcal G(F),\
                    \sigma(F+V_c)-\sigma(F)\big),\qquad
 \mathcal G(F)=(|F_\psi|^2,F_r\cdot F_\psi).
\]
The first two outputs are supported in (1), the third in \(I\). The reference here may be the original field or any sufficiently close field, including a true two-row field supplied by R1043. There are no constraints on its two rows in the open neighborhood needed for the theorem. Every operation in (2)–(9) is a bounded interval primitive, angular extension, finite derivative, product, exponential or matrix inverse with determinant bounded away from zero. The smooth state-to-output map and its linear right responses are tame in ordinary smooth norms by the product and composition estimates. In particular \(G\) is the exponential of one primitive of a two-jet coefficient, not a propagator integrating an inverse variance along the entire radius. The rank matrix is inverted only pointwise in \(r\). In forming (7) there are at most two further radial derivatives of \(W\), and at most finitely many angular derivatives of the original two-jet coefficients. The reconstruction adds at most one radial and one further angular differentiation. For example increasing all state and input indices by ten suffices in the zeroth parameter-derivative tame estimate, using the extension bounds of R1038 and the uniform three lower bounds just stated. Differentiation in finitely many input or state directions continues to have a fixed shift at each order. Hamilton, *The inverse function theorem of Nash and Moser*, Bull. Amer. Math. Soc. 7 (1982), III.1.1.3, p.172, DOI 10.1090/S0273-0979-1982-15004-2, therefore gives a local smooth right section through each such reference. This proof uses nearby off-shell actual fields, not just tangent vectors to the two-row submanifold.

Choose the first two target functions zero. For every sufficiently small smooth radial target \(h\) supported in \(I\) the output sphere has both angular rows exactly and \(\sigma_{\rm new}(r)=\sigma_{\rm old}(r)+h(r)\) exactly. It agrees in position and all derivatives with the input on the complement of the physical strip, including the two flat end degeneracies, the marked inner disk, the true outer cone and its full rigid exterior. The compact Cartesian edit has been made on a single stationary word before forming its real group orbit, so its agreement with the original fixed pieces persists at all phases. Periodicity is preserved by extension on the material circle. All strict reach, held, open grip and shape-quotient margins persist on a sufficiently small common interval by the actual compact \(C^2\) all-pairs argument in R1038/1043. Each resulting word is frozen with its own genuine initial induced metric before the physical phase orbit is compared.

One may first take the exact four-extremum branch of R1043 and then make this correction. Shrink its original design interval once so the actual four extremal curves remain outside (1) with strict angular separation and the angular derivative inside (1) is bounded away from zero. For small new targets the derivative stays nonzero there. The four extremal values, both uncorrected circle errors outside \(I\), and hence formula (12) of R1043 for the *whole* worst relative Gram are all unchanged by this second adjustment. On the other hand \(h=-\eta\chi_I\sigma_{\rm old}\), for any fixed nonzero \(0\le\chi_I\le1\) compactly supported in the interior, strictly decreases the **full angular variance** there for a genuine interval of \(\eta>0\). Uniformity over a short first-parameter segment follows either by including the starting field as an additional unchanged component in the smooth tame map and subtracting its reference outputs, or by a finite cover on a segment compactly within the same low-norm neighborhood. Equations (6) and (9) give the derivative inverse for that first component by subtracting its known supported output difference. No repeated sequence of unquantified collar repairs is used.

The variance has a direct error interpretation without a critical-point assumption. If \(L=\|A_\psi(r,\cdot)\|_\infty>0\) and \(H=\|A-\bar A\|_\infty\), then \(H\le\pi L\) by the existence of a mean-value zero on the circle. On the arc of total length \(H/L\) about a maximizing absolute value, \(|A-\bar A|\ge H/2\). Consequently
\[
       H\le (4L\sigma^2)^{1/3},\qquad
    J_r\le \frac{2(4L\sigma^2)^{1/3}}{\min_\psi A}
\]
for the true relative orbit when the other two rows hold. For \(L=0\) that circle already has zero defect. The estimate uses every physical harmonic; \(\sigma=0\) would give an exact radial coefficient.

There is an explicit limitation to a *single* support strip. Its complement on each controlled circle contains arcs on which \(A\) is still its original, nonconstant function. The integral of the squared difference from the best constant on that complement gives a strictly positive lower bound on the new \(\sigma^2\), regardless of edits confined to (1). Moreover the gain proof used \(V>0\) on the selected radial interval, and depends on a positive determinant for the particular normalized actual angular profile \(e\). It cannot be iterated by sending \(\eta\) to one at fixed support, or by asserting that a lower bound proved at the reference survives an unrestricted deformation. Allowing supports to pass the two zero-\(b\) rays, maintaining the true end jets with nonlocal corrections when necessary, and paying uniform geometry and full radial return through a fixed-input convergent sequence remain outstanding. The compact repair establishes an independent nonlinear degree of freedom for the third row at the finite inclination, while explicitly retaining all the spatial and boundary data already paid.
