# R1389 — Whole-angle Herglotz boundary spectra and a shared-pose obstruction

**Status: proved identities and necessary matching conditions.** Session Astra-larger-6b811939-20261207, 2026-12-07.

Let one true $C^2$ isometric immersion have the radial metric stated below, a planar geodesic mirror waist with its whole mixed second-form row zero, and a positive circular cut. For every material phase, the signed finite Herglotz integral of that shoulder equals a boundary expression using its actual position, frame and second form. Its full even angular spectrum is given explicitly. If a true positive cap closes the same shoulder, the cap and shoulder spectra agree on both physical overlap circles with the same pose. These are necessary conditions, not a replacement for spatial or tensorial matching.

The following proof is independent of the numerical examples. In particular it proves no positive lower bound on the matching error for an arbitrary new radial design. The exact equal-metric comparison and the origin in each displayed identity are essential.

## Boundary and phase identity

Let $s$ run from the planar mirror waist toward the pole, $g=ds^2+r(s)^2dq^2$, $U=F_s$, $T=F_q/r$, and $N=U\times T$ the inward unit normal. Write $(\ell,m,n)$ for the second form in this frame and normal. Let $\Delta f=f(q+\alpha)-f(q)$, $h=-(F-o)\cdot N$, and use the same point $o$ on the mirror plane for both phases. For a true isometric immersion of the shoulder up to $s=s_*$,
$$
 I(\alpha)=\int_0^{s_*}\!\int_0^{2\pi}(h+h_\alpha)
       [\Delta\ell\,\Delta n-(\Delta m)^2]r\,dq\,ds
 =r_*\int_0^{2\pi}[\Delta m\,\Delta((F-o)\cdot T)
                  -\Delta n\,\Delta((F-o)\cdot U)]\,dq .             \tag{1}
$$
Indeed identify the tangent spaces by the material isometry $(s,q)\mapsto(s,q+\alpha)$ and put $D=S_\alpha-S$ for the outward shape operators. Codazzi gives $\operatorname{div}(\operatorname{cof} D)=0$. For $u=\Delta(|F-o|^2/2)$ the identity $\nabla^2(|F-o|^2/2)=g+h\,II_{\rm out}$ gives $\operatorname{cof} D:\nabla^2u=(h+h_\alpha)\det D$. For symmetric two-by-two matrices of equal determinant, $\operatorname{cof}D:(h_\alpha S_\alpha-hS)=(h+h_\alpha)\det D$; this follows by expanding both determinants and using $\operatorname{cof}S_\alpha:S=\operatorname{cof}S:S_\alpha$. Integration by parts now proves (1). The outward conormal at the cut is $U$, and $m=0$, $U$ a constant mirror normal, at the waist. There the meridional derivative of $u$ vanishes. The argument applies piecewise with matching traces and extends to $C^2$ by distributional Codazzi and testing against the $C^1$ gradient. In a true reflected closed sphere with a remaining strictly positive cap, $I(\alpha)\ge0$ if the cap has $h>0$ for this origin. The cap contributes the opposite flux and its two definite shape operators of equal determinant have $\det D\le0$. Positivity of an anisotropically weighted support alone does not imply this particular sign.

Take the origin at the waist center, let hats denote the continuous complex Fourier coefficients with factor $1/(2\pi)$, and suppose the scalars in (1) are $\pi$-periodic. Fourier orthogonality gives
$$
 I(\alpha)=\sum_{j\ge1} b_j\sin^2(j\alpha),\qquad
 b_j=16\pi r_*\Re\{\overline{\widehat m_{2j}}\,\widehat{F\cdot T}_{2j}
                 -\overline{\widehat n_{2j}}\,\widehat{F\cdot U}_{2j}\}.     \tag{2}
$$
Absolute convergence follows by Cauchy–Schwarz on each product. If the weighted sum exists then $b_1+\sum_{j\ge2,\ b_j<0} j^2 b_j>0$ is a sufficient all-phase lower bound for $I(\alpha)/\sin^2\alpha$, by $|\sin(j\alpha)|\le j|\sin\alpha|$. In a finite Fourier interpolant the real Nyquist cosine splits equally between its positive and negative continuous frequencies. The code applies this rule to each scalar independently.

## One translation for the two cuts

For the computed northern disk $F=OX+z e_z$ with $O=\operatorname{diag}(1,1,-1)$, the shoulder-oriented cap frame is $U=-OU_{\rm cap}$, $T=OT_{\rm cap}$ and $N=ON_{\rm cap}$. Hence its physical $m=-m_{\rm cap}$ and $n=n_{\rm cap}$. On the shoulder, the actual transport of $T$ uses $m=V/R$, and $n=1/R$. The cap solver correctly inputs the opposite mixed component when read in its own pole-outward frame.

The computed cap spectrum has the affine form $b^{\rm cap}(z)=b^{\rm cap}(0)+z c$. Its slope is (2) with $F\cdot T,F\cdot U$ replaced by $T_z,U_z$. A genuine weld must have $d=zc$ simultaneously on both cuts, where $d=b^{\rm sh}-b^{\rm cap}(0)$ is stacked over all $j$ and the two cuts. Thus the least-squares diagnostic is $z_*=(c\cdot d)/(c\cdot c)$ and $\|d-z_*c\|_2$ when $c\ne0$. Equality of the two spectra on a true weld follows from the full matching geometry without a support assumption. Repeating the equality after translating the common origin by any axial amount also requires the two **origin slopes** to agree, independently of $z$. These scalar observations retain the whole original rim, Cauchy, position and frame obligations.


## Consequence for a genuine two-circle weld

The affine test applies to one common cap, one shoulder and two cuts in their shared positive metric, with all Fourier orders retained. A positive minimum least-squares residual would rule out every axial translation of that particular pair, while allowing another shape or radial metric. No such positive minimum for the exact current Cauchy solutions is asserted here: the available readers evaluate finite approximations.

The [numerical note](../notes/2026-12-07-full-angular-herglotz-flux.md) provides the literal current input, full source identities and actual returned values. Those computations locate a low-order discrepancy on the current designs; the proved identities explain which necessary matching equations the reported numbers measure. All-time embedding, reach, material amplitude, image change and fixed-metric refinement remain separate requirements.
