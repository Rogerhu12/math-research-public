# R3158. An initial-metric Jacobi test and curvature reversal on the obstructing rays

**Necessary in the positive-area case of [R3202](R3202-singular-transverse-force.md).** Assume the additional arc exclusion in corrected R3154 or directly assume a positive-area family as there. Use the fixed physical initial metric $g$, the support hypothesis at double contacts and the nonzero peak $E<1$ of R3154. There must be a positive transverse measure family as there with the following properties, with a single sign $\sigma$ and frame $X$. Use $g$-arclength $s$ from the double contact to the repeated contact, length $L$, moving metric $h$, and
$$
 \lambda=1+\sigma E,\qquad a_0=\sqrt{1-\sigma E},\qquad R=\sqrt\lambda/a_0 .
$$
Write $a$ for the transverse stretch as in R3130. Each of these initial geodesics admits constants $p$ real, $q\ge0$ and a scalar solution
$$
 b''+K_g b=0,\quad b(0)=1,\quad b'(0)=p,\quad b>0\quad(0\le s<L).
$$
Put $Q=(1+ps)^2+q^2s^2$. Then
$$
 a^2 b^2=a_0^2 Q,\qquad \lambda K_h=-q^2/Q^2\quad (0<s<L).
 \tag{1}
$$
Moreover $K_g-\lambda K_h$ takes sign $\sigma$ somewhere on **every initial** subinterval and sign $-\sigma$ somewhere on **every terminal** subinterval. Its integral against $a b^2$ over the segment vanishes. In particular a constant sign of this difference on each candidate segment excludes the obstruction, even with open double patches.

**A test using only the initial surface, the geodesic and $E$.** At the other end necessarily
$$
 R^2 b(L)(b(L)-Lb'(L))=1+pL,\qquad
 q^2L^2=R^2 b(L)^2-(1+pL)^2.
 \tag{2}
$$
For the cosine and sine solutions $C,S$ of the same Jacobi equation with initial pairs $(1,0),(0,1)$ write $b=C+pS$. The first equation of (2) has degree at most two in $p$. Its discriminant, using $CS'-C'S=1$, is
$$
 L^2(R^2-1)^2+4R^2(S-LC)(S-LS')\ \ge0
$$
where all entries are evaluated at $L$. Even when this passes, require the second equation of (2), positivity and $Q/b^2$ strictly between $1$ and $R^2$ on the interior. For $b(L)=0$ require also $R^2 b'(L)^2=1/L^2$. With reach at least $r$ one may additionally impose $q/Q\le\sqrt\lambda/r$ by (1). These tests leave no unspecified moving curvature function along the ray.

## Jacobi fields on a measurable family

Work in the transverse section of R3154 and orient from the double to the repeated contact, restricting to one orientation and a smaller section if necessary. Use the $C^1$ simple eigenline, normalized to $g$-speed one, as the flow field $T$. On the selected trajectories it has $h$-speed $\sqrt\lambda$ and is geodesic in both metrics by R3114. Choose labels of density one in the selection at which the two endpoint times from the section are approximately continuous. This loses only a null set by measurability. On each compact interior time interval of a chosen trajectory there are distinct selected labels approaching it with the same interval interior. Follow the flow for nearby labels, whether selected or not. Everything below is local on such intervals. One can use overlapping charts and propagate the orientation from the section.

Call the time and transverse variables $s,z$ (time translated to start at zero on the chosen ray). For either metric $m$ use the oriented $C^1$ orthonormal frame $e_1=T/|T|_m,e_2$ and its connection form $\omega_m=\langle\nabla^m e_1,e_2\rangle_m$. Write $J$ for the $z$ derivative of the flow and $b_m=\langle J,e_2\rangle_m$, positive by choosing the transverse orientation.

On the chosen ray, $\omega_m(T)=0$ and the constant speed is $c=1$ or $\sqrt\lambda$. Torsion freeness and differentiation of the flow give $b_m'=c\omega_m(J)$. To differentiate once more without any third derivatives of the embeddings, integrate the curvature identity
$$
 d\omega_m=-K_m\,dA_m
$$
on the flow rectangle between the chosen ray and one of the approaching rays. This identity with boundary integrals holds at spatial $C^2$: in the inducing Euclidean space the form is $e_2\cdot de_1$ for the pushed-forward $C^1$ frame, and $de_2\cdot\wedge de_1$ gives the displayed determinant by the Gauss identity. Smooth approximation of the frame on the rectangle proves Stokes' formula. Both longitudinal boundary integrals vanish. Divide by the difference in $z$ and let it go to zero. For arbitrary interior $s_1<s_2$ this gives
$$
 \omega_m(J)(s_2)-\omega_m(J)(s_1)
 =-\int_{s_1}^{s_2} K_m c b_m\,ds .
$$
Consequently $b_m''+c^2 K_m b_m=0$. In particular both solutions extend with bounded derivatives through the two endpoints because their coefficients extend continuously. At zero $b_g$ stays positive since the eigenline is simple through the double contact and the local flow derivative is invertible. Normalize both by this common initial $b_g(0)$ and put $b=b_g$. The two perpendicular lines coincide on the selected ray by saturation, so $b_h=a b$.

The moving transverse length $b_h$ is also the length of the orthogonal projection of the world transverse derivative to the fixed plane perpendicular to the straight image direction. On the chosen ray this projected vector is affine in $s$. Indeed the nearby selected trajectories are affine in $s$ in world space and difference quotients along them converge to the transverse derivative on each compact interior interval. After normalization its squared length is precisely $a_0^2 Q$, since $a'(0)=0$ at the extremal transverse eigenvalue. The moving Jacobi equation now gives (1).

## Both ends

The transverse stretch is $C^1$ up to both ends by the relative trace minus $\lambda$ giving $a^2$. Its endpoint derivatives vanish by the two eigenvalue bounds. Thus
$$
 (b^2a')'=(K_g-\lambda K_h)a b^2,\qquad
 (b^2a')(0)=(b^2a')(L)=0 .
$$
On every initial and every terminal interval $a'$ has strict sign $\sigma$ somewhere since $a$ is strictly between its endpoint values in the interior. Integrating from the corresponding end proves the sign and cancellation tests. Finally evaluate $Q=(ab/a_0)^2$ and its derivative at $L$, subtracting $LQ'/2$ to obtain (2). If $b(L)=0$, then $q=0,p=-1/L$ and the extra equality follows by the one-sided slope. This does not yet exclude all such families on an invariant class of refinements.
