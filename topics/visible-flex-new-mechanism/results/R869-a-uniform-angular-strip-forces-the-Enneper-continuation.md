# R869. A uniform analytic strip in material angle forces the Enneper continuation

## 1. Hypotheses and the true two-sided equation

Use the full material annulus with conformal coordinate $x\in[0,B]$, azimuth $\phi$ of period $2\pi$, $g=W(x)(dx^2+d\phi^2)$, $W>0$, $W\in C^1$, and continuous intrinsic curvature $K$. As in R866 the two normal forms of an oriented immersion are encoded by its real mean curvature $H$ and $q=(II_{xx}-II_{\phi\phi})/2-iII_{x\phi}$. At its marked Enneper inner rim of radius $T$ they equal $H=0$ and $q=c e^{2i\phi}$, $c=2T^2>0$. Put $V=q-WH$ and $S=-KW^2$. The exact equations, including both real Codazzi equations, are
$$
 V_x=-iV_\phi-2iW H_\phi-W'H,\qquad S=|V|^2+2WH\Re V .                    \tag{1}
$$
Classical surface data continuous up to each rim suffice if Codazzi is read distributionally. The argument also applies to bounded measurable radial data with an absolutely continuous distributional evolution for each Fourier coefficient, the indicated inner trace for $V$ and the same almost-everywhere Gauss identity.

The angular hypothesis is that $V,H$ admit holomorphic, periodic extensions with one common positive width and an essential uniform bound on a closed smaller strip of positive width. A finite number of adjacent strips satisfying this condition, including their junctions, also suffices. For the complete hard-rim problem it suffices to assume the hypothesis on $H$ alone. Indeed $V_j'-jV_j=(2jW-W')H_j$. Integrate from the outer plane for $j>0$, from the marked inner rim for $j<0$ and directly for $j=0$. The nonzero-mode kernels have integral at most $1/|j|$. A bound $|H_j|\le M e^{-h|j|}$ transfers to $V_j$ with prefactor $2\|W\|_\infty+\|W'\|_\infty$ and with the chosen endpoint coefficients, which here vanish for those directions. The required unused endpoint conditions of R866 still apply. The bound also holds when general prescribed analytic endpoint coefficients are used in the stable directions. On smaller strips the series and every angular derivative converge uniformly. Equation (1) gives norm-continuity, in fact Lipschitz continuity, of $V$ in $x$ on any still smaller strip. Absolute continuity and uniform convergence of the integrated coefficient series justify this statement even for measurable $H$.

We prove that every such exact field satisfies $H=0$, $V=c e^{2x+2i\phi}$ and $S=c^2e^{4x}$ throughout the annulus. This concerns a fixed uniform angular strip. It does not impose radial analyticity of the fields or the metric.

## 2. Division on two complex boundary lines

Write $E=c e^{2x+2iz}$ for complex angle $z$. For any strip function use $f^\sharp(z)=\overline{f(\bar z)}$. Put $D=V-E$ and $A=(V+V^\sharp)/2$. Both equations of (1) extend holomorphically in angle with $|V|^2$ interpreted as $VV^\sharp$. In particular
$$
 S=VV^\sharp+2WHA,\qquad D_x=-iD_z-2iWH_z-W'H.                          \tag{2}
$$
Fix an actual radius $x_0$ where $D(x_0)=0$. Choose $a>0$ with $3a$ strictly inside the available strip. Let $k(x)=c e^{2x}$. On a sufficiently short right interval starting at $x_0$, norm-continuity gives $\|D(x)\|_{2a}<\delta$ where
$$
 \delta<\tfrac12 c\min(1,\sinh(2a)).
$$
Here $\|\cdot\|_h$ is the supremum on $|\Im z|\le h$. On the real circle $A=\Re V$ has opposite signs at $0$ and $\pi/2$. At each radius where Gauss holds there exists a real $\phi_*$ with $A(\phi_*)=0$. Hence $S=|V(\phi_*)|^2$, so
$$
 |S-k^2|\le(2k+\delta)\|D\|_0 .
$$
No fixed choice, smoothness or uniqueness of $\phi_*$ is needed.

For each $h\in[a,2a]$ both boundary lines $|\Im z|=h$ have
$$
 |A|\ge k|\cos(2z)|-\delta\ge c\sinh(2a)-\delta>0 .
$$
Moreover $EE^\sharp=k^2$ everywhere. On those lines
$$
 |VV^\sharp-k^2|\le(2ce^{2B+4a}+\delta)\|D\|_h.
$$
Divide the first identity of (2) on the two boundary lines, where also $W\ge\min W>0$. The maximum modulus principle for the periodic strip then gives
$$
 \|H\|_h\le C_a\|D\|_h\qquad(a\le h\le 2a).                              \tag{3}
$$
One can take the sum of the two preceding numerator constants divided by $2\min W(c\sinh(2a)-\delta)$, replacing $k$ by $ce^{2B}$ in the first. Potential interior zeros of $A$ cause no singular estimate: $H$ is holomorphic there by hypothesis and only its boundary values have been divided. The common constant in (3) is independent of how finely the widths will be subdivided.

## 3. The iterated integral and continuation

For $a\le h'<h\le2a$, Cauchy's derivative estimate on an angular disk of radius $(h-h')/2$ gives the factor $2/(h-h')$. Apply this to (2) and (3), integrate from $x_0$, and use $D(x_0)=0$. There is one constant $C$, for example $2+4\|W\|_\infty C_a+a\|W'\|_\infty C_a$, such that
$$
 \|D(x)\|_{h'}\le\frac{C}{h-h'}\int_{x_0}^{x}\|D(t)\|_h\,dt .
$$
Let $h_m=a+ma/n$ for $0\le m\le n$. Inserting this estimate at the $n$ successive widths and integrating the ordered simplex yields
$$
 \|D(x)\|_a\le
 M_0\frac{(C n(x-x_0)/a)^n}{n!},\qquad
 M_0=\sup_{x_0\le t\le x}\|D(t)\|_{2a}.                                 \tag{4}
$$
The bound $n!\ge(n/e)^n$ makes the right side tend to zero for $x-x_0<a/(eC)$. Within the initial continuity interval this forces $D=0$ on the real circle and hence throughout its available strip. Equation (3) yields $H=0$ there. The asserted solution starts at $x_0=0$. If the supremum of the interval of equality were smaller than $B$, continuity of $V$ on the closed narrower strip gives $D=0$ at that radius. The same construction extends equality past it. This proves the claim, with $H=0$ almost everywhere in the measurable formulation and pointwise for continuous surface data.

The true outer plane requires $q(B)=0$ while the forced result has $|q(B)|=ce^{2B}$. Even without an outer-plane condition the prescribed radius of R858 or R860 eventually drops below its inner value. The identity $Wu'=c^2e^{4x}$, $u=(\log\sqrt W)'$, forces $u$ strictly increasing from the positive Enneper initial value, hence a strictly increasing radius. Either condition precludes that analytic class. R870's independent boundary-jet argument addresses radial smoothness against a centrally analytic prescribed material.

## 4. A uniform separation for bounded analytic trials

Fix the material, the exact Codazzi equations, their two hard boundary traces and an angular bound $|H|\le M$ on a fixed strip of width $h>0$. For a material with the outer-plane contradiction above, the infimum of $\|S-|V|^2-2WH\Re V\|_{L^1(dx\,d\phi)}$ over this set is strictly positive, provided the set is nonempty. The size of the gap is not computed here.

Indeed, for a putative sequence tending to zero, the bounded-direction integrals in §1 bound every $V$ on any fixed narrower strip. They also bound its $x$ derivative on a further narrower strip. Arzelà–Ascoli and restriction give a subsequence converging uniformly there, including both hard traces for $V$. For $H$ extract a single subsequence of its countably many Fourier coefficients weak-star in $L^\infty(0,B)$; bounded subsets here are weak-star sequentially compact since $L^1(0,B)$ is separable. Each limit retains its uniform exponential majorant and the reality relation. Reconstructing the series on smaller strips gives a measurable analytic $H$, and the real $H$ converges weak-star in space-time by Fourier approximation of tests. Codazzi passes in distributions. Gauss passes because $VV^\sharp$ converges uniformly and its remaining field term is linear in $H$ against the uniformly converging $\Re V$. At almost every radius the residual vanishes around the entire real circle by its angular continuity. Sections 2–3 now apply without any radial derivative of $H$. The limiting $V$ violates its outer hard trace. Thus neither fixed strip width and bound nor a fixed finite angular truncation can be used to infer convergence to the required exact field. This estimate allows the width to shrink or the norm on that strip to grow along a different sequence. It supplies no numerical residual floor when those two parameters vary.

The conclusion leaves smooth, angularly nonanalytic isometric extensions open. An angularly localized field can vanish on a real angular arc and be nonzero elsewhere on the same material latitude. Such fields cannot satisfy the strip hypothesis.
