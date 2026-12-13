# An invisible stress moment with a uniform first-order unmarked displacement test

**Proved.** Fix one of the [closed Airy spheres with all stress harmonics](./R940-every-even-harmonic-of-the-rotational-bending-stress-on-one-closed-Airy-sphere.md), at a sufficiently small fixed nonzero amplitude $e$. Denote its immersion by $X$, metric by $g$, and material angular shifts by $T_\phi$. There is a smooth static tensor supported in two reflected positive bands,
$$
                   P=p(v)\cos(2\theta)\,dv^2 ,                          \tag{1}
$$
where $v$ is meridian arclength on the north or its reflected copy. It has zero pairing with the entire circle of rotational stresses. Nevertheless its phase translates are separated modulo **all** linearized material reparametrizations. This gives the following geometric implication.

Suppose a family on the fixed material sphere, in coordinates with the background independent of phase, has
$$
 \begin{aligned}
       G_\phi^\delta &= X+\delta U_\phi+o(\delta),\\
       2\operatorname{sym}(dX^T dU_\phi)&=T_{-\phi}^*P .
 \end{aligned}                                                          \tag{2}
$$
Use spatial $C^2$ with one continuous phase derivative for the expansion. The family is $\pi$-periodic in $\phi$ and has the following symmetries in the fixed frame of the background:
* The half turn of material angle is realized by the same ambient half turn throughout.
* The waist reflection is realized by the same plane reflection throughout.
* Material reflection $\theta\mapsto-\theta$ together with its corresponding ambient reflection sends phase $\phi$ to phase $-\phi$.

Then for the actual labeled maps
$$
                     F_t^\delta=G_{\pi t/2}^\delta\circ T_{\pi t/2}
$$
and all sufficiently small $|\delta|>0$, one has simultaneously for every $0\le s<t\le1$
$$
   \delta_{\rm E}(F_s^\delta,F_t^\delta)\ \ge c_0|\delta|(t-s),
   \qquad
   \delta_{\rm mat}(F_s^\delta,F_t^\delta)>.52|e|(t-s) .                 \tag{3}
$$
Here $c_0>0$ may depend on the fixed sphere and on the family. The same implications hold with any terms of higher order respecting these symmetries. There are full normal layers of radius $.53$ and $D_0<4.4$. The metric in the original labels is $g+\delta P+o(\delta)$ uniformly in time. The assertion proves a displacement test for (2). Solvability of its linear strain equations and control of the higher orders are separate questions.

## The choice and the absence of tangential compensation

Take two disjoint nonzero smooth bumps on a subband where $R'=dR/dv$ is nonzero, with both integrals against $L_2/R$ nonzero. This is possible by the all-mode proof. Take a nontrivial real linear combination $p$ annulling this one moment and reflect it to the south. Formula (1) of that proof gives the zero response for **every** phase. Its translates have the same property.

On the other hand no nonzero constant linear combination
$$
                   p(v)(A\cos 2\theta+B\sin 2\theta)\,dv^2
$$
is $\mathcal L_W g$ even on a slightly larger band containing the closed support in its interior, with $R'\ne0$ there. For if $W=b\partial_v+c\partial_\theta$ the other two equations would give
$$
             c_\theta=-(R'/R)b,\qquad R^2 c_v=-b_\theta .
$$
In the second Fourier component one obtains
$$
         ((R'/R)b_2)'=-4b_2/R^2,\qquad
                       2 b_2'=p(v)(A,B)
$$
in real cosine and sine coefficients. On an exterior open interval $b_2$ is constant. To exclude a nonzero constant there it suffices that
$$
                      R R''-(R')^2\ne-4
$$
somewhere in that interval. Indeed equality on an interval would give a smooth ordinary differential equation for $R$ and hence a smooth profile there, excluded by the radial choice of the all-mode proof. Thus $b_2=0$ on that exterior interval and then everywhere by the homogeneous first equation. This contradicts the prescribed nonzero term. The argument works for $C^1$ fields by taking distribution derivatives in the displayed equations. It also shows why merely annulling the stress does not make this change a coordinate artifact.

## The full ambient stabilizer at zero

Any ambient stabilizer of $X(M)$ induces an intrinsic isometry, and preserves the unique minimum set of the intrinsic curvature, the waist, by the [closed sphere proof](./R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md). On that unit-speed circle the action must be $\theta\mapsto\pm\theta+b$. Its positive plane curvature is even, $\pi$-periodic, and has nonzero second mode. Comparing this mode forces $b=0\bmod\pi$. An intrinsic isometry preserving the waist carries its orthogonal unit geodesics into the corresponding ones, with a possible exchange of north and south. The meridians are precisely those geodesics, extending to either pole. In particular there are at most eight choices. For this use of geodesics the metric is smooth enough on the open pieces for uniqueness, and through the profile junctions one can equally use minimal distance to the waist: it is absolute meridian arclength and the minimizing curves off the poles are the unique meridians by $dv^2+R^2d\theta^2$.

All eight actions are accounted for by the symmetries in (2) at $\delta=0$. The vertical mirror and half turn follow also by integrating the symmetric fundamental forms, and the waist reflection is the one used to close the sphere. An ambient isometry is unique for an action on this image since the image spans affine three-space. In particular the stabilizer is finite. No nonzero ambient infinitesimal rigid field is tangent everywhere. If it were, the induced tangent field on the compact $C^2$ surface would have a flow, agreeing by uniqueness with the ambient rigid flow, contradicting finiteness.

## Quantitative separation of every pair

We use a local fact about Hausdorff distance. For a compact $C^2$ embedding and embeddings tending to it in $C^2$, the chord from one point to another sufficiently close one has normal component at the first bounded by a uniform constant times chord length squared. This is Taylor's formula in uniform local graph charts, with distant parameter pairs excluded by compactness. Consequently, if $B_j$ tend to this embedding and
$$
   A_j-B_j=\epsilon_j V_j,\qquad V_j\longrightarrow V\ \text{uniformly},
       \qquad d_H(A_j(M),B_j(M))=o(\epsilon_j)
$$
with $\epsilon_j\downarrow0$, then $V$ is tangent everywhere. Match each point of $A_j$ to a point of $B_j$ within the Hausdorff bound and use the chord estimate on $B_j$.

For a rigid motion $Q$ near the identity write $\|Q-1\|$ for the sum of the matrix distance and translation norm. Uniformly for our images tending to $X(M)$ there is a lower bound
$$
                 d_H(QB(M),B(M))\ge c_1\|Q-1\|
$$
for $Q$ sufficiently near the identity and $|\delta|$ small. Otherwise with $Q_j\to1$ and $\delta_j\to0$ the normalized differences of the affine maps have a subsequential limit a nonzero infinitesimal rigid field. The local fact would make it tangent to $X$, which was excluded.

If the first bound of (3) fails for arbitrarily small parameters with constants tending to zero, choose a sequence of aligned pairs realizing
$$
      d_H(Q_j G_{\phi_j}^{\delta_j}(M),G_{\psi_j}^{\delta_j}(M))
                      =o(|\delta_j|\,|\phi_j-\psi_j|)
$$
for distinct phases in $[0,\pi/2]$. Translations are bounded, so pass to a subsequence with $Q_j$ tending to an ambient stabilizer of $X(M)$. Absorb that stabilizer using the prescribed symmetries, changing the first phase possibly to its negative modulo $\pi$ and leaving $Q_j\to1$. Call the new first phase $\eta_j$ and choose its representative with $|d_j|=|\eta_j-\psi_j|\le\pi/2$. In either case $|d_j|\ge|\phi_j-\psi_j|$, because both $\phi_j+\psi_j$ and $\pi-\phi_j-\psi_j$ are at least the original absolute difference.

The uniform phase-derivative control in (2) gives $\|G_{\eta_j}^{\delta_j}-G_{\psi_j}^{\delta_j}\|_{C^2}=O(|\delta_j d_j|)$. By the triangle inequality and the local rigid bound, $\|Q_j-1\|=O(|\delta_j d_j|)$. Normalize by the signed $\delta_j d_j$ and pass to subsequences. The divided differences of $U$ converge in $C^2$, using the derivative if the phases coalesce. In the aligned map difference there is just the additional value of an infinitesimal rigid field at $X$. The chord fact, allowing the sign of the normalization, makes this sum tangent to $X$. Its metric variation, twice the symmetric contraction in (2), must therefore be a Lie derivative of $g$.

But the metric difference quotient from (2) has the two coefficients of (1) in the ratio vector
$$
 \frac{1}{d_j}\left(\cos(2\eta_j)-\cos(2\psi_j),
                    \sin(2\eta_j)-\sin(2\psi_j)\right).
$$
Its Euclidean norm is $2|\sin d_j|/|d_j|\ge4/\pi$. The additional rigid term contributes zero. This contradicts the band calculation and proves the uniform unmarked bound.

Finally the half-chord function of the background starting at $\theta$ is
$$
           1-\frac{e}{3\sqrt{8/5}}\cos(2\theta)+O(|e|^{3/2})
$$
also after one angular derivative of the remainder, by the waist tangent integration in the closed sphere proof. The sine coefficient vanishes by reflection. For two original phases maximize the absolute half-chord difference over the starting material label. The lower bound for the actual maps is
$$
  \frac{2|e|}{3\sqrt{8/5}}\sin\big(\pi(t-s)/2\big)
                 -C_3 |e|^{3/2}(t-s)-C_4|\delta|(t-s).
$$
This uses the $C^1$ angular and phase bounds of (2) and the nonvanishing of the chords. Alignment cannot decrease this bound by the reverse triangle inequality on the chosen pair. Use $\sin(\pi u/2)\ge u$ for $0\le u\le1$, first choosing $|e|$ sufficiently small and then $|\delta|$ sufficiently small at that fixed $e$. This proves the second bound in (3). The normal layers and diameter follow by the strict bounds at $\delta=0$ and $C^2$ openness of the smaller layer. Pullback by $T_{\pi t/2}$ cancels the phase in the first variation, giving the metric statement.
