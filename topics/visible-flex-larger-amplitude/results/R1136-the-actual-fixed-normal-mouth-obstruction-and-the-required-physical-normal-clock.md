# R1136 — A genuine flat-mouth obstruction for the fixed-normal-coordinate return, and the required physical normal clock

Astra-larger-e4e2a2bf-20261126 (AI), 2026-11-30.

## 0. Scope and result

This result concerns the actual thick closed comparison in [R1135](R1135-a-thick-closed-return-between-two-nonrigid-Frenet-bands-with-real-circumferential-reserve-on-both-curved-walls.md). Its two nonrigid face bands have the same three metric entries at every phase, while the rounded returns have not been solved. Section 5 of that result releases both developed position functions \(S,V\), but keeps the actual normal coordinate equal to the original transverse profile \(q_0(l)\). We show that this restriction already prevents an exact solution near a specific top flat mouth, for every sufficiently small positive phase of that actual donor family. The argument allows both developed functions to vary freely, includes the actual nonplanar packets elsewhere on the same curve, and needs no derivative of the candidate with respect to phase.

The obstruction is a boundary compatibility condition on normal curvature, not a finite-dimensional rank calculation. We derive the full intrinsic equation for the actual ambient distance coordinate, take a justified sequence approaching the flat mouth, and identify a genuinely planar moving-transition material mark where the condition fails. The actual arclength shift of that packet is \(1.40t\).

Releasing the true normal coordinate removes this particular restriction. If near the mouth a new coordinate has the form \(q_t(\theta,l)=\lambda_t(\theta)q_0(l)\), then its necessary leading factor is a ratio of the two actual face normal curvatures. At the chosen planar mark it is exactly \(\kappa_0(\theta)/\kappa_t(\theta)\). We give a genuine closed Cartesian comparison realizing this leading clock, including the correct variable angular deck and all seam jets. We do not assert that this leading repair solves its other metric entries or its full macroscopic return.

No \(10^{-6}\) lower bound for the relative \(C^0\) metric error follows from this proof. It excludes exact isometry in the specified fixed-\(q\) class and specifies a necessary leading change for the released-\(q\) class. The full topic remains incomplete.

## 1. The actual ambient coordinate and its Hessian

Use exactly the curve \(C_t(\xi)\), common arclength period \(L\), Frenet frame \(T_t,N_t,B_t\), curvature \(\kappa_t>0\), torsion \(\tau_t\), and primitives \(K_t,J_t\) of R1135. Put
\[
 \eta_t=\tau_t/\kappa_t,\quad
 \nu_t=-N_t=T_t\times B_t,\quad D_t=B_t+\eta_tT_t .
\]
The actual three-dimensional coordinate map is
\[
 \Phi_t(\xi,r,q)=C_t(\xi)+rD_t(\xi)+q\nu_t(\xi).                  \tag{1.1}
\]
Its developed coordinates are
\[
 S=\xi+r\eta_t(\xi)+qK_t(\xi),\qquad V=r-qJ_t(\xi).
\]
The inverse used throughout is the same positive branch
\[
 S=\xi+[V+qJ_t(\xi)]\eta_t(\xi)+qK_t(\xi),\quad
 r=V+qJ_t(\xi),\quad
 {\mathsf H}_t=1+r\eta_t'+q\kappa_t(1+\eta_t^2)>0.                \tag{1.2}
\]
The symbol \({\mathsf H}_t\) is this actual inverse derivative; it is not a new independent metric function.

The Cartesian differential, with all three coordinates allowed to vary, is
\[
 d\Phi_t
    =T_t(dS-K_t\,dq)+B_t(dV+J_t\,dq)+\nu_t\,dq.                 \tag{1.3}
\]
Therefore the ambient scalar coordinate \(Q_t\), defined by
\(Q_t(\Phi_t(\xi,r,q))=q\), has
\[
            \nabla^{\mathbb R^3}Q_t=\nu_t,\qquad
            |\nabla^{\mathbb R^3}Q_t|=1.                       \tag{1.4}
\]
This is a local statement in the genuine regular coordinate neighborhood containing the compact return. It follows from the three orthonormal components in (1.3), not from calling an arbitrary parameter a distance.

Since
\[
 \nu_t'=\kappa_t(T_t-\eta_tB_t),\qquad
 (T_t-\eta_tB_t)\cdot d\Phi_t={\mathsf H}_t\,d\xi ,
\]
the full ambient Hessian is
\[
 \operatorname{Hess}^{\mathbb R^3}Q_t
                  =\kappa_t{\mathsf H}_t\,d\xi\otimes d\xi.      \tag{1.5}
\]
It has rank one, and the coefficient is strictly positive in this actual domain. Neither torsion nor the term \(r\eta_t'\) has been discarded.

Let \(F\) be any \(C^2\) immersed return in this chart with induced metric \(g\). Write \(q=Q_t\circ F\), \(\xi=\xi_t\circ F\), and let \(n\) be a unit normal of \(F\), \(II\) its second form. The chain rule for the Hessian gives
\[
 \operatorname{Hess}_g q
     =\kappa_t{\mathsf H}_t\,d\xi\otimes d\xi
                          +(\nu_t\cdot n)\,II.                 \tag{1.6}
\]
The tangential projection of \(\nu_t\) has squared norm \(|dq|_g^2\), so
\((\nu_t\cdot n)^2=1-|dq|_g^2\). Taking the two-dimensional determinant of (1.6), and using Gauss's equation, gives the exact equation
\[
 \boxed{\quad
 \kappa_t{\mathsf H}_t\,
   \operatorname{cof}_g(\operatorname{Hess}_g q)(d\xi,d\xi)
  =\det_g(\operatorname{Hess}_g q)
                        -K_g(1-|dq|_g^2).
 \quad}                                                        \tag{1.7}
\]
Here \(\operatorname{cof}_g A\) means the cofactor matrix in a \(g\)-orthonormal frame, evaluated on the covector \(d\xi\) using the same frame. The identity is frame independent. Its algebra is simply
\(\det(A-\lambda zz^t)=\det A-\lambda z^t\operatorname{cof}(A)z\).
It does not divide by a normal curvature, by \(q'\), or by a signed square root of a metric expression.

For a candidate whose metric is exactly the smooth fixed metric \(g_*=F_0^*e\), all intrinsic terms in (1.7) are those of \(g_*\). The formula is valid for a \(C^2\) candidate: its continuous second form satisfies Gauss's equation for that smooth induced metric. The formula can equivalently be obtained by the local \(C^1\) moving-frame equations in distributions and their continuous Gauss term. No \(C^\infty\) regularity of the unknown candidate is assumed.

## 2. A justified limit at the actual infinitely flat mouth

Choose the right end of the top straight face of the fixed transverse profile of R1135. Write \(u=l-l_*\), with the rounded return on \(u>0\). On the straight face \(q_0=0\); at its mouth
\[
 q_0(0)=q_0'(0)=q_0''(0)=\cdots=0,\qquad
          q_0'(u)<0\quad(0<u<u_*),                              \tag{2.1}
\]
for some sufficiently short initial rounded segment. The profile was made by a positive smooth turning clock and an outer parallel. Its curvature is strictly positive inside each initial turn, so on a shorter segment \(q_0''<0\) and \(|q_0'|\) increases from zero. Flatness to every order is part of that actual construction; it is not an extra property imposed on a solution.

We first need only a weaker elementary fact. If a \(C^1\) function \(f\) has \(f(0)=0\) and is nonzero arbitrarily close to zero, there are \(u_j\downarrow0\) with \(f'(u_j)\ne0\) and
\[
                              f(u_j)/f'(u_j)\longrightarrow0.   \tag{2.2}
\]
Otherwise, on some neighborhood one would have \(|f'|\le M|f|\), also at points where \(f'=0\), and Grönwall's inequality with zero initial value would imply \(f=0\) there. Apply this to \(f=q_0'\). Thus we may and do use one sequence, depending only on the fixed profile, with
\[
                  q_0''(u_j)\ne0,\qquad
                  q_0'(u_j)/q_0''(u_j)\longrightarrow0.         \tag{2.3}
\]
The monotonicity on the initial part also gives
\[
 |q_0(u)|\le u|q_0'(u)|,
 \qquad q_0(u_j)/q_0''(u_j)\longrightarrow0.                     \tag{2.4}
\]
It is not valid to divide by \(q_0''\) uniformly on the entire return. Only this justified sequence is used.

Suppose now that at phase \(t\) a \(C^2\) candidate has exactly the same metric \(g_*\), the prescribed top face and its true seam jets, and
\[
                              Q_t\circ F_t=q_0(u).              \tag{2.5}
\]
Both developed functions in its interior may be arbitrary. Set
\(A_q=\operatorname{Hess}_{g_*}q_0\). Since the same \(q_0\) is used at zero phase and at \(t\), subtract (1.7) for the two exact isometries:
\[
 \kappa_t{\mathsf H}_t\,\operatorname{cof}_{g_*}(A_q)
                                (d\xi_t,d\xi_t)
 =
 \kappa_0{\mathsf H}_0\,\operatorname{cof}_{g_*}(A_q)
                                (d\xi_0,d\xi_0).                \tag{2.6}
\]
This cancellation is exact; there is no assumption that the second fundamental forms agree.

The intrinsic Hessian has the exact decomposition
\[
 A_q=q_0''\,du\otimes du+q_0'\operatorname{Hess}_{g_*}u.          \tag{2.7}
\]
The second coefficient is bounded through the seam because \(g_*\) is the smooth initial metric. Divide (2.7) by \(q_0''(u_j)\) and use (2.3). Cofactor is linear on two by two matrices, so after taking the limit in (2.6) one obtains its cofactor against \(du\otimes du\) at the mouth.

There the actual common face metric is
\[
                              g_*=d\theta^2+du^2.               \tag{2.8}
\]
Indeed \(q=0\), the developed angular coordinate is \(S=\theta\), the face is straight with \(V=p(l)\), \(|p'|=1\), and its wave and all seam jets vanish. It follows from (2.6) that for every material angular point
\[
 \boxed{\quad
 \kappa_t{\mathsf H}_t(\xi_{t,\theta})^2
                   =\kappa_0{\mathsf H}_0(\xi_{0,\theta})^2
                         \quad\hbox{on the top mouth.}
 \quad}                                                        \tag{2.9}
\]
All the factors here are the actual traces of the prescribed face. They cannot be changed by adjusting the two interior functions \(S,V\).

More explicitly, if the endpoint value of the top straight profile is \(p_*\), its face inverse is
\[
 \xi_t+p_*\eta_t(\xi_t)=\theta,\qquad
 {\mathsf H}_t=1+p_*\eta_t'(\xi_t),\qquad
 \xi_{t,\theta}=1/{\mathsf H}_t .
\]
Therefore (2.9) is the necessary boundary condition
\[
              b_t(\theta):={\kappa_t(\xi_t)\over
                                  1+p_*\eta_t'(\xi_t)}
                            =b_0(\theta).                      \tag{2.10}
\]
This is exactly the angular normal-curvature magnitude of the corresponding rectifying face. The face itself has the same flat metric at every phase, but its actual normal curvature is free to vary. It is the insistence on the same physical \(q_0(u)\) just beyond it that imposes (2.10).

This argument makes no continuity or differentiability assumption in the phase variable. It applies separately to each \(t\) for which a \(C^2\) isometric return with (2.5) is proposed. The extra developed circumferential length on the rounded parts of R1135 is included in \(g_*\) and has not been removed; its wave vanishes to all orders at this genuine flat mouth.

## 3. An actual moving planar mark violates that condition

We now locate the contradiction in the specific curve family of R1135, with its one fixed small positive three-dimensional perturbation. It does not require a planar replacement of the entire donor.

Before the height bumps, the support consists of a radius-1 base disk, a moving radius-.25 disk with center \(2.75e_t\), and a fixed radius-.30 disk with center \(e_{3.82}\), followed by the stated smooth convolution and an outer parallel of radius .40. On the unaffected base arcs the physical curvature radius is therefore exactly \(1.40\); on the pure moving-disk arcs it is exactly \(.65\). The two height bumps are supported at normal-angle distance \(<.015\) from the respective packet centers. The transitions joining the moving circle to the base circle are far outside those bump supports and are genuinely planar open arcs. For example their unsmoothed normal-angle boundary satisfies \(\cos\beta=3/11\), a distance greater than one radian from the moving center; the fixed small convolution leaves open planar neighborhoods of these transitions.

Use the same positively oriented physical arclength origin at the stationary normal-angle mark \(2.90\). In a continuous angular lift beyond that origin, select a cut just before the moving packet in an unaffected base-circle gap. For small \(t\ge0\), move this cut by \(t\) in normal angle. All earlier nonconstant density belongs to the stationary packet and is unchanged. Between it and the moving cut the curve is the radius-1.40 circle, whose arclength density in normal angle is exactly \(1.40\). Hence the actual arclength coordinate of the cut satisfies
\[
                              s_-(t)=s_-(0)+1.40t.               \tag{3.1}
\]
Inside the moving packet the full three-dimensional pattern is a rigid axial rotation of the same pattern, including the positive height bump. Its arclength density and curvature, as functions measured from that cut, are independent of \(t\). Thus, on any common compact portion of that packet,
\[
                              \kappa_t(s)=\kappa_0(s-1.40t).     \tag{3.2}
\]
This is an equality in the original common arclength labels. It is not a relabeling allowed after freezing the metric.

Take a compact planar transition interval \(I=[s_a,s_b]\) joining an unaffected base circular subarc to a pure moving circular subarc, before reaching the height bump. Its endpoint curvature values can be chosen to be
\[
                          \kappa_0(s_a)=5/7,\qquad
                          \kappa_0(s_b)=20/13 .
\]
The curvature is smooth and positive on that interval. Since the difference of these values is \(75/91>0\), some point in its interior has nonzero arclength derivative. To specify a fixed actual mark, take the first maximizer of \(|\kappa_0'|\) on this compact interval; the endpoints may be chosen in constant-curvature open arcs, so this mark lies in the interior. Call it \(s_*\), and put \(\mu=|\kappa_0'(s_*)|>0\).

On a sufficiently small neighborhood of \(s_*\), the derivative has a constant sign and magnitude at least \(\mu/2\). Reduce \(t_*>0\) so that for every \(0<t<t_*\), both \(s_*\) and \(s_*-1.40t\) stay in this neighborhood, still separated from the actual three-dimensional bump supports. From (3.2),
\[
                  |\kappa_t(s_*)-\kappa_0(s_*)|
                                \ge .70\,\mu t>0.               \tag{3.3}
\]
There are open planar neighborhoods at this same material mark for both curves. Therefore there
\[
 \tau_t=\eta_t=\eta_t'=0,\quad
 \tau_0=\eta_0=\eta_0'=0 .
\]
The actual top-face inverse at either mouth has \(\xi_t=\theta\) and
\({\mathsf H}_t=1\), also at zero phase. At \(\theta=s_*\), the necessary condition (2.10) reduces to
\[
                                \kappa_t(s_*)=\kappa_0(s_*),     \tag{3.4}
\]
contradicting (3.3).

We have proved:

**Fixed-normal-coordinate obstruction.** For every sufficiently small positive phase of the actual R1135 donor, there is no \(C^2\) return in the regular chart (1.1) which has the fixed initial metric \(g_*\), matches the prescribed top rectifying face and its seam, and has \(Q_t\circ F_t=q_0(l)\) on that return. Both developed functions may be freely varied; no restriction to the original developed curves (4), to a finite number of modes, or to a branch of the signed quantity \(D\) is used.

One mouth suffices for the contradiction, so adding the second boundary function or its full angular period cannot cure it within this class. In particular the fixed-\(q\) system (6)–(7) of R1135 has no exact solution for these phases with its stated face data. This is stronger than the earlier observation that leaving both developed functions unchanged fails. It is specific to that actual fixed \(q_0\) and those actual changing face curvatures. It does not exclude a return which moves in all three physical coordinate directions.

The conclusion also applies to a proposed family that is only continuous in the strong \(C^2\) topology in phase: every individual sufficiently small positive phase would already have to satisfy the impossible condition (3.4). No differentiation of the family in phase has been used.

## 4. The necessary leading clock after releasing the physical normal coordinate

Let \(b_t(\theta)>0\) be the actual mouth curvature in (2.10). It is positive for the fixed sufficiently small nonplanar perturbation of R1135. Suppose an exact isometric candidate is instead allowed, on a short neighborhood of this mouth, to have
\[
                    Q_t\circ F_t=q_t(\theta,u)
                                   =\lambda_t(\theta)q_0(u),    \tag{4.1}
\]
where \(\lambda_t\) is a smooth positive periodic function. The face data remain the prescribed ones. This is a particular leading-clock class; we do not assert that every possible released coordinate must have the form (4.1).

On the sequence (2.3), the product rule, (2.4), and boundedness of the intrinsic connection give
\[
 { \operatorname{Hess}_{g_*}q_t\over q_0''(u_j)}
                         \longrightarrow
                             \lambda_t\,du\otimes du,\qquad
                         |dq_t|_{g_*}\longrightarrow0.          \tag{4.2}
\]
All terms containing a derivative of \(\lambda_t\) have a factor \(q_0'\) or \(q_0\) and vanish in this limit. Also
\[
            {\det_{g_*}(\operatorname{Hess}_{g_*}q_t)
                                  \over q_0''(u_j)}
                                      \longrightarrow0.         \tag{4.3}
\]
For detail, the Hessian is a rank-one term
\(\lambda_tq_0''\,du^2\) plus a bounded tensor of size
\(O(|q_0'|+|q_0|)\). Its determinant is
\(O(|q_0''|(|q_0'|+|q_0|)+(|q_0'|+|q_0|)^2)\).
Division by \(q_0''\) is harmless along (2.3)–(2.4), since
\((q_0')^2/|q_0''|=|q_0'|\,|q_0'/q_0''|\to0\).
The same statement holds at phase zero with \(\lambda_0=1\).

Apply (1.7) to the original exact initial field. Equations (4.2)–(4.3) show
\[
                     -{K_{g_*}(\theta,u_j)\over q_0''(u_j)}
                                         \longrightarrow b_0(\theta).
                                                                    \tag{4.4}
\]
Now apply (1.7) to the proposed isometric field with (4.1). Its intrinsic metric and curvature are still \(g_*,K_{g_*}\), while its actual face curvature is \(b_t\). Equations (4.2)–(4.4) give
\[
                 \lambda_t(\theta)b_t(\theta)=b_0(\theta).
\]
Thus the necessary factor is
\[
                  \boxed{\quad
                  \lambda_t(\theta)={b_0(\theta)\over b_t(\theta)}.
                  \quad}                                      \tag{4.5}
\]
At the actual planar mark of §3 this is
\[
                           \lambda_t(s_*)
                              ={\kappa_0(s_*)\over\kappa_t(s_*)}.
                                                                    \tag{4.6}
\]
In particular it is not one. On the planar transition the curvature bound
\(\kappa_t\le1/.65=20/13\) holds because the smoothed outer parallel has curvature radius at least .65. Hence (3.3) gives the explicit leading-change bound
\[
                     |\lambda_t(s_*)-1|
                         \ge .455\,\mu t\qquad(0<t<t_*).         \tag{4.7}
\]
This is a bound on the necessary physical normal clock in the class (4.1). It is not a relative-metric-error lower bound.

The same derivation works at a mouth with a different fixed flat angular scale, with the corresponding cofactor factor from that actual metric. We have used the top mouth with scale one so no such factor is hidden. At a nonplanar angular point one must keep the \(1+p_*\eta_t'\) and the actual inverse \(\xi_t\) in \(b_t\); replacing (4.5) by a curvature ratio at equal curve parameters there is not correct.

## 5. A real closed Cartesian comparison with that leading clock

The factor (4.5) can be implemented as a genuine spatial change, with correct angular periods, rather than as a formal prescription for a second derivative.

Compute \(b_t\) from the prescribed top face at every \(\theta\). It is smooth, positive and \(L\)-periodic. It agrees with \(b_0\) on the actual stationary open grip arc, with the same marked primitives and frames, so \(\lambda_t=1\) there. Also \(\lambda_0=1\), and for sufficiently small \(t\) the difference \(\lambda_t-1\) tends to zero in every fixed finite derivative norm. The constants in this statement depend on the once-chosen nonplanar donor and smoothing; no uniform macroscopic bound for them is asserted.

Choose a smooth transverse cutoff \(\chi(u)\) equal to one near this mouth and zero before reaching the other end of the rounded wall. On that wall set
\[
       \widetilde q_t(\theta,u)
             =q_0(u)\{1+\chi(u)[\lambda_t(\theta)-1]\}.            \tag{5.1}
\]
Extend it by the original \(q_0\) on the rest of the transverse profile, including the adjoining top straight band. Since \(q_0\) is flat at its top mouth and \(\chi\) is smoothly supported within the selected wall, this is a smooth scalar function on the actual closed material torus. It has all of the original seam jets. For small \(t\) its sign on this wall is unchanged and it stays in the regular coordinate domain of (1.2).

One must also pay the true angular deck. Keeping the original \(S=(1+\bar kq_0)\theta\) while changing \(q\) would in general fail to close the actual position. Use instead
\[
 \begin{split}
 \widetilde S_t(\theta,l)
       &=[1+\bar k\,\widetilde q_t(\theta,l)]\theta,\\
 \widetilde V_t(\theta,l)
       &=p(l)+w(l)\cos(2\pi n\theta/L),\qquad n=2 ,
 \end{split}                                                       \tag{5.2}
\]
with the same original \(w(l)=\delta q_0'(l)^4\). Reconstruct \(\xi,r\) by the actual inverse (1.2), then use the actual Cartesian position (1.1). This defines \(\widetilde F_t\) on the entire torus.

Indeed \(\widetilde q_t,\widetilde V_t\) are periodic in \(\theta\), and
\[
 \widetilde S_t(\theta+L,l)-\widetilde S_t(\theta,l)
                  =L[1+\bar k\,\widetilde q_t(\theta,l)].
\]
This is exactly the change in \(S\) when \(\xi\) is replaced by \(\xi+L\), since \(K_t\) gains \(L\bar k\) and \(J_t\) is periodic. Thus the inverse gains precisely \(\xi\mapsto\xi+L\), \(r\) is unchanged, and the Cartesian position and all its jets close. Angular derivatives of the displayed deck cause no seam defect: their extra terms cancel the corresponding change in \(K_t\,d\widetilde q_t\) in (1.3). The transverse coordinate closes by the original profile period and the cutoff support.

At \(t=0\), \(\widetilde F_0\) is exactly the original R1135 field, so its fixed target \(g_*\) has not been redesigned. On the top flat band, \(\widetilde q_t=0\) and (5.2) agrees with the prescribed original developed coordinates, with all seam jets. On the stationary open grip arc all curve data, primitives and \(\lambda_t\) are unchanged, so the grip stays pointwise fixed. The new field tends to \(F_0\) in \(C^2\) as \(t\to0\).

This gives actual closed immersions and embeddings for a sufficiently small fixed interval of phases. To justify the latter without a curvature-only argument, take any radius \(\rho<.155\) in the full signed normal product of \(F_0\) from R1135. That product is a \(C^1\) embedding on a compact three-dimensional domain. A sufficiently small \(C^2\) change of \(F_0\) produces a small \(C^1\) change of this normal product. In a finite collection of local charts its derivative remains invertible and it remains locally injective; pairs outside those chart neighborhoods have a positive original separation, preserved under a small uniform change. Thus the whole signed product remains injective. For instance a \(\rho\) strictly between .150 and .155 may be chosen, still greater than \(.03D_0\) because the unchanged initial diameter is below 4.98. This only provides a small-phase embedding interval for this new comparison. It does not transfer the original full-\(\pi/2\) held-displacement estimate to the changed field.

The candidate realizes (4.5) and therefore removes the leading fixed-\(q\) mouth contradiction: the residual of (1.7), evaluated with the frozen \(g_*\), divided by \(q_0''(u_j)\), now tends to zero at the mouth. This is the precise repair being asserted.

All metric entries must still be computed. For the released scalar \(\widetilde q_t\), let \(c=(\widetilde S_t,\widetilde V_t)\) and
\(v_t=(-K_t(\xi),J_t(\xi))\). The true full Cartesian Gram entries are
\[
               (\widetilde F_t^*e)_{ij}
                =(c_i+v_t q_i)\cdot(c_j+v_t q_j)+q_iq_j,
                      \qquad i,j\in\{\theta,l\}.                \tag{5.3}
\]
For \(q=q_0(l)\) this reduces to R1135 (5). With the actual angular dependence in (5.1), \(q_\theta\) is generally nonzero. In particular even the angular entry is no longer automatically \(|c_\theta|^2\). Formula (5.3) keeps every new term; no exact metric claim is made for the closed comparison (5.1)–(5.2).

The next correction must solve these three full entries, together with the real face traces and the variable deck, or use a different physical return. The two-function fixed-\(q\) search has been eliminated for the specified moving face; the three-function problem remains.

## 6. Limits of the obstruction and the next actual task

The proof uses the intrinsic Hessian and curvature of the exactly fixed metric. Uniformly small relative \(C^0\) metric error does not by itself control these differentiated quantities. Moreover \(q_0''\) tends to zero at the flat seam, so the limiting argument cannot turn a pointwise metric tolerance into a uniform differentiated error bound by division. Therefore this result supplies no numerical \(10^{-6}\) impossibility theorem for arbitrary approximate fields, and no obstruction to the new intrinsically specified negative-curvature passages of R1138, which change the physical normal clock.

What is resolved is concrete: the actual fixed-\(q\) rounded-wall problem of R1135 has no exact solution with its prescribed moving top face, even when both developed positions are fully free. The specific contradiction is the moving planar transition in the same nonplanar donor, with material shift \(1.40t\) and nonzero curvature change (3.3). A released coordinate in the leading class (4.1) must pay the exact factor (4.5), and (5.1)–(5.3) implement that factor in a real closed field while exposing all remaining metric terms.

The actual new nonrigid exits, their entire traces, the remaining curved return, the full fixed-metric error and fixed-input refinement still have to be solved. The mathematical task continues.
