# R957. Four physical moments, an exact axial closure and the remaining closed-characteristic equation on the GQRZ common metric

This result concerns an actual nonruled initial surface and its isometric partner. We construct a smooth path of embedded closed surfaces between them, on precisely their original material labels. The two endpoint embeddings have exactly the same full metric. Every intermediate embedding has exactly the same radial metric as the initial one, equal to all orders on two open edge collars. The two other metric errors along the path are uniformly of order \(\epsilon^2\). We find the full necessary and sufficient equation for removing those second-order errors, including all angular periods. We also give the corresponding nonlinear identity on the real common metric. The construction does not claim that the remaining functional equation is solved at every phase or that the prescribed normalized movement and thickness are reached.

## Choice of the initial surface

We use the ruled band and one of its smooth closed extensions from M. Ghomi, H. Qiu, M. Raffaelli and Y. Zhang, *Nonrigidity of smooth tight surfaces*, arXiv:2611.17269v1, §§2–4. That work proves the existence of the closed smooth extensions, the infinitesimal fields below and the two common-metric embeddings \(X\pm\epsilon Y\). Its Theorem 1.1 and its own discussion distinguish an uncountable collection from a continuous isometric family. We use one closed extension, with one active band and all of its complement fixed. [Authors' full paper](https://borowiecki.dev/pdf/2611.17269).

Concretely, fix one sufficiently large admissible integer \(q\) in its §§2.5–2.6. Their plane curve has radius \(1+\sin(q\theta)/q\) and polar angle \(\theta+2\sin(q\theta)/q\), lifted from height 1 by radial projection to a spherical curve \(B\). Fix the smooth positive speed \(v\) constructed in §2.5, satisfying their two closing conditions, and a fixed sufficiently small positive band width \(\delta\) as in §2.6. These choices are made once. No metric or constitutive function is fitted separately at different phases. The primary theorem supplies such inputs rather than numerical reach or an explicit admissible number for \(q\).

Use spherical arclength \(s\) of period \(L\), \(N=B'\), \(T=-B\times N\), \(T'=\kappa N,\ N'=-\kappa T-B\). Put \(r=\sqrt v,\ \alpha'=vT\), with full vector period zero. The band is
\[
 X(s,u)=\alpha(s)+uN(s),\qquad w=v-\kappa u,\qquad
 X_s=wT-uB,\quad X_u=N .
\]
The other closing condition gives a real periodic \(\omega\) with \(\omega'=\kappa'/(2r)\). Its constant is chosen as in §2.2. In a positive subband we use
\[
 \xi=r/u-\omega,\qquad h=\xi+\omega=r/u,\qquad
 \dot u:=\partial_s u|_{\xi}=\frac{u(v'-\kappa'u)}{2v}.
                                                               \tag{1}
\]
The circles \(\xi=\mathrm{const}\) used here are the actual closed transverse asymptotic curves of \(X\). They organize the inhomogeneous equations at the midpoint \(X\). We do not assume they are the asymptotic curves of the perturbed physical surface.

For a smooth real compactly supported profile \(\phi\) in a fixed positive compact \(\xi\)-interval, their Proposition 2.1 gives a true infinitesimal bending
\[
 Y_\phi=P T+QB,\qquad P=-\frac{\phi'}{2h},\qquad
 Q=\frac{r\phi}{h}-\frac r2\phi'+\frac{\kappa\phi'}{2h}.       \tag{2}
\]
Primes on profiles differentiate \(\xi\). Extend \(Y_\phi\) by zero on the rest of the true closed surface. In what follows the target is always the actual first fundamental form
\[
                  g_\epsilon=I_{X+\epsilon Y_{\phi_1}}
                       = I_X+\epsilon^2 I_{Y_{\phi_1}}.          \tag{3}
\]
It is also \(I_{X-\epsilon Y_{\phi_1}}\). All claims below concern the original two material directions; they do not identify different radial coordinates between phases.

## The radial energy of a full physical ruling has only four moments

For each station \(s\), integrate in actual \(du\) over the whole original ruling. Take \(T_h f=h f'-f\). In (2),
\[
 (P_u,Q_u)=\left(\frac{T_h\phi'}{2r},
     \frac12 T_h\big[(h-\kappa/r)\phi'-2\phi\big]\right).
\]
Here \(\partial_u=-h^2\partial_\xi/r\). For compact functions the polarization identity
\[
 \int h^{-2}(T_h f)(T_h g)\,d\xi=\int f'g'\,d\xi
\]
follows by integrating \(-(fg/h)'\). Another integration by parts, in the cross term of \(((h-\kappa/r)\phi''-\phi')^2\), gives the exact formula
\[
 Q_s(\phi):=\int |Y_{\phi,u}|^2\,du
   =\frac{M_0}{4r}+
     \frac r4\{M_2+2c M_1+c^2M_0+2N_1\},\qquad c=\omega-\kappa/r,
                                                               \tag{4}
\]
where \(M_j=\int \xi^j(\phi'')^2d\xi\) for \(j=0,1,2\), and \(N_1=\int(\phi')^2d\xi\). The calculation includes the variation of the real frame and ruling speed in \(s\) through its actual coefficients \(r,\omega,\kappa\). Every \(Q_s\) is strictly positive for any nonzero profile, uniformly in the periodic station on a fixed example.

By GQRZ Lemma 2.2 and Proposition 2.3, the flux against the surface normal is the integral of the profile against a continuous weight which does not vanish identically on any positive interval. Choose an interior interval on which that weight has one strict sign. Choose a nonnegative nonzero smooth compact bump, with support radius smaller than one third of a positive spacing \(d\). Place its identical translates about the three centers \(b+d\{-2,-1,3\}\) for \(\phi_1\), and about \(b+d\{-3,1,2\}\) for \(\phi_2\). Take \(b,d\) so that all six supports lie in that fixed sign interval. The squares in (4) add separately on the disjoint supports. The two lists have the same count, sum of centers, and sum of squared centers. Translation of each moment of order at most two therefore gives identical four moments for \(\phi_1,\phi_2\), even if the bump is not even. For
\[
          \phi_\theta=\cos\theta\,\phi_1+\sin\theta\,\phi_2,
                     \qquad 0\le\theta\le\pi ,
\]
all four moments, hence every \(Q_s\), are constant. These are different fields on the actual surface. No translation in the material labels is used in the actuation.

## The complete finite radial row and both endpoint collars

Set \(b_1=|Y_{\phi_1,u}|^2,\ b_\theta=|Y_{\phi_\theta,u}|^2\). Choose one fixed pair of actual \(u\)-endpoints \(u_-,u_+\) strictly containing all the supports over all stations and still interior to the band (allowing the ends of a slightly larger physical subband). For \(a\) near 1 define
\[
 J=\int_{u_-}^{u_+}\!
 \frac{b_1-a^2b_\theta}
              {1+\sqrt{1+\epsilon^2(b_1-a^2b_\theta)}}\,du .
\]
This is the actual axial displacement divided by \(\epsilon^2\). At \(\epsilon=0\), (4) gives \(J=(1-a^2)Q_s/2\) and \(J_a(1)=-Q_s<0\). The exact positive-radicand neighborhood and the nondegeneracy are uniform over the compact \((s,\theta)\) cylinder. The implicit function theorem and uniqueness on overlaps give one smooth positive periodic-in-\(s\) solution \(a(s,\theta,\epsilon)=1+O(\epsilon^2)\). The estimate holds with every fixed finite number of \(s,\theta\) derivatives. At \(\theta=0,\pi\), \(a=1\) exactly. Now put
\[
 c(s,u)=\int_{u_-}^{u}
 \frac{b_1-a^2b_\theta}{1+\sqrt{1+\epsilon^2(b_1-a^2b_\theta)}}\,du',
 \qquad F_\theta=X+\epsilon aY_{\phi_\theta}+\epsilon^2 cN .    \tag{5}
\]
The integrand uses the actual variables at \(u'\). Both \(c\) and the transverse field are identically zero on the two open collars, including all their jets. In particular the actual position and the two jets close in both directions, and the whole angular period is paid. Directly,
\[
 \partial_u F_\theta=\sqrt{1+\epsilon^2(b_1-a^2b_\theta)}\,N
                         +\epsilon aY_{\phi_\theta,u},\qquad
 |\partial_u F_\theta|^2=1+\epsilon^2b_1 .
\]
At the two endpoint phases the genuine maps are exactly \(X+\epsilon Y_{\phi_1}\) and \(X-\epsilon Y_{\phi_1}\). Uniform \(C^k\) closeness for fixed \(k\) gives a smooth family of embeddings for sufficiently small \(\epsilon\) by openness about the fixed compact embedding \(X\). It retains a common positive lower normal radius: use any radius strictly below the reference normal injectivity radius, compactness for separated parameters and the inverse function theorem for the nearby normal maps on a slightly larger tube. The two endpoint images have different enclosed volumes for all sufficiently small positive \(\epsilon\): their difference is \(2\epsilon\int\langle Y_{\phi_1},\nu\rangle dA+O(\epsilon^3)\), and the chosen three nonnegative translates have nonzero flux by the fixed-sign choice. The endpoint images are therefore incongruent under the full Euclidean group. Their quotient Hausdorff distance is positive: a realizing sequence with distance tending to zero has bounded translations and compact orthogonal parts and hence has a convergent subsequence to an actual congruence. The common exterior contains a fixed open grip. None of \(0.03D_0\), the required grip diameter or the required held displacement is deduced from these qualitative assertions. All three entries of \(I_{F_\theta}-g_\epsilon\) are \(O(\epsilon^2)\) uniformly, with the radial entry identically zero. Indeed \(Y_{\phi_\theta}\) is an infinitesimal bending of the same midpoint, the discrepancy \(\epsilon(a-1)Y_{\phi_\theta}\) is \(O(\epsilon^3)\) in every fixed norm, and \(c\) is uniformly bounded there. Decreasing \(\epsilon\) changes (3) and does not establish refinement to zero strain on a fixed nonzero input.

## A closed-characteristic right inverse including the missing period

Write \({\cal L}Z=dX^{T}dZ+dZ^{T}dX\), and let \(D\) be a smooth periodic symmetric tensor of compact support in an interior positive \(\xi\)-window. The following solves the inhomogeneous Cartesian equation \({\cal L}Z=D\), with support in an interior window containing that support. Coordinates on \(D\) are the original \(s,u\), with \(\partial_s\) at fixed \(u\) unless a dot is written. There are two exact conditions:
\[
  \int D_{uu}(s,u)\,du=0\quad\text{for every }s, \qquad
                     {\cal G}[D](\xi)=0\quad\text{for every }\xi .
                                                               \tag{6}
\]
Here \(C=\tfrac12\int_{u_-}^u D_{uu}(s,z)\,dz\), which vanishes on both sides of the moving window under the first condition, and
\[
 {\cal G}[D](\xi)=\int_0^L
 \left[\frac{D_{ss}}2+(\kappa w-u)C+
                 \dot u(D_{su}-C_s)\right]_{u=u(s,\xi)}
                                      \frac{ds}{u(s,\xi)^2}.     \tag{7}
\]
A larger positive window can be used to include plateaus of \(C\) spanning gaps between disjoint supports. For each \(s\), \(\xi\) is strictly decreasing in \(u>0\); if the forcing is supported between two fixed characteristic circles then the vanishing total integral ensures the same two-sided support for \(C\).

Indeed, with \(Z=P T+C N+Q B\) the radial row is \(2C_u=D_{uu}\). The other rows are exactly
\[
 wP_u-uQ_u+\kappa P+Q=D_{su}-C_s,\qquad
 wP_s-uQ_s=D_{ss}/2+(\kappa w-u)C .
\]
Put \(d=wP-uQ,\ m=\kappa P+Q\). Then \(2m=D_{su}-C_s-d_u\), \(P=(d+um)/v,\ Q=m-\kappa P\). Differentiating \(d\) at fixed \(u\) and using \(w_s=v'-\kappa'u\) gives
\[
 \dot d-\frac{v'-\kappa'u}{v}d
   =D_{ss}/2+(\kappa w-u)C+\dot u(D_{su}-C_s).
\]
The integrating factor is exactly \(u^{-2}\), by (1). Thus the right side of (7) is the full change of \(d/u^2\) on a closed characteristic. This proves necessity. Conversely take
\[
 d(s,u(s,\xi))=u(s,\xi)^2
 \int_0^s\left[\frac{D_{ss}}2+(\kappa w-u)C+
          \dot u(D_{su}-C_s)\right]_{u=u(\sigma,\xi)}
                                    \frac{d\sigma}{u(\sigma,\xi)^2},
                                                               \tag{8}
\]
where every coefficient in the integrand is evaluated at \(\sigma\). Under (6) it is periodic with all jets, and recovers \(P,Q\) by the formulas just given. All the reconstructed fields vanish outside the selected characteristic window. This is one linear right inverse \(\mathcal R\) on that exact range. The general solution adds \(d=u^2 k(\xi)\); substitution in \(m,P,Q\) gives exactly \(Y_{-k}\) in (2). In particular there are no hidden frame- or position-period conditions, since \(Z\) is an explicit periodic Cartesian vector field. This statement is for two-sided clamped perturbations of the selected real band, not for any hypothetical perturbation moving the exterior.

The response is bounded with finite derivative loss on every fixed compact interior window. For example \(\|\mathcal R D\|_{C^k}\le C_k\|D\|_{C^{k+2}}\), with constants controlled by the fixed window, \(L,\min v,\min u,\min|\xi_u|\) and finitely many smooth coefficient norms. To see this, the primitive for \(C\) costs no derivative; the integral for \(d\) uses at most one in \(C_s\). One more \(u\)-derivative is used in \(m\). Changes between \((s,u)\) and \((s,\xi)\) are smooth with bounded jets on the compact window. This estimate does not furnish a nonlinear contraction on a fixed \(C^k\) ball.

## One scalar function for the entire second-order path

Set \(\Delta=I_{Y_{\phi_1}}-I_{Y_{\phi_2}}\). The true supports of these two fields and their jets are disjoint. Hence
\[
 I_{Y_{\phi_1}}-I_{Y_{\phi_\theta}}=\sin^2\theta\,\Delta .
\]
Equation (4) pays the radial condition in (6) at once for all \(s,\theta\). The necessary and sufficient remaining condition for a compactly supported periodic second-order correction at all phases is the single function
\[
                         {\cal G}[\Delta](\xi)=0.                \tag{9}
\]
In fact a family \(X+\epsilon Y_{\phi_\theta}+\epsilon^2 Z_\theta+
o_{C^1}(\epsilon^2)\) with \(o(\epsilon^2)\) Gram discrepancy in (3) requires \({\cal L}Z_\theta=\sin^2\theta\,\Delta\). Condition (9) is necessary already at \(\theta=\pi/2\). If it holds, take \(Z_\theta=\sin^2\theta\,\mathcal R\Delta\). These true embeddings retain both exact endpoint partners and have uniform \(O(\epsilon^3)\) error in all three rows. This second-order assertion is distinct from the finite, exactly radial formula (5).

Even without assuming (9) there is an explicit family concentrating the entire second-order discrepancy into a single longitudinal tensor. Let \(E_{uu}=E_{su}=0\) and
\[
            E_{ss}(s,u)=2u^2{\cal G}[\Delta](\xi(s,u))/L .
\]
It is smooth on the supported window and zero across the collars. Since \({\cal G}[E]={\cal G}[\Delta]\), take the closed physical family \(X+\epsilon Y_{\phi_\theta}+\epsilon^2\sin^2\theta\,\mathcal R(\Delta-E)\). Its Gram error relative to (3) is
\[
                    -\epsilon^2\sin^2\theta\,E+O(\epsilon^3)
\]
in every fixed finite norm. Both endpoint maps and the exterior are unchanged. For a correction leaving only a longitudinal residual \(E'_{ss}\) at \(\theta=\pi/2\), (7) also gives the sharp bound
\[
 \sup_s |E'_{ss}(s,u(s,\xi))/u(s,\xi)^2|
       \ \ge\ 2|{\cal G}[\Delta](\xi)|/L .
\]
The displayed \(E\) realizes equality at every \(\xi\). This is an optimal redistribution within that specified second-order class; it is not an estimate of the best three-row strain over arbitrary deformations.

For explicit evaluation and design, the remaining function contains fixed derivatives and one real primitive, and requires no choice of mode or numerical gauge. Integrating by parts once around each closed characteristic rewrites (7) as
\[
 {\cal G}[\Delta](\xi)=
     \int_0^L\frac{|\dot Y_{\phi_1}|^2-|\dot Y_{\phi_2}|^2}{2u^2}\,ds
   + \int_0^L C(s,u(s,\xi))\,
      \left\{\kappa h^2-\frac{(1+\kappa^2)h}{r}
                          -\partial_s^2|_\xi(h/r)\right\} ds .     \tag{10}
\]
Indeed \(C_s=\dot C-\dot u C_u\) and \(2C_u=\Delta_{uu}\), which supply the full square in the first integral. Since \(\dot u/u^2=-\partial_s|_\xi(1/u)\), integration of the remaining \(-\dot u\,\dot C/u^2\) gives the last term. The coefficient of \(C\) is an explicit polynomial of degree at most two in \(\xi\). The functions \(Y\) and \(\dot Y\) here are real three-dimensional vectors from (2), including the derivatives of \(T,B\). In particular (4) alone does not assert that (10) vanishes on the interior characteristics.

Finally, for any fixed nonzero \(\epsilon\), write \(F=X+\epsilon W\) without prescribing a perturbation expansion. Then the exact nonlinear problem on this clamped band is equivalent to
\[
 \begin{split}
 D(W)&=I_{Y_{\phi_1}}-I_W,\\
 \int D(W)_{uu}\,du&=0,\qquad {\cal G}[D(W)]=0,\\
 W&=Y_\phi+\epsilon\,\mathcal R D(W)
 \end{split}                                                       \tag{11}
\]
for an actual periodic compactly supported \(W\) and profile \(\phi\); the two range conditions precede application of the right inverse. This follows directly from \({\cal L}W=\epsilon D(W)\) and the complete kernel and range just proved. Conversely (11) implies all three Cartesian Gram equalities and both physical period conditions, without choosing a normal-field branch at a point of zero meridian curvature. The two discrete fields \(W=\pm Y_{\phi_1}\) solve (11) exactly. We have not proved that they lie on a path of solutions of (11). Formula (5) supplies the exactly radially closed path between them; (9) and (10) isolate its remaining second-order compatibility cost. Uniform control of the full nonlinear residual and the prescribed thickness and normalized amplitudes must still be established on a single nonzero metric.
