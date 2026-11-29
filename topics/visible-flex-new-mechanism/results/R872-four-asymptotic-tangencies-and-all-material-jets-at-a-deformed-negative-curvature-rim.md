# R872. Four asymptotic tangencies on an entire negative-curvature disk and the material jets at a deformed joining circle

## 1. Four distinct material points, including on a nonsymmetric input

Let an oriented immersed closed disk have a regular $C^2$ position and strictly negative Gaussian curvature throughout, including the boundary. These assumptions give a continuous unit normal and a continuous indefinite second fundamental form $b$. The assertion below also applies to a smooth embedded material circle bounding a subdisk with these properties. All curves and degrees are in the material disk. The position of the curve in space can have self intersections without affecting this argument.

Fix a continuous oriented tangent frame over the whole subdisk. At each point the two null lines of $b$ are distinct. They vary continuously as an unordered pair. They can be labeled on the entire subdisk: the choices give a two-sheeted covering, locally trivial by the separation of the two roots, and the disk is simply connected. Alternatively, the orientation, a normal and the sign of $b(v,Jv)$ select a label for every null line, with $J$ the positive metric quarter-turn. These two signs are nonzero and opposite. Each resulting line map to $\mathbb{RP}^1$ extends from the circle over the subdisk. Its degree on the circle is zero. The oriented boundary tangent has degree $1$ in the extended frame when the curve is traversed positively. This follows in a parametrization of the oriented disk by the round disk, by taking the ordinary rotating tangent on the parameter circle. The derivative of the parametrization expresses it in the chosen frame by an orientation-preserving matrix extending to the interior; changing the frame this way contributes zero boundary degree.

Parameterize the projective line circle by a doubled direction angle. The relative line direction of the tangent against either null family then has degree $2$. A continuous real lift on one parametrizing interval winds through $4\pi$. Choose a starting point which is not at the target coincidence. The intermediate value theorem provides two distinct points in the open interval mapping to that coincidence. A constant map cannot have degree $2$. The two families supply disjoint sets of tangencies since their lines are distinct. Thus the circle has **at least four distinct material points** with $b(T,T)=0$, two for each family. If all coincidences are transverse, each family's signed count is $2$, without asserting there are exactly two. Intervals of contact or other nonisolated coincidences remain covered by the continuous degree argument; no derivative or signed multiplicity of an individual nontransverse contact is needed. For the reversed circle the degrees change sign. For an annulus alone the two line fields need not have zero boundary degree. Likewise allowing $K=0$ inside the spanning disk removes the separation argument.

## 2. A scalar constraint from the actual boundary normal data

Use a circular cut of an intrinsically rotational metric written $g=W(x)(dx^2+d\phi^2)$ with $W>0$ and $x$ increasing toward the new piece. Write $H$ for signed mean curvature in a common choice of normal. In the notation of R867 and R870 put
$$
 V=q-WH=A+iB=-b_{\phi\phi}-i b_{x\phi},\qquad \Lambda=-K W^2>0.
$$
The exact Gauss and Codazzi equations read
$$
 \Lambda=A^2+B^2+2WH A,\qquad
 A_x=B_\phi-W_xH,\qquad B_x=-A_\phi-2WH_\phi.                 \tag{1}
$$
They are understood classically in the open side. Strict negative curvature and the preceding disk hypothesis produce two boundary tangencies of each null-line family on this particular cut. There $A=0$ and $B=\pm\sqrt{\Lambda}$; the sign labels the two families because the transverse $x$ coordinate points in the same oriented direction all around the circle. In particular two marks have either sign. The values of $H$ and their material labels are read from the deformed disk.

Suppose $W,W_x$ extend continuously to the rim, $\Lambda$ has a one-sided derivative there and the fields $V,H$ are continuous up to it. At the mark in question require that the angular derivatives $V_\phi,H_\phi$ extend continuously on a one-sided neighborhood and agree with the ordinary derivatives of those boundary traces. These are genuine extra trace hypotheses on a $C^2$ position; a one-sided $C^3$ position with the stated metric regularity suffices. The last two identities in (1) then give finite one-sided derivatives of $V$ by radial integration. On the boundary $\Lambda_\phi=0$ gives $B_\phi=-WH A_\phi/B$ at a mark. At fixed marked $\phi$, the one-sided derivative of $HA$ is $H A_x$, even when a radial derivative of $H$ is unavailable there: $A=0$ on the rim, $A/x$ has the one-sided limit $A_x$ in a coordinate centered on the cut, and $H$ is continuous. Consequently
$$
 \boxed{\ \Lambda'=-2\bigl(B+W^2H^2/B\bigr)A_\phi
                 -4WB H_\phi-2WW_xH^2.\ }                         \tag{2}
$$
Only $B$ occurs in a denominator, and $|B|=\sqrt{\Lambda}>0$. Each mark must yield the same radial scalar. Given the actual disk position and its first and second derivatives, matching $W,W_x$, and the above angular regularity of the two sides, (2) forces the new one-sided $\Lambda'$ to equal that of the incident material. At an Enneper circle with $H=H_\phi=0$ this recovers the four-point test of R867. Formula (2) covers $H\ne0$ and does not use a fixed phase or reflection symmetry.

## 3. All orders at a nonminimal cut with separated tangencies

Take a $C^2$ common position at the seam, with the second forms and both rotational metrics smooth up to the cut separately. Compare their own conformal coordinates, both increasing outward and set equal to zero at the cut; keep the marked material angle and normal common. Require the actual values of $W,W'$ to match. For example a common $C^2$ position in one regular marked material coordinate, with the same positive radial clock values at the seam, supplies this first metric jet. Let the zeros of the common $A(0,\phi)$ have empty angular interior. For this assertion having a single zero suffices in addition to the empty-interior condition. The negative disk produces at least four.

All one-sided normal and scalar jets coincide:
$$
 [\partial_x^j V]=[\partial_x^j H]=[\partial_x^j\Lambda]=[\partial_x^jW]=0
 \qquad (j\ge0),                                                     \tag{3}
$$
where $[f]=f(0+,\phi)-f(0-,\phi)$ uses the indicated outward coordinates. At order zero the forms agree; Gauss fixes $\Lambda$. To see the induction put $u=W'/2W$. The intrinsic identities $W'=2uW$, $u'=\Lambda/W$ hold on both sides, with $u,W$ initially matched. If the jets of $\Lambda$ of orders less than $p$ agree, those of $u$ through order $p$ and of $W$ through order $p+1$ agree. If $V,H$ match through order $p-1$, the order $p-1$ radial derivative of Codazzi determines $\partial_x^p V$ identically on both sides, since all lower-order equalities are equalities of entire smooth angular functions. Subtracting the order $p$ Gauss equations leaves exactly
$$
 [\partial_x^p\Lambda]=2W(0) A(0,\phi)[\partial_x^p H].             \tag{4}
$$
A single marked zero makes the common radial left side vanish. On the dense complement of the zero set $[\partial_x^p H]=0$, with the same equality at each remaining point by continuity. This proves (3). If a whole angular arc is characteristic, (2) still holds where the stated first angular traces exist; (4) does not by itself determine the highest $H$ jet in the open arc. Global $C^3$ regularity of the glued position was never assumed.

## 4. Actual use at the R871 cut and in the next input

Take R871's actual small nonzero compactly supported change of the second form in the Enneper metric. Inside a circle in its region of construction the disk has $K<0$ everywhere. On any fixed such circle the unperturbed $-b_{\phi\phi}$ is a nonzero multiple of $\cos 2\phi$, with four simple zeros. The R871 smooth Cauchy estimates on the fixed compact disk permit the nonzero data amplitude to be chosen sufficiently small in $C^1$ for this trace. Indeed use four disjoint closed neighborhoods on which the derivative has a fixed sign and is bounded away from zero, and the positive minimum of the absolute value on the complementary compact set. A small $C^1$ change preserves these derivative signs, the values at the neighborhood endpoints, and the gap off the neighborhoods. Exactly four simple zeros remain. The construction therefore satisfies both hypotheses for (3). The four physical labels can move. The two real arcs on which R871 changes the second form need not contain a mark.

Let $r_c$ be the conformal-plane radius of this cut and reset the intrinsic $x$ coordinate there. On its incident side $\rho=r_c e^x$, $W=\rho^2(1+\rho^2)^2$ and $\Lambda=4\rho^4$, even though its second form has changed. Thus at each actual glancing mark (2) equals $16r_c^4$. The new material must satisfy $\partial_x^j\Lambda(0)=4^{j+1}r_c^4$ at every order under the one-sided smooth hypotheses. If the new $W$ is analytic at the cut and on a connected following interval, its Taylor data, or equivalently the positive initial-value system for $W,u$, force the same Enneper $W$ there. This still permits a flat nonanalytic departure, as in the collar constructed in R870. It imposes a concrete port condition on a real input carrying R871's deformed immersion: choose its metric continuation with those jets, transport the actual deformed second form and position, and retain all free matching conditions on the next outer ring. It does not give a solution on that next ring or a completed shell. Neither the R860 old terminal nor the R862 finite synchronized representations furnish the differentiability or the exact metric equality in this theorem merely by supplying sampled traces.

## 5. The first parabolic circle and a lower bound for a physical principal curvature

Suppose the spanning disk has $K<0$ in its interior and $K=0$ on its boundary circle $x=x_c$. Suppose the intrinsic one-sided derivative $K_x(x_c)>0$ exists from the disk side. Thus $W>0$ and $\Lambda_x=-W^2K_x<0$ at the boundary. In the near-boundary open disk take an ordinary solution of (1). Assume $W,W_x$ extend continuously, and that $V,H,V_\phi,H_\phi$ have continuous traces from that open collar with the angular derivatives equal to derivatives of the trace. By (1) these hypotheses provide a continuous one-sided $V_x$ from the disk. Only this bounded radial derivative and the indicated tangential data are used; they need a separate proof for a merely $C^2$ position. A one-sided $C^3$ immersion with the stated coefficient regularity suffices.

The second form has rank exactly one on the whole circle. Indeed, at a rank-zero point $V=H=0$. Along that fixed marked radius its bounded derivative gives $V=O(|x-x_c|)$, and continuity gives $H=o(1)$. Gauss in (1) would give $\Lambda=o(|x-x_c|)$, contrary to $K_x>0$. The single nonzero principal curvature is $2H$. The two null lines of the disk from §1 both approach the unique kernel line at every boundary point. To check continuity of each extended line, every subsequential limit is a null line of the limiting rank-one form and hence is its kernel. Compactness of $\mathbb{RP}^1$ supplies such subsequential limits. The kernel therefore has degree zero in an extended disk frame. The orthogonal line of nonzero curvature has degree zero as well. The polar orthonormal frame along the circle rotates once relative to an extended frame. Its azimuthal unit vector is the oriented normalized boundary tangent; the radial unit vector is its negative quarter-turn. Hence the angle $\alpha$ of the nonzero eigenline in the polar frame, taken modulo $\pi$, has degree $-2$. The eigenline is $C^1$ on the circle because it is the simple eigenspace of the $C^1$ boundary trace with its eigenvalue separated from zero.

At least one crossing $\alpha=0\pmod\pi$ has $\alpha_\phi\le0$. If all such preimages had positive derivative they would be isolated and finite on the compact circle, and their signed count would give positive degree. Tangencies and constant arcs, when present, may supply a zero derivative. At every such marked point the form along the circle has the representation
$$
 A=-2WH\sin^2\alpha,\qquad B=-2WH\sin\alpha\cos\alpha .
$$
Thus $A=B=0$ and $B_\phi=-2WH\alpha_\phi$ at the mark. From (1),
$$
 A_x=-2WH(\alpha_\phi+u),qquad
 -W^2K_x=2WH A_x,qquad u=W_x/(2W)=D_\ell .
$$
The second equality uses $A=0$ and continuity of $H$ as in §2, without taking $H_x$. We obtain
$$
 K_x=(2H)^2(\alpha_\phi+D_\ell).
$$
At the marked point with $\alpha_\phi\le0$, positivity of $K_x$ requires $D_\ell>0$ and
$$
 \max_{\text{parabolic circle}}|\kappa|^2\ \ge\ K_x/D_\ell
       =-D_{\ell\ell\ell}/D_\ell .                                     \tag{5}
$$
The last expression uses $K=-D_{\ell\ell}/D$, $\partial_x=D\partial_\ell$ and $D_{\ell\ell}=0$ at the turn. It uses the appropriate one-sided third radial metric derivative only. For a requested normal-tube radius $\tau$, the full surface would have to satisfy $-D_{\ell\ell\ell}\le D_\ell/\tau^2$ there. This can be checked or imposed directly when shaping the first inflection of the material radius: preserve the hard first two jets of $D$, locate its first actual outward zero of $D_{\ell\ell}$, and control the rate at which $D_{\ell\ell}$ decreases through zero relative to the positive $D_\ell$. For a monotone near-turn decrease by $a>0$ in an available arclength $w$, its average third derivative is $-a/w$; that average alone is insufficient and (5) uses the actual derivative at the turn. The bound targets a principal curvature of the surface. The curvature of one conveniently chosen meridian cannot substitute for it.

R871 and R874 provide negative-curvature subdisks, whose outward continuation would have to meet such a first circle if its metric crosses transversely and the angular traces above hold there. R874 constructs a $C^2$ position on an initial collar and does not grant these traces at a later transition. Neither (5) nor the preceding jet argument settles passage through a tangent zero $K_x=0$, a different topology of negative-curvature material, the absence of a true derivative trace, or the complementary closed-shell matching problem.
