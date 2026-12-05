# A localized visibility test for a bridge leaving the gripped negative collar

**Proved.** On the actual fourfold gripped disk with the finite negative collar from [the collar certificate](../notes/2026-12-06-e68bc6c3-amplitude-fourmode-riemann-certificate.md), select the original wide-axis point of the flat shoulder just before its continuation toward negative curvature. Turn this point by \(-\pi/4\) about the vertical axis into the \(xz\) plane, and write its coordinates as \(p=(Y,0,Z)\). The original complete disk, including the strictly negative continuation, has distance \(>.2908\) from \(p\). A completion may extend horizontally past the old supporting plane and still retain the image-distance witness. The following actual numerical margins give one sufficient test.

| slope \(t\) | normalized entrance gap on the true negative exit | required \(z_s\) on the future lower portion | admissible diameter budget |
|---|---:|---:|---:|
| \(1\) | \(>.2874\) | \(1/\sqrt2\) | \(5.74\) |
| \(1.2\) | \(>.2636\) | \(1/\sqrt{2.44}\) | \(5.27\) |
| \(1.4\) | \(>.2416\) | \(1/\sqrt{2.96}\) | \(4.83\) |

Use any row and set \(b=.05D_*\) with \(D_*\) bounded by the last column. It suffices that each outward unit-speed meridian of the additional bridge satisfy \(z_s\ge1/\sqrt{1+t^2}\) wherever \(z\le Z+b\), and that the complementary part of the closed surface have \(z\ge Z+b\), or independently avoid \(B(p,b)\). Then the complete surface and its \(\pi/4\) rotation have Hausdorff distance at least \(b\). Indeed the marked old wide point belongs to the turned full image. The load here is a point-to-set distance and allows arbitrarily large horizontal displacement at levels \(z>Z+b\). Actual closure and its normal-ball estimates are separate requirements.

## Angular bound on the entry circle

Use the notation \(E=3.4,f=.022,b_0=.121,g=\sqrt E,R=1.55\) of [the core and shoulder](../notes/2026-12-06-e68bc6c3-amplitude-fourmode-polar.md), with \(a\) in its proven interval of width \(2\cdot10^{-47}\). First work in the limiting sharp transition, then pass all strict margins through the true fixed transitions and the open-grip surgery. The height origin may be moved to the angular mean at radius one. The original narrow and wide horizontal terminal axis positions are in \([1.3688,1.36983]\) and \([1.64456,1.64530]\). The wide height relative to this origin is \(Z=-f+(R-1)(a-b_0)\). The narrow cut coordinate is its terminal position minus \((R-1)\sqrt{E-(a+b_0)^2}\).

At the original cut parameter \(\vartheta\in[0,\pi/4]\), put \(s=\sin4\vartheta,c=\cos4\vartheta\),
\[
 U=(a+b_0c)/g,\quad V=-4fs,\quad d=\sqrt{1-V^2},\quad n=\sqrt{d^2-U^2}.
\]
The horizontal tangent along the cut unit angular direction is \(dT,\ T=(-\sin\psi,\cos\psi)\); let \(J_0=(\cos\psi,\sin\psi)\). The yaw \(\psi\) starts at zero, and its derivative is the proven Darboux period integrand
\[
 [1-16f(a+b_0c)c/d^2]/(g n).
\]
The horizontal part of the outward radial unit vector is \((nJ_0-UVT)/d\), by orthonormality and the positive horizontal orientation. Write \(A=a/E,\ W=b_0/E-16f,\ B=4(b_0-f)/g,\ D=A+Wc\) and
\[
 (\cos\beta,\sin\beta)=(D,Bs)/\sqrt{D^2+B^2s^2},\qquad
 \ell=g(\sqrt{\cos^2\beta+R^2-1}-\cos\beta).
\]
The terminal position on this null generator equals the cut position plus \(\ell\) times the vector whose horizontal part and height component are
\[
 (\cos\beta)nJ_0/d+
 \big[(\sin\beta)d-(\cos\beta)UV/d\big]T,\qquad
 (\cos\beta)U+(\sin\beta)V .
\]
The cut horizontal coordinate is obtained by integrating \(dT\). The eight dihedral images of this sector have largest \(x\) equal to \(\max(|x|,|y|)\). Applying the original dyadic interval arithmetic to 4096 complete angular cells gives lower bounds on
\(\min_q[(Y-x_q)-t(Z-z_q)]/\sqrt{1+t^2}\) for the entire limiting rim. For \(t=1,1.2,1.4\), the lower bounds exceed respectively \(.2874899,.2637035,.2417464\). The code's upper endpoint of the witness interval is never used as an upper bound on the true minimum.

In the developed cone the outward terminal meridian differs angularly from the initial meridian by \(\delta\), where
\(\cos\delta=(1+(\ell/g)\cos\beta)/R,\ \sin\delta=(\ell/g)\sin\beta/R\).
The tangent plane is constant along the generator, so the terminal upward unit radial component is \(U_1=U\cos\delta+V\sin\delta\). A separate 8192-cell interval evaluation in \(c\in[-1,1]\) gives \(U_1>.78761\).

## Passage through the true negative collar

On the constant-negative portion use \(S=wL=2\kappa AB/(A-B)\), where \(A>B\) are the Riemann variables and \(\kappa=.39\). If \(|A|,|B|\le H\), then \(S\ge-\kappa H\). For negative \(AB\), this follows from \(2|A||B|/(|A|+|B|)\le H\). For \(U=z_s\) one has
\[
 (\arcsin U)_\tau=S\,N_z/\sqrt{1-U^2}.
\]
Here \(N_z>0\) from the full collar certificate, and \(N_z\le\sqrt{1-U^2}\) by the orthonormal frame. If needed at a vertical unit tangent this estimate follows by applying the spherical angular-distance inequality on each component where \(U<1\) and continuity at its endpoints. The six strict enclosures \(|A|,|B|<H_i\) obtained there, including the uniform solution error, permit \(H_i=5.55,6.14,6.92,7.98,9.47,11.59\). Their possible total angle loss is less than \(.39(.0055)\sum H_i<.1023\); truncating in the last slab only improves it. The actual short connector and the small fixed grip perturbation preserve \(\arcsin U>\arcsin(.786)-.1024>\pi/4\) throughout. Therefore \((x-tz)_s\le\sqrt{1-U^2}-tU\le0\) for all three slopes, and the stated entrance gaps hold on the true negative exit. Meanwhile the old full disk and negative collar are separated from the same original wide witness by their original \(t=.4\) gap \(>.3208-.572(.0524)>.2908\). This uses the maximal directional outward speed from the collar proof and does not need the wide witness to move.

For the new bridge, the same derivative inequality holds wherever \(z\le Z+b\). Since the upward derivative there is strictly positive, a meridian that has passed above \(Z+b\) cannot re-enter the lower open region. Every point in this lower part stays in the separating halfspace, and every point at or above the threshold has vertical distance at least \(b\) from \(p\). This proves the complete-image statement with no support restriction on the higher part.

The [integer source](../notes/2026-12-06-e68bc6c3-amplitude-fourmode-rim-cone.mjs) has SHA-256 6d42e1cd1e8efb68bf8ee7088f15c757ac59780697fdedc16b6fcb9b83cab68a. The native stdout SHA-256 is c5de51b6afe4af2e7a213f22e251d8106605527f76ce7338eb20498a3dc46b1e.

