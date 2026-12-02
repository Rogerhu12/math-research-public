# One harmonic form detects a longitudinal isometric circle action on a closed torus

Let \(M\) be a smooth oriented torus with smooth metric \(g\). Fix an oriented primitive longitude \(c\) and a transverse class \(m\) with intersection \(c\cdot m=1\). There is a canonical circle flow in the class \(c\) that is conformal for \(g\). A single positive scalar function determines both whether the flow is isometric and its exact relative metric error at every phase. The construction takes place on the entire closed torus.

## Construction and proof

Let \(\beta\) be the unique \(g\)-harmonic one-form with periods \(\int_c\beta=0\), \(\int_m\beta=2\pi\). Set
\[
 \lambda=|\beta|_g^2,\qquad \alpha=-*_g\beta .
\]
Then \(\lambda>0\) everywhere. To see this without presupposing a material coordinate system, solve \(\Delta_g u=K_g\), using \(\Delta_g=\operatorname{div}_g\nabla\). Gauss–Bonnet on the torus gives the zero-mean right-hand side. The conformal curvature formula makes \(e^{2u}g\) flat. The Hodge star on one-forms is unchanged by a conformal rescaling in dimension two, so \(\beta\) is still closed and co-closed. The integrated Bochner formula for this flat metric makes \(\beta\) parallel. Its nonzero transverse period excludes the zero form. The Poisson solve for \(u\) is used only in this proof.

The two one-forms \(\alpha,\beta\) are closed, positively oriented, and linearly independent everywhere. Consequently
\[
 \widehat g=\alpha\otimes\alpha+\beta\otimes\beta=\lambda\,g
\]
is a flat metric. On the universal cover its Euclidean coordinates are primitives \(X=\int\alpha\), \(Y=\int\beta\). Alternatively its period construction is global directly: write \(P=\int_c\alpha\), \(A=\int_m\alpha\). The periods generate \(\Lambda=\mathbb Z(P,0)+\mathbb Z(A,2\pi)\), with \(P>0\) since \(\int_M\alpha\wedge\beta=2\pi P>0\). Integration gives a local diffeomorphism \(M\to\mathbb R^2/\Lambda\). It is a covering by compactness, and the stated periods map the two generators of \(\pi_1(M)\) to a lattice basis, so its degree is one.

Let \(W\) be the vector field defined by \(\alpha(W)=1\), \(\beta(W)=0\), or equivalently \(\iota_W dA_{\widehat g}=\beta\). Its flow translates \((X,Y)\) by \((\tau,0)\). It has the same primitive period \(P\) on every orbit. Denote the period-\(2\pi\) angular version by \(\Phi_t\), which translates by \(Pt/(2\pi)\). Since each \(\Phi_t\) preserves \(\widehat g\),
\[
 \Phi_t^*g(p)=\frac{\lambda(p)}{\lambda(\Phi_t p)}g(p).
\]
For the relative operator norm with reference \(g(p)\), the error at \(p,t\) is exactly \(\left|\lambda(p)/\lambda(\Phi_t p)-1\right|\). Taking all points and all phases gives
\[
 \max_{\text{leaves }C=\{Y=\mathrm{constant}\}}
 \left(\frac{\max_C\lambda}{\min_C\lambda}-1\right).
\]
Thus \(\Phi_t\) is isometric at all phases exactly when \(d\lambda\wedge\beta=0\).

Conversely, suppose \(g\) admits an effective isometric circle action in the prescribed primitive class. Every element is isotopic to the identity, so it preserves the periods of \(\beta\). By harmonic uniqueness it preserves \(\beta\), \(\lambda\), and \(\widehat g\). A connected group of Euclidean torus isometries acts by translations: on the universal cover the orthogonal factor preserves the lattice and is constant along a connected family. The translation vector lies in \(\ker\beta\) since its longitudinal orbit has \(\beta\)-period zero. The circle is therefore the one constructed above, after a choice of orientation and normalization. This proves necessity as well as sufficiency.

## Consequences for the prescribed ribbon

If the torus contains the actual open binormal ribbon \(du^2+(1+\tau^2u^2)ds^2\), its Gaussian curvature \(-\tau^2/(1+\tau^2u^2)^2\) has nonzero \(u\)-derivative for \(u\ne0\). Any genuinely isometric circle flow preserves \(K\), hence its generator on each such subannulus is \(f(s,u)\partial_s\). The \(ss\) and \(su\) components of the Killing equation give \(f_s=f_u=0\), and continuity yields the same constant across the center. The primitive-period and orientation conventions then identify the actual flow with the given material translation on the ribbon. In particular its quarter-phase chord certificate applies when the criterion vanishes exactly.

For an approximate carrier the conformal flow can cross the original \(u\)-levels. Both the displacement of material points and the metric error must then be evaluated on the reconstructed \(\Phi_t\). A same-image flow alone has zero unmarked endpoint discrepancy. The noncongruent-family construction from a long straight rail has its own geometric hypotheses.

## Coordinate computation

Take any angular chart \((\theta,v)\) of period \(2\pi\) in both generators and metric coefficients \(E,F,G\). Write \(\beta=dv+df\) and solve the one scalar periodic linear problem
\[
 \partial_i\!\left(\sqrt{EG-F^2}\,g^{ij}(\partial_jv+\partial_j f)\right)=0,\qquad \int f\,d\theta\,dv=0 .
\]
Having obtained \(\beta\), both \(\alpha\) and \(\lambda\) follow by linear algebra. Write
\(\alpha=(P/(2\pi))\,d\theta+(A/(2\pi))\,dv+dh\).
A rectangular flat *coordinate chart* with periods \(2\pi\) is
\[
 \Theta=\theta+\frac{2\pi}{P}\left(h-\frac{A}{2\pi} f\right),\qquad V=v+f.
\]
The flat metric in these coordinates may have a constant cross term. The flow is exactly \((\Theta,V)\mapsto(\Theta+t,V)\); inverting this coordinate map recovers physical material trajectories in the original parameterization. The positive chart Jacobian is \((2\pi/P)\lambda\sqrt{EG-F^2}\). In numerical use the harmonic equation residual, periods, numerical nonvanishing of \(\beta\), chart inversion error, and refinement of the leafwise extrema are independent checks. This criterion makes no existence claim about a thick torus with the requested amplitude.

For background on integration of a holomorphic differential on a complex torus and the period lattice, see [A. I. Bobenko, *Introduction to Compact Riemann Surfaces*, Theorem 6.11](https://page.math.tu-berlin.de/~bobenko/Lehre/Skripte/RS.pdf).
