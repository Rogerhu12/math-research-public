# The boundary Dirichlet form of a registered spatial annulus tests every rotational clock on that same position

Let a regular annular piece of a complete physical carrier have metric $I$ induced by its actual Cartesian position $X$. Both ends retain their physical material angle $u\bmod2\pi$. For smooth functions $f_0,f_1$ of this angle let
\[
  E_I(f_0,f_1)=\min_{v|_{\partial_i}=f_i}
                  \int_M |dv|^2_I\,dA_I .
\]
This is the quadratic form of the Dirichlet-to-Neumann operator, integrated using the induced boundary measure. Equivalently the response in the coordinate $u$ includes that measure in the conormal flux. The boundary data here may be arbitrary scalars. The [bound using the three Cartesian coordinates as boundary data](R934-dirichlet-energy-of-the-two-full-marked-boundaries.md) instead tests whether an extension of two frozen spatial traces fits a proposed metric. The [distribution of harmonic measure](R937-the-radial-area-distribution-of-harmonic-measure-on-a-fixed-annulus.md) additionally observes physical area in the interior.

## A necessary inequality uniform in the possible radial profiles

Suppose some registration preserving the specified two boundary labels, up to permitted constant phases, realizes
$(1-\epsilon)g\preceq I\preceq(1+\epsilon)g$, where $0\le\epsilon<1$ and $g$ is rotational. In conformal cylinder coordinates every such target on the annulus has the form
$g=P(z)^2(dz^2+d\alpha^2)$, $0\le z\le m$, where the terminal angle may have a constant offset $\beta$ from the initial one. For $g=\lambda^2ds^2+p^2(du+c\,ds)^2$ one has $m=\int\lambda/p\,ds$, $\beta=\int c\,ds$ up to the allowed end registrations. Let $D_{m,\beta}(f)$ be the flat cylinder minimum on the resulting two traces. Then for **all boundary data with one common $m,\beta$**,
\[
   k^{-1}D_{m,\beta}(f)\le E_I(f)\le kD_{m,\beta}(f),
   \qquad k=\sqrt{(1+\epsilon)/(1-\epsilon)}. \tag{1}
\]
Indeed the Dirichlet integrand has relative eigenvalues $\sqrt{\lambda_1/\lambda_2}$ and $\sqrt{\lambda_2/\lambda_1}$ in a $g$-orthonormal frame, where the two metric eigenvalues belong to $[1-\epsilon,1+\epsilon]$. The pointwise comparison holds for every field; taking the two boundary-value infima proves (1). Pullback of the same metric by any diffeomorphism fixing those traces preserves the left experiment exactly. The conformal factor $P$ cancels, even when the profiles are free.

Use the orthonormal sine/cosine basis of $du/(2\pi)$ and shift the terminal data to the common lifted conformal angle. With means $a_0,b_0$ and paired real coefficient vectors $a_j,b_j$,
\[
 \frac{D_{m,\beta}}{2\pi}=
   \frac{(a_0-b_0)^2}{m}
   +\sum_{j\ge1}\frac j2\Big[
   \tanh(jm/2)|a_j+b_j|^2+\coth(jm/2)|a_j-b_j|^2\Big].
\]
Separation of the harmonic equation in the cylinder gives this formula. Restricted to any finite trace space, (1) is two Loewner inequalities on the corresponding measured response matrix. In particular assign the two traces $\cos ju,\sin ju$ on one fixed rim and zero on the other. Every unit phase has the same cylinder energy, for every $m,\beta$. If $R$ is the ratio of the larger to the smaller eigenvalue of the actual two-dimensional response on this pair, every possible comparison satisfies
\[
                  \epsilon\ge\frac{R-1}{R+1}.                     \tag{2}
\]
This test also allows a constant rephasing at that rim, since it rotates the matrix by an orthogonal conjugation. A freely varying angular speed on the hard boundary changes the prescribed experiment. For a traced nonzero Fourier mode the response is strictly positive. For the constant trace prescribed at both ends the natural nullspace is quotiented out. Sufficiency for the complete spatial metric would additionally have to recover the conformal factor and the interior material area.

## Computable lower and upper energy bounds

Any periodic admissible scalar $v$ gives an upper bound by its energy. In an oriented periodic chart $(s,u)$ set $A=\sqrt{\det I}\, I^{-1}$, and use any stream $w=au+\widetilde w(s,u)$ with $\widetilde w$ periodic and with arbitrary real $a$. The flux vector $j=(w_u,-w_s)$ is periodic and divergence free. Completing the square and integrating by parts gives
\[
 E_I(f)\ \ge 2\int_0^{2\pi}(f_1w_u|_1-f_0w_u|_0)\,du-
 \int_M dw^\top A\,dw\,ds\,du .                                  \tag{3}
\]
Here $j^\top A^{-1}j=dw^\top A\,dw$ follows from $\det A=1$. The nonperiodic part of the stream carries net radial flux; its omission can weaken the lower test. At the minimizer the optimal flux is $A\nabla v$, which is divergence free and has just such a stream on the universal cover. Thus the dual is exact. In particular one proof of (2) uses a certified lower bound for one trace from (3) and an upper bound for its quarter-phase partner from a primal extension. Direction choices may be made first using floating point and then tested on the same frozen shape. For a finite implementation, integration error and the geometry of the actual material elements remain part of a rigorous statement. Replacing the domain by an unvalidated triangulation gives a numerical observation.

## A physical displacement direction from a boundary measurement

At a sufficiently smooth fixed immersed annulus let $v$ be the minimizer for one real boundary trace, kept fixed in the material coordinates. Differentiating the energy and using the zero-trace Euler equation eliminates the variation of $v$:
\[
 \dot E_I=\int_M\left[\tfrac12|\nabla v|_I^2 I^{-1}
                     -\nabla v\otimes\nabla v\right]:\dot I\,dA_I.
\]
For normal speed $a$ and sign convention $dN=dX\circ S$, $\dot I=2a\,II$, whence
\[
    \dot E_I=2\int_M a\,[H|\nabla v|^2-II(\nabla v,\nabla v)]\,dA_I,
    \qquad H=\tfrac12\operatorname{tr} S .                         \tag{4}
\]
The variation can be supported away from both hard collars. Taking differences of (4) for the actual leading and trailing phase eigenvectors directs a change of the spatial surface. In an umbilical region (4) vanishes, reflecting conformal invariance. A pure relabeling that fixes the hard traces has zero variation even if its pointwise Gram residual moves. Repeated response eigenvalues require directional Rayleigh tests on the full eigenspace. Any resulting finite shape still needs a positive immersion, the complete normal tube and the same material metric on all retained pieces.
