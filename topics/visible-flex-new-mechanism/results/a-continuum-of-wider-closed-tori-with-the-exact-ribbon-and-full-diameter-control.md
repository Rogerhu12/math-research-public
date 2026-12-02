# A continuous range of wider closed tori containing the exact ribbon

Let \(i=3/200\), \(w_0=3/50\), \(w_1=11/100\), \(Z_0=1/50\), and \(Z=9/200\). Fix the previously certified genuine curve, frame, corrected centers and weights, and analytic entropy potential \(V=S_\tau\) at \(\tau=10^{-8}\). Write
\[
P(s,u)=\gamma(s)+uB(s),\quad X(s,u,z)=P(s,u)+zN(s),\qquad
n(s,u)=\frac{N(s)+uT(s)}{\sqrt{1+u^2}}.
\]
The material coordinate \(s\) is arclength on the actual closed core. All bounds below are uniform in \(s\).

**Claim.** For each \(w_0\le w\le w_1\), choose any \(C^2\) cutoff \(0\le\chi(s,u)\le1\) equal to one for \(|u|\le i\) and zero for \(|u|\ge w\). The analytic torus admits a closed embedded \(C^2\) replacement which equals the genuine marked ribbon on \(|u|\le i\), with its shoulders ending at \(|u|=w\). Its full diameter satisfies
\[
D\le 9651569049619/4398046511104.
\]
The previously proved genuine protected two-time placement, after optimizing all of \(O(3)\) and translations, has material displacement divided by this bound strictly greater than \(0.30007409\). This ratio applies if a closed common-metric motion extends that placement. The static replacements have their own induced metrics. Their post-replacement reach and such a motion remain open.

### A uniform domain for the normal coordinates

The true local report gives \(|\gamma''|\le4\). For cyclic arclength separation \(h\ge1/4\) it gives center distance at least \(35570903394318786901/147573952589676412928>0.241\). The whole rectangle of normal offsets obeys \(|uB+zN|\le p=\sqrt{w_1^2+Z^2}<0.119\). Thus two parameter points over these remote centers have distinct images. For \(0<h\le1/4\) orient the arc from \(s\) to \(s+h\). As \(T(s+t)\cdot T(s)=1-|T(s+t)-T(s)|^2/2\), the forward chord has \(T(s)\) component at least \(h(1-16h^2/6)\). If two fibers met, the absolute value of this component would be at most \(4ph\). Indeed the offset at \(s\) is perpendicular to \(T(s)\), and the offset at \(s+h\) has dot product with \(T(s)\) equal to its dot product with \(T(s)-T(s+h)\). The strict inequality \(1-16(1/4)^2/6>4p\) excludes this case. Each center's own two-dimensional fiber has basis \(B,N\). Finally the absolute Jacobian is \(1-\kappa(s)z\ge1-4Z>0\). Thus all the material columns form one embedded \(C^2\) tube.

### Transfer from the already verified protected labels

Write \(S\) for the corrected finite potential. Both \(S\) and \(V\) have globally 2-Lipschitz gradients. The local certificate gives \(|S(P(s,v))|\le E_i\), \(|\nabla S(P(s,v))-2r n(s,v)|\le G_i\) for \(|v|\le i\), and \(\nabla S(X(s,v,z_0))\cdot N(s)\ge m_i\) for these same labels and \(|z_0|\le Z_0\). Entropy smoothing gives \(|S-V|\le\delta=7/10^8\) and \(|\nabla S-\nabla V|\le\epsilon\le822799161/1099511627776\). The input rationals imply \(E_i+\delta<0.000164,\ G_i<0.031,\ m_i-\epsilon>0.487\).

Clamp \(u\) to \(v\in[-i,i]\) and clamp \(z\) to \(z_0\in[-Z_0,Z_0]\). Since the true ruling is straight, \(P(s,u)-P(s,v)=(u-v)B(s)\) and \(n(s,v)\cdot B(s)=0\). The Taylor bound for \(S\) gives
\[
 |V(P(s,u))|\le E_i+\delta+G_i d+d^2=:E_d,\qquad d=w-i.
\]
The two compared column points differ by the orthogonal sum \((u-v)B+(z-z_0)N\). The Lipschitz gradient bound and the protected lower estimate give throughout \(|u|\le w,\ |z|\le Z\)
\[
 \nabla V(X(s,u,z))\cdot N(s)\ \ge\
 m_i-\epsilon-2\sqrt{d^2+(Z-Z_0)^2}=:m_d.
\]
Using \(d\le19/200\) and \(Z-Z_0=1/40\), the square root is less than \(0.099\) by rational squaring. Hence \(E_d<0.012134\), \(m_d>0.289\), and \(m_dZ>0.013005>E_d\).

### A one-sided homotopy estimate for both ends of each column

The vertical cutoff costs no factor two in the sufficient graph test. More generally let \(E\) and \(m\) bound the baseline value and positive vertical derivative as above, with \(E<mZ\). Choose \(z_* \in (E/m,Z)\), and a cutoff \(0\le\eta(z)\le1\) that is one on \([-z_*,z_*]\) and zero near both ends of \([-Z,Z]\). On the coordinate tube put
\[
 G_t(X(s,u,z))=V(X(s,u,z))-t\eta(z)\chi(s,u)V(P(s,u)),
 \qquad 0\le t\le1.
\]
Extend \(G_t\) by \(V\) outside the tube. The cutoff has a \(C^2\) zero extension at either side of the material waist. For \(z\ge z_*\) one has
\[
 G_t=\big[V(X)-V(P)\big]+(1-t\eta\chi)V(P)
 \ \ge\ mz-E>0.
\]
For \(z\le-z_*\) the same identity gives \(G_t\le mz+E<0\). On \(|z|\le z_*\), its vertical derivative is exactly the vertical derivative of \(V\) and is at least \(m\). Every column therefore has one simple zero for each \(t\). It is the solution of \(V(X)=t\chi V(P)\) on the inner interval and lies between \(z=0\) and the old analytic root, including both endpoints. On \(|u|\le i\) the new root at \(t=1\) is exactly zero. The surfaces replace the original closed annulus by the corresponding single graph in a globally injective tube. The regular graphs agree to order two at the sides with the old analytic surface. Consequently each is a connected embedded \(C^2\) torus. The zero graphs and their first two derivatives depend continuously on \(t\) by the implicit-function theorem and its derivative formulae on a compact cylinder. One may use the common choice \(z_*=0.043\) for the entire range since \(0.012134/0.289<0.043<0.045\). If the longitudinal cutoff is a fixed \(C^2\) profile rescaled between \(i\) and \(w\), the graphs also depend continuously on \(w\) in \(C^2\).

### Full diameter

Every new point lies on a segment between its \(P(s,u)\) and a point of the original analytic surface. The diameter of a convex hull equals the diameter of its generators. The certified entropy diameter at every zero of \(V\) is at most \(9651569049619/4398046511104\). The original \(w_0\) diameter calculation, independent of the unsuccessful former graph screen at that width, bounds the diameter of the complete set of \(P(s,u)\) for \(|u|\le w_0\) by \(1.86\) and its maximum distance to the analytic surface by \(1.87\). For the second estimate the source bounds distances to the convex hull of the corrected site balls enlarged for the entropy error, which contains that surface. For \(w_0\le w\le w_1\) clamping to \([-w_0,w_0]\) moves each \(P\) by at most \(0.05\). The two bounds become \(1.96\) and \(1.92\), both strictly below the fixed entropy diameter upper bound. The existing marked encasement on the unchanged true \(|u|\le i\) then gives the stated ratio. The three diameter cases and the all-orthogonal material lower bound do not involve the derivatives of the chosen cutoff.

The genuine local report is the 036b25bb2157eba739bedc2d528cc5170d68a43de247a645a550f6e0838537ff return of [run 46964156517](https://github.com/Rogerhu12/math-research-public/actions/runs/46964156517). The analytic skin, gradient comparison, diameter cases and marked denominator are in the 8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8 return of [run 46969789619](https://github.com/Rogerhu12/math-research-public/actions/runs/46969789619). All comparisons use these existing directed outputs. No new fit or sampling enters this theorem.
