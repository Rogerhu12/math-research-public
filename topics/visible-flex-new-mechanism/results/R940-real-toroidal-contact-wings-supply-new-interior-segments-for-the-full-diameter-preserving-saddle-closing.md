# Real toroidal contact wings give 9,010 additional interior centers for the saddle closing

Use the original bounded core $\Omega$ with $O=(.08,-1.965,.525)$ and bounding ball $\overline B(M,1.92)$. Its exact diameter after offsetting by $R=.49$ is $4.82$. The target tube radius is $r=.482$. Write $B=2R=.98$. The constraint on $p\in\Omega$ is $\operatorname{dist}(b,[O,p])\geq B$ for every registered exterior hard center $b$. The initial saddle parameter in this calculation is $\mu=10$.

## Physical meridional contacts

Take the actual left azimuth $\phi_*=\phi_0-.003$ of the finite-width rounded piece. Use its horizontal frame $e_\rho,e_\phi$ and its common interior meridional center $A$. At this azimuth the exterior centers of the entire meridian are $b_\alpha=A+B n_\alpha$ with $n_\alpha=\sin\alpha\,e_\rho-\cos\alpha\,e_z$. For $-B<h<0$ set

$$
k=B-\sqrt{B^2-h^2},\qquad p=A+h e_\phi+k n_\theta .
$$

Then every meridian point obeys the exact identity

$$
|p-b_\alpha|^2=B^2+2Bk\,[1-\cos(\theta-\alpha)] .
$$

At $\alpha=\theta$ the exterior hard sphere touches the generated center. For an entire segment $[O,p]$, negativity of the azimuthal dot product at both endpoints makes its squared distance to a rotated meridian center smallest at the left endpoint of the azimuth interval. The same reduction applies to the ruled planar piece using its actual rotation origins. On the remaining planar side the projected quadratic minimum is either attained at its outer endpoint or covered by squaring the tangential projection on its line. The code checks the required signs before squaring and keeps the exact endpoint identity at tangency.

There are 1,024 interval enclosures for the actual whole meridian. If $(b_\alpha-p)\cdot(p-O)\geq0$ throughout a subinterval, the end $p$ minimizes squared distance along $[O,p]$. Otherwise an integer projection onto the entire segment controls its minimum, with both position errors included. A separate complete integer hierarchy tests 20,649 enclosing balls for the wide and narrow moving saddle components, the first spherical piece and the entire terminal arc. The bounding ball is convex and contains the other endpoint $O$, so its remaining check is at $p$.

Among 73,692 proposals admitted by the planar tests, these conditions certify **9,010 actual new centers and every segment from $O$ to each one**. Their sampled $|h|$ ranges from $.276$ to $.708$, and their meridional indices range from 65 to 184 out of 320 subintervals. These are extrema of the accepted finite set. The original hard-center and separator contribution supplies 6,870 further registered inputs, including 5,674 actual paired hard samples. The solver uses 291,909 distinct rounded, error-bounded segment samples grouped by error class.

## Effect on the complete exceptional region

Let $\Gamma_s=\{d_\Omega\geq R+s\}$ and $C_s=\{d_{\Gamma_s}\geq s\}$. The left-limit tests cover $.97199\leq R+s<.972$. If an actual new segment point is strictly closer to a level point than an exceptional candidate footprint cube, that cube cannot contain a nearest point. The comparison uses the squared-distance difference, including the uncertainties of both cubes and the rounded true center. If the new center puts an entire tested level cube strictly below the level, the cube is discharged directly. For the remaining footprints the previously registered normal-direction criterion is retained.

Native run 47960055652, trigger f110c80c502ab8580a4f23f4f33999aac4955658, starts with the 31,269 retained cubes of side $.003$. The six original sections all finish. Out of 693,548,630 candidate footprint occurrences tested at the visited cubes, the new witnesses remove 140,012,609. The unresolved cover consists of 57,766 cubes of side $.0015$, with section counts 9,791, 9,238, 9,870, 8,698, 10,342 and 9,827. Their total volume is $57766/(8\cdot31269)<.231$ of the input cover. These cubes still require the physical boundary-direction or opening test. The closed body's full $.482$ tube and the common metric of the moving free surface remain open.

The directed parameter generator has blob 113a03c4cbbdb05c92631de3e24acb64917920e3. The integer checks have blob ec070d16d0f50ba9d652b03891639034f7cd0c97. The physical-site archive is 16121649156, 241,955 bytes, SHA-256 b5073f048bcc6c104e614440ad5cb59d0b22915075466116d3c22fa4b908826a. The six remaining-region archives, in order, are 16121843956, 16123188541, 16123511125, 16123601895, 16123736440 and 16123313288.
