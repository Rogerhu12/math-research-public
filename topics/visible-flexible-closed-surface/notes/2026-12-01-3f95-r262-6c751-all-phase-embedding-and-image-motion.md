# The actual three-step R447 family consists entirely of embeddings

The coefficient field `6c751f8eb9be239372b9fbcdb15af6c74a0fac2b4f0509f8b5ca5459ded57a8b` defines an embedded torus at every phase. Its initial and final images have positive distance modulo all Euclidean isometries. The argument also covers all four changing marked disks. It uses the existing global derivative measurement from run 46607881990, job 142505202147, with log SHA-256 `8359e7fba3e033bd1a17a9ab8f88574d383152e5d8398fe233de27a08e0b7297`. The normal radius $0.367$ requires a separate curvature and offset check.

The actual field archive is `bdd15e2baa605206c9b9285f0998a571ae6bbe490cdd6821b4118987f5634e90`, the complete physical family is `56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e`, and its fixed induced initial form is `03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8`. The parent $Y_h$ is the R452 family `0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad`. See [the full field and initial diameter](2026-12-01-3f95-r262-actual-three-step-r447-diameter.md) and [the parent normal tube](../results/R452-fitted-four-step-waist-complete-normal-tube.md).

## A translation estimate using the actual derivative controls

Write $X_h=Y_h+F_h(q,\theta)$ using the global normalized meridian coordinate $q$ of period one and the material angle of period $2\pi$. At fixed $h$ the common azimuth shift and rotation in the Cartesian correction preserve absolute derivatives. Each time panel has certified upper bounds $5s$ on $|\partial_q F_h|$ and $u$ on $|\partial_\theta F_h|$. These are exactly the two control quantities in `3f95_r262_frozen_waist_all_phase_comparison.py::all_time_budget`. Its global old-metric operator budget $b$ majorizes $\sqrt{s^2+(u/.43)^2}/.999$ on each panel.

The original directed run returned $e=.0055417276443119$, $b_0=.1050559631330897$ and $p=.4493951883302094$. Its actual native angular consumer calculates $p$ by rounding up $2S(b+b_0)+b^2+b_0^2$, with $S$ itself rounded up from $\sqrt{1+e}$ and $b,b_0$ the literal decimal derivative bounds used by that calculation. At $b=.108$ the expression with the lower endpoint of $\sqrt{1+e}$ already exceeds $p$. Monotonicity gives $b<.108$.

Let $m_h$ be the integral mean of the Cartesian vector $F_h$ on these two coordinate circles. The average periodic distance from a fixed $q$ is $1/4$, and from a fixed angle it is $\pi/2$. Integrating along the two coordinate arcs and then applying Cauchy–Schwarz gives the uniform displacement bound
$$
  |F_h-m_h|\ \le\ 5s/4+\pi u/2
  \ \le\ .999\,b\,\sqrt{(5/4)^2+(.43\pi/2)^2}<.153308791671.
$$
The translated map $\widetilde X_h=X_h-m_h$ has exactly the same spatial derivatives as $X_h$. Its embedding and all intrinsic mark identifications transfer back to $X_h$.

The parent has smallest singular value at least $\sqrt{1-e}$ in the old metric. Along the straight homotopy from $Y_h$ to $\widetilde X_h$ the differential remains injective. For the corresponding oriented unit normals, $dY_h^\top n_X=-dF_h^\top n_X$ controls the length of the projection of $n_X$ into the parent tangent plane by $b/\sqrt{1-e}$. At the start the normals agree, and the same strict bound along the homotopy keeps their dot product positive. Hence
$$
 |n_X-n_Y|\le\nu=\sqrt{2(1-\sqrt{1-b^2/(1-e)})}<.108460105367 .
$$

## The angular projection of the closed torus

Set $A=69/80$ and $W(p)=(\rho-A)e_\rho+z e_z$. Denote the position bound above by $c$. If the parent point has cylindrical radius $\rho$ and the translated point is within $c$, its new radius is at least $\rho-c>0$. For arbitrary two horizontal vectors of radii $\rho,\rho'$ and angular separation $\gamma$, their squared distance is $(\rho-\rho')^2+2\rho\rho'(1-\cos\gamma)$. Applying the identical formula with the signed radii $\rho-A,\rho'-A$ proves
$$
 |W(\widetilde X_h)-W(Y_h)|\le cL(\rho),\qquad
 L(\rho)=\max\left(1,\sqrt{\frac{(A-\rho)_+(A-\rho+c)_+}{\rho(\rho-c)}}\right).
$$
The vertical difference enters the two squared distances with the same coefficient. When both radii exceed $A$ the ratio of angular coefficients is below one, and when they straddle $A$ it is nonpositive.

R452 gives $W(Y_h)\cdot n_Y>.37999085865$, $|Y_h|^2<3.399321721177$ and $\rho>.4304575$ on the complete family. On both active outer walls, both flat collars and all four actual disks, $\rho>.999>A$. Thus $L=1$ and $|W(Y_h)|^2=|Y_h|^2+A^2-2A\rho\le 3.399321721177+A^2-2A(.999)$. On either true inner wall the reflected surface of revolution has the same scalar $|W|=\sqrt{(\rho-A)^2+z^2}$. The directed reader subdivides $0\le v\le1$ into 1,024 closed intervals and uses the exact inner profile, including the piecewise splice, from `3f95_r262_r452_inner_native_six.cjs::inner`. On every piece it bounds
$$
 W(\widetilde X_h)\cdot n_X\ \ge\ W(Y_h)\cdot n_Y-cL(\rho)-\nu |W(Y_h)|.
$$
The resulting lower bounds exceed $0.05795937924$ on the exterior and collars, and $0.07962576013$ on the inner walls, at every phase.

The projection $(\arg(x+iy),\arg(\rho-A+iz))$ thus has nonzero surface Jacobian; its two ambient angle gradients have cross product $W/(\rho |W|^2)$. The straight homotopy of positions avoids the axis and generating circle because $c<.154$ while the parent distances exceed $.4304575$ and $.37999085865$, respectively. The degree is the parent's degree of absolute value one. A local diffeomorphism from the compact connected torus is a covering, so this degree makes the projection bijective and the original surface embedded. This argument applies at both phase endpoints and at all intermediate phases.

The directed four-mark and six-chord check in the same run identified four distinct curvature regularity exponents. Every endpoint chord change has strictly positive lower bound, the smallest exceeding $.00007187$. Any congruence of the two images would match each of these four marked points to the same distinguished point and preserve every one of those distances. Their compact isometry orbits have positive Hausdorff separation after minimizing translation and orthogonal alignment: a sequence of alignments approaching distance zero would have bounded translations and a convergent subsequence in $O(3)$. This gives $\delta_E>0$ for the actual field.

## Reproduction

Run `node scripts/3f95_r262_6c751_recentered_embedding.cjs` from the topic directory. The scalar consumer is at commit `71a6fe4215b8d27d299d4f63f89bc74f293e7533`. It checks the recorded positive quadratic, uses $\pi<22/7$, and executes all 1,024 closed inner radial boxes with $2^{-128}$ directed endpoint arithmetic. The respective outer and inner support lower numerators are `19722554755144731107833170433636828637` and `27095242125461373501875589728747963914` with denominator $2^{128}$. The real whole-diameter upper $3.6685086914405443$ remains the bound at the actual initial phase.
