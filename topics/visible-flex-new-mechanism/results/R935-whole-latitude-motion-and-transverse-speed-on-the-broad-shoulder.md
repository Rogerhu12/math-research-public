# A finite whole-latitude correction on the fixed broad-shoulder material

The reference is the radius-.90 shoulder of R935. Its finite descriptor SHA-256 is `5c34bc481cb0e49d647619d1a2c44b82974a53a7c1f94f913509ceef1daa0f04`. Public run 46345534930, job 141606824643, retained eleven Cartesian steps. The final independent diagnostic gave relative principal values .1869578997 and 1.365418561 at material coordinates (.3626923077, 5.0307936412). At this point the three true coefficients were (9.627344729, -2.303583497, 1.070499141). The prescribed values were (19.25224684, 0, 1.017282042). The measured two-way image distance at the holdout was .9521533915 against a required .9554824879. Its largest sampled curvature times .03 times the reference diameter was .9718761219. These measurements motivate a physical correction directly to the transverse speed and shear.

Let X be the actual upper half in the material annulus. Use the constant world point $o=(11/40,0,7/10)$, a translation $d(u)$, and a proper rotation $R(u)$. Put $Y=o+d+R(X-o)$. Use periodic material angle $p$. For each u the entire latitude has exactly the same intrinsic arclength density, G=|X_p|². Its shape as a space curve is also preserved. The complete material traces are

$$
Y_u=d'+R'(X-o)+RX_u,\quad Y_p=RX_p,
$$
$$
Y_{uu}=d''+R''(X-o)+2R'X_u+RX_{uu},\quad
Y_{up}=R'X_p+RX_{up},\quad Y_{pp}=RX_{pp}.
$$

Take R=R_z R_y R_x in a fixed Cartesian basis. Each of the six scalar controls has the same clamped cubic radial spline basis, deleting three endpoint coefficients on either side. Its value and first two derivatives vanish at both ends. The entire prescribed hard collars, both fixed disks and all material seam jets therefore agree for the finite motion. For phase beta first evaluate the upper body at p+beta and then apply the original world rotation through minus beta. Reflect the result across z=0 to obtain the matching lower half and use the original stationary caps. This construction gives one closed family for each fixed finite coefficient array. Its actual metric still has to agree with the given material.

At zero incremental control let d be the infinitesimal translation and omega the infinitesimal rotation in world coordinates. Write $V=d'+\omega'\times(X-o)$. The terms involving omega times both tangents cancel in their scalar products. Thus $\delta E=2X_u\cdot V$, $\delta F=X_p\cdot V$, $\delta G=0$. For $W=X_u-(F/G)X_p$ and $S=|W|^2$ one obtains

$$
\delta\log S=2W\cdot V/S,\qquad \delta F=X_p\cdot V.
$$

With prescribed E=m², G=D² and zero mixed term, the desired finite velocity of an unrotated circle element has no tangential component and has length m. A signed trial velocity therefore removes (F/G)X_p, suppresses any excess |W|, and supplies either sign of the missing normal component sqrt(max(0,m²-|W|²)). It is the change in true Cartesian velocity that is fitted to d'+omega' cross (X-o), using both fitting grids with their quadrature weights. The pose fit also carries the variation of the actual phase-zero diameter and the barycentric closest triangles for the measured macroscopic witness. All full poses are scored on the original unscaled curvature and two signed ball inequalities, grip, displacement, identified weld and all three metric coefficients. The finite form has the term |R^T(d'+R'(X-o))|² in its radial coefficient. A linearized decrease alone does not give a finite improvement.

The executable first restores the eleven full coefficient arrays from the 6,598,895-byte original artifact and verifies its stored physical Gram at the recorded holdout point. A separate step can change both material coordinates by two strictly positive triangular maps, with all hard traces clamped. A third step changes all Cartesian spline coefficients of the surface. The fixed target stays in the original coordinates for all three steps. All physical criteria include the two stationary disks and both reflected halves. The third grid and its own phases are independent of the updates, and report the complete matrices and signed principal curvatures at the measured extrema. The accepted geometry, numerical tolerances and finite observations have their own records. No all-time isometry or continuous reach certificate follows from a finite run.
