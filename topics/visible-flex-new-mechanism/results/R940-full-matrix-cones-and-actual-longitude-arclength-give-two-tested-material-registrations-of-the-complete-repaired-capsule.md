# Full matrix inequalities and actual longitude arclength on the repaired closed capsule

Both registrations below act on the same $\beta=.8$ [physically repaired capsule](R940-the-entire-physically-fitted-capsule-and-all-uniform-coefficient-reductions-have-both-motion-witnesses-on-the-same-terminal-image.md). Its material and image motions hold together at the endpoint for maps fixing the pole labels. The checks here concern the full first fundamental form.

## Two cone bounds at every point

For the moving positive definite Gram matrix $G$ and the initial form $H$ in the fixed material chart, write $M=H^{-1/2}(G+\delta G)H^{-1/2}$. A material update about the identity changes the later registration; fixing the initial registration is a choice of global material labels. The two constraints $vI\preceq M\preceq wI$ use complete positive semidefinite $2\times2$ matrices. An additional three-dimensional Lorentz constraint $(v+w,2,v-w)$ gives $vw\ge1$. Minimizing $w$ controls the strongest expansion and contraction of the linearized Gram matrix, including repeated eigenvalues. Every nonlinear trial recomputes world jets, spectra and moving source locations. The active inputs include both shoulders of the time-dependent physical transition, bracketed from either side in the actual source coordinates, together with the corresponding initial transitions.

Run 47848170258, job 146729454673, source 795d291207b99415fb1f0ff4249f1484874b19ba. Two full nonlinear steps were accepted. The unscaled matrix and reciprocal constraints had violations below $2.14\times10^{-10}$ in the predicted problems. On the independent 49-time material layout, the maximum absolute log eigenvalue fell from 1.54849720 to 1.53964356 and the relative Gram peak fell from 3.70439510 to 3.66292791. The log RMS changed from .29223957 to .29282052. The worst point lay at the terminal transition at normalized longitudinal coordinate .13920805 and angle fraction .51383071, with true source .13920664, .51333333. The subsequent direction increased the actual peak and was rejected. Artifact 16073126161, 19899203 bytes, SHA256 90e73971179e8d82d65a12f6df81e0fc8fe4f93112fcca7d719eccf5f2223ff1.

## A finite move using the length of each entire longitude

For the underlying circular tube the signed true arclength of a fixed longitude, measured from the midpoint, is
$$ l_t(q,u)=q+a_t(1-\cos u)\alpha_t(q). $$
Here $q=s-a_t\alpha_t$ on the tube; on each rounded cap $\alpha_t$ extends by a constant and $q$ advances by true cap meridian length. Thus
$$ L_t(u)=l_t(d/2,u)=d/2+\tfrac12a_tK_t(1-\cos u). $$
In particular, the longitudes on the outside of the bend lengthen appreciably compared to the inside longitude. This arclength identity is used to choose coordinates. All final world derivatives are evaluated after applying the stored physical field, including its displacement of the initial surface.

First make a smooth periodic angular map at fixed $q$ with output $u'$,
$$ u'=u+t h(q)(c_1\sin u+c_2\sin 2u), $$
where $0\le h\le1$ is constant near the midpoint and zero near both poles. The derivative in $u$ is at least $1-|c_1|-2|c_2|>0$. Then solve an increasing scalar equation for $q'$ at fixed $u'$:
$$
 l_t(q',u')=(1-\gamma)l_t(q,u')+
  \gamma\left[l_0(q,u')+(L_t(u')-L_0(u'))\,
       \Psi\!\left(\frac{l_0(q,u')}{L_0(u')}\right)\right].
$$
The odd function $\Psi$ is nondecreasing, equals $\pm1$ on neighborhoods of the two endpoints, and has bounded smooth derivatives there. Since $a_tK_t\ge a_0K_0$, $0\le\gamma\le1$, and every $l_q>0$, this equation has a unique positive-speed solution. On a full collar of either pole the correction is exactly the change in the cap's constant accumulated longitude offset, giving $q'=q$ and $u'=u$. Both pieces of the map therefore extend as actual diffeomorphisms on the closed sphere. This keeps the original pole charts and the complete image unchanged.

Run 47849220251, job 146733134729, source e705d69707a2c1d95180248bc62b5207f2d14b07. The selected parameters are $\gamma=.7$, endpoint margin .012, taper width .09, $c_1=-.18$, $c_2=.08$. On 49 phases, a separate 38 by 62 layout and two sets of independently recovered transition traces, the physical baseline peak was 3.66697709 and the new peak was 2.81492215. The maximum absolute log eigenvalue was 1.33892026 and the log RMS was .30174982. Finite differences of the actual positions and tangents gave maximum relative second-trace discrepancy $1.54\times10^{-7}$. These remain finite Gram measurements, well above the common-metric target. Artifact 16073122532, 27973292 bytes, SHA256 a9348735b35e28abe90b014729629ad1e87b1efdcc695e56d12d81056fc4b481.
