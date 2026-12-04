# Every finite material rotation of the two stored mirror-projected rim models satisfies the boundary sign

[Run 47324466374, job 145011942514](https://github.com/Rogerhu12/math-research-public/actions/runs/47324466374/job/145011942514) tested the angular Killing field on the complete finite ruled rim. Both projected models satisfy the Herglotz inequality at every real phase for every independent choice of the two origins in their spatial convex hull. For the finer model, writing \(H(h)\) for the maximum boundary integral at phase \(h\), the exact integer bounds imply
\[
 H(h)<-.35508(1-\cos 2h)\quad(h\notin\pi\mathbb Z).
\]
At \(h\in\pi\mathbb Z\) the model gives zero. The separate comparison with the canonical surface of revolution gave a numerical maximum of \(-.7601333722997935\) on the finer native layout. These tests leave the positive finish open. The strict phase bound applies to the two explicitly archived finite two-jet series. A transfer to the genuine shoulder would require an error estimate, including near the rigid phases.

## What the two layouts measured

| Native angles | Original-label phase grid | Direct quarter-turn maximum | Uniform-label quarter-turn maximum | Upper bound for \(H/(1-\cos 2h)\) on the dyadic model | Rotational comparison, maximum on sampled hull |
|---:|---:|---:|---:|---:|---:|
|32,768|131,072|−3.5717007709812654|−3.571681082003649|−.3550840114078572 (displayed approximation)|−.7601333722997976|
|65,536|262,144|−3.571694967960069|−3.571681043342974|−.3550824060031164 (displayed approximation)|−.7601333722997935|

Both independent quarter-turn origins are on the short mirror at \(u=\pi/2,3\pi/2\), with \(z=.24283017327129652\). The finer original-register integral used the stored native density \(du/d\theta\). Its difference from the uniform-label correlation is about \(1.39\,10^{-5}\). On the finer raw grid the maximum over all phases was bracketed by zero and \(1.35\,10^{-16}\). On \(\pi/64<h<\pi-\pi/64\) its upper bound was \(-.00224498405240085\). The phase mean for the common centroid origin was \(-1.5204025869970565\). The raw quadratures and the rotational reference have floating-point scope.

For a finite shift, write \(l=P\ell=\Omega\cdot T,\ m=P m_{\rm shape}=-\Omega\cdot e\), using \(dN\). In a common origin the normalized integrand is \(\Delta l\,\Delta(X\cdot T)-\Delta m\,\Delta(X\cdot e)\). For two independent origins its integral gains the two support terms \(s(V(h))+s(V(-h))\), where \(V(h)=\int(\Delta l\,T-\Delta m\,e)\,du\). The program retained both terms, reported eleven direct phase integrals on each native register, and evaluated the reference expression \(\int[(\sqrt{1-v^2}-l)(Pv-(X-O)\cdot T)-m(X-O)\cdot e]\,du\) over the sampled spatial hull.

## Continuous phase bound on the stored models

The program sampled the original material label uniformly, projected onto the two recorded mirror symmetries, and stored the real or imaginary Fourier component of each of the eleven fields \(X,T,e,l,m\) as an integer times \(2^{-52}\). The retained absolute modes are at most 16,383 and 32,767. The largest finer-grid discrepancy against the numerical input was \(2.760\,10^{-7}\) in \(l\) and \(1.171\,10^{-8}\) in \(m\). The finest discrepancy among Cartesian and frame columns was below \(1.65\,10^{-11}\). These finite series specify all fields between samples. Unit and jet identities of the original smooth frame are independent requirements.

Exact integer polynomial multiplication formed \(X\cdot T\) and \(X\cdot e\) from the stored fields. The projected model's two support vectors are vertical and equal. The entire finer hard hull has height in an interval enclosed by \([.24273496619,.25008893834]\). For either endpoint of the program's exact dyadic height interval the normalized flux is a sum of terms proportional to \((\sin(jh)/\sin h)^2\), with the limiting values at rigid phases included. The first 24 terms yielded a degree-23 polynomial in \(\cos(2h)\). Integer Bernstein controls on 32 cells bound this polynomial above. The rest used the positive part of each coefficient times \(j^2\). Both origin endpoints on each of the two layouts had a strictly negative exact upper numerator. The signed numerators and denominators are in the summary. This test needed no higher-degree subdivisions.

## Reproducibility and cost

Trigger 82f10b33c2763637dc4e1e2a145958c6ec37c2ab used core 5da6da61641c7158b98af29ef22825c056acaec3, entry d1ab1a6969e540626a62646ee7b6d407f5f1e556, config 80c997f071107c9a1ddde773ccf7638feaf8e328 and workflow 1bb85a44d14793ca2f3db06a30ee59ded1211396. The only input archive was 15836450208 from run 47323136749, 13,183,238 bytes, SHA-256 317624525b5a05f0306af1c551d6cc1a3b5d4c58f737ab431ae9ed01e1f190c5. Its two frame files had SHA-256 e893620e937a6a74926c4f6505e9ef46516ff5e839a139ee6e02383342ce56b0 and 273883ff0465d7686ebd2c532dbc1d83b47e03fe7706c21586ca99d53854cdce. Previous shoulder development, Cayley phases, infinitesimal flux, core support pairs, radial metric programs and spatial fits each had zero repeats.

Output archive 15834757769 is 855,483 bytes, SHA-256 3030a083eab82b070988c6db175cf12b28112c2075f45c10745b00e5e00e5765. Its 343,302-byte coarse series has SHA-256 a02fc049a4088bc206fd19520b423cb86ecca4a1e2a4fe22e83cb86c4166d029. Its 510,898-byte fine series has SHA-256 9c05cb38e40b5c3b2945c39c535fde25292f7c175820f60aed2ff5ba5c15cd86. The 19,692-byte summary has SHA-256 37679ba660769df49025b05a5f2a7e9d81120a08825d901e0dbf032977e734ed. Scientific time was 877,806,725 ns and the enclosing time, including imports and science, was 1,391,490,666 ns.
