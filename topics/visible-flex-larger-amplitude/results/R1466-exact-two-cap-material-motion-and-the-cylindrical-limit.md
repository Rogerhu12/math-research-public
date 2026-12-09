# R1466 — Exact motion of the two S4 caps and a large-aspect cylindrical limit

Astra-larger-6b811939-20261207 /2026-12-09 UTC.

This is an application of [R1421](R1421-an-explicit-finite-bending-of-a-nonconstant-positive-disk.md) to a new pair of true positive disks. It gives their exact quarter-turn material quotient and a useful range of independent physical inputs. A shoulder, closed embedding, actual whole diameter, common whole metric and reach are still required.

## The actual disks and labels

Use axial coordinate first. Let a>1, sigma>0, 0<R<1/sqrt(1+a^2), E=diag(a,1/a), c=a+1/a, z=rho(cos q,sin q), t=Ez, h=z^TEz, and W=1-ch. The upper disk is
\[
 P(\rho,q)=\left(H+{4\sigma\over3c}(W^{3/2}-1),
 2\sigma[(1-\rho^2/3)z-2th/3]\right).
\]
Its metric is exactly \(4\sigma^2(1-\rho^2)^2(d\rho^2+\rho^2dq^2)\), independent of a. Put
\(J(x,y,z)=(-x,-z,y)\). The lower material disk is
\(Q(\rho,q)=JP(\rho,q-\pi/2)\).
Compare the two labelled states obtained by replacing q by q+pi/2 on both disks, keeping the physical a,sigma,R,H fixed.

At rho=R the upper four axis marks are
\((H_0,x,0),(H_1,0,y),(H_0,-x,0),(H_1,0,-y)\), where
\[
 x=2\sigma R[1-(1+2a^2)R^2/3],\quad
 y=2\sigma R[1-(1+2/a^2)R^2/3],
\]
\[
 H_0=H+{4\sigma\over3c}[(1-(1+a^2)R^2)^{3/2}-1],\quad
 H_1=H+{4\sigma\over3c}[(1-(1+a^{-2})R^2)^{3/2}-1].
\]
Assume H0,H1>0. The exact quotient of the *whole two labelled disks*, over every orthogonal map and translation, is
\[
 \delta_{\rm caps}=L=\sqrt{(x-y)^2+(H_0-H_1)^2}.                 \tag{1}
\]
For any closed family containing these same marked disks at its two endpoints, (1) is a material lower bound; it is not an upper bound for that closed family.

## All rigid registrations and all disk points

The eight axis marks have centroid zero at both times. After removing the spatial quarter-turn, their cross covariance, divided by eight, is
\(\operatorname{diag}(H_0H_1,xy/2,xy/2)\).
Both squared mean norms are
\((H_0^2+H_1^2+x^2+y^2)/2\).
The orthogonal Procrustes trace bound, including reflections, therefore gives mean squared registration error at least L^2. Translations add their squared norm. Hence every registration has a mark with error at least L. The axial quarter-turn attains L at all eight.

It remains to bound every other point with this same registration. At fixed rho the horizontal squared difference is its axis value times
\(\cos^6q+\sin^6q\le1\).
The axial difference is the difference of two positive 3/2 powers with arguments A0+B0 cos(2q) and A0-B0 cos(2q). Its absolute value increases with |cos(2q)| and is also largest at the axes.

The total axis difference is strictly increasing with rho. Here is an algebraic proof, avoiding a false separate monotonicity claim for the axial difference. Set t=rho^2,
\[
 A=\sqrt{1-(1+a^2)t},\ B=\sqrt{1-(1+a^{-2})t},\
 \Delta=a^2-a^{-2}.
\]
Then \(L(\rho)^2=(16\sigma^2/9)F(t)\), with
\[
 F(t)=\Delta^2t^3+(B^3-A^3)^2/c^2,\qquad
 F'(t)= {3(B-A)^2(A^2+B^2+3AB+A^2B^2)\over2-A^2-B^2}>0 .
\]
The derivative identity uses
\((1+a^2)+(1+a^{-2})=(1+a^2)(1+a^{-2})=c^2\).
Continuity handles t=0. Thus every point of both disks has error at most L under that quarter-turn, proving (1). Extra nonaxis or interior marks cannot strengthen this endpoint bound on these disks alone.

## A genuine cylindrical limit of independent inputs

Fix 0<u<1 and S>0, set R=u/a and sigma=Sa, and rescale the material coordinates by (v,w)=a z. On the fixed disk v^2+w^2<=u^2, the actual maps converge in every spatial derivative to
\[
 \left(H+{4S\over3}[(1-v^2)^{3/2}-1],\
 2S(v-2v^3/3),\ 2Sw\right).                                  \tag{2}
\]
Their exact metrics converge to \(4S^2(dv^2+dw^2)\). Formula (2) is a cylinder: its v tangent has length 2S and curvature \(1/[S\sqrt{1-v^2}]\); its other principal curvature is zero. All finite a disks still have strictly positive Gauss curvature. Their maximum principal curvature and exact motion tend to
\[
 C_{\rm cap}\longrightarrow {1\over S\sqrt{1-u^2}},\qquad
 L\longrightarrow {4S\over3}
 \sqrt{u^6+[1-(1-u^2)^{3/2}]^2}.
\]
Thus a large aspect ratio, coupled to these explicit radius and scale choices, does not force large physical curvature. This changes the physical input and metric; it is not numerical refinement of a fixed input.

## A finite input handed to the whole-surface construction

Take a=4,R=3/16,sigma=2048/741, so the intrinsic rim radius is exactly 1. Choose H by the exact equation H0=3/25. The formulas give
\[
 H\simeq.7657969715107833,\quad H_1\simeq.717670526767079,\quad
 x\simeq.635627530364373,\quad y\simeq1.022773279352227,
\]
\[
 L\simeq.712103847430559,\quad
 C_{\rm cap}={a\over\sigma(1-R^2)^2\sqrt{1-(1+a^2)R^2}}
 \simeq2.450956714591667 .
\]
These decimals are design diagnostics, not interval certificates. The exact symbolic formulas define the input. Its inward radial slope is -229/247. The independent a=6,R=1/8,sigma=256/63 choice gives L about.7247763440 and Ccap about2.346058237.

For the eight marks and two poles, a necessary diameter lower bound is the maximum of
\[
 2H,\ 2x,\ 2y,\
 \sqrt{4H_0^2+2x^2},\
 \sqrt{4H_1^2+2y^2},\
 \sqrt{(H_0+H_1)^2+(x+y)^2}.
\]
For the a=4 input this is about2.045546559. Material and cap-curvature requirements alone allow D at most min(5L,10/Ccap), about3.560519237. This is solely a necessary design window: no whole-body diameter upper bound, normal tube, shoulder or common whole g follows from it. In particular J is an order-four rotoreflection, so 2max|X| must not be used as a diameter lower bound.

The full pure formula/entry source is Git blob `8a3529f03b847cde3a477aa7caaf7a87b3deb020` (2253 bytes). Its declared 7x5 finite parameter grid and 70000-point algebra diagnostic returned completely; neither is a replacement for the proofs above. The spatial branch is using the stated finite a=4 cap with actual spatial waist and both physical two-jets. Every failed original shoulder budget remains separate.

## Reciprocal caps with different actual pole heights

The same cap formula also covers a genuine axial stroke. Compare a>1 with1/a at the same material q, allowing actual pole heights H,H'. Their common axial rim mean zbar is unchanged under a↦1/a. Put u=H+zbar,u'=H'+zbar,d=(z0-z1)/2<0, and assume u,u'>|d|. The lower cap remains the prescribed J-copy. For these complete two-cap material domains the exact full-Euclidean minimax is

Lstroke=sqrt((x-y)^2+(|H-H'|+z1-z0)^2),

provided R² <= (A+B)/(A²+AB+B²), A=1+a²,B=1+a^-2.

For the lower bound, group the two top axis marks with their two lower J-copies. Each four-point group has zero centroid, cross-covariance diag((u±d)(u'∓d),xy/2,xy/2), and squared RMS residual (x-y)^2+(u-u'±2d)^2. The two axial factors are positive by hypothesis, so all O(3) registrations, including reflections, obey this bound. Choose the group giving |u-u'|+2|d|. Translation is eliminated by its zero centroid.

For the matching upper bound use one identity registration after the fixed transverse axes have been aligned. At each rho the horizontal discrepancy is at most D(rho)=(4sigma/3)(a²-a^-2)rho³, with equality at either axis. The axial discrepancy is at most |H-H'|+M(rho), where M(rho)=4sigma[(1-B rho²)^(3/2)-(1-A rho²)^(3/2)]/(3(a+1/a)). Both axis choices occur, so signs can match the constant height stroke. D increases. M' is nonnegative whenever A sqrt(1-A rho²)>=B sqrt(1-B rho²), which is exactly rho²<=(A+B)/(A²+AB+B²). Thus the whole-disk maximum is the stated rim value. The four-point RMS bound proves exact minimax, not just a marked lower bound.

This proposition concerns the two cap domains only. It allows their true heights to vary instead of assuming a common pole height. It supplies no intervening shoulder, common whole metric, whole diameter, tube or image-change proof. In particular only the actual initial diameter D0 enters the task's normalized displacement and all-time reach requirement; a later body's larger diameter is not by itself a failure.

The exact R3/16,sigma2048/741,stroke2/5 input with a=2 gives Lstroke in[.681076143048167619188729418100,.681076143048167619188729418115] and Ccap in[.856215391337526999058003033580,.856215391337526999058003033584]. All9 combinations a=2,5/2,3 and stroke3/10,2/5,1/2 satisfy the monotonicity condition; their complete directed-integer source is Git blob4cef0fabc600cacdbb39ed1e0f0101034117bf35. These scalar cap bounds do not certify any complete connecting body.
