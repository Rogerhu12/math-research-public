# R425. The finite-amplitude annulus extends to its regular pole

**Proved, intermediate.** The specific period root and annulus of [the integer annulus proof](../notes/2026-12-06-e68bc6c3-amplitude-exact-annulus.md) continue across their smaller boundary to one embedded $C^2$ closed disk, analytic off its regular pole. The full disk has the same certified quarter-turn support gap $>.30157028$ and absolute principal curvatures below $6$. Its positive-curvature pole is nonumbilic; it supplies no pointwise fixed open grip. A complementary cap carrying a genuine grip and a full closed-surface tube are still required.

## Continuation in physical coordinates

Use exactly the previously bracketed initial data at $r=.70$. The [supplementary integer program](../notes/2026-12-06-e68bc6c3-amplitude-regular-pole.mjs) uses the previous exact Taylor/interval operations and moves first to $.45$, then through $.30,.20,.10,.05,.03,.02,.01$, using 1000 smaller steps in the last segment. Every division, Picard enclosure, Taylor remainder and geometric angular interval is checked at each step. On the added compact subannulus from $.01$ to $.45$ it checks $K>0$, $N_z>.30$, strictly positive projected turning rate $Y$ and maximum absolute principal curvature $<6$. These are full-box bounds. At $.01$ it encloses the normalized data
$$
 .3552<p=f/r^2<.3553,\quad 3.670<H=h'/r<3.671,\quad
 |v=rf'/f-2|<.00014,\quad 1<E<1.002 .
$$

## Stable inward equations and period

Let $t=r^2$, $x=\log r$, and put $w=(2+v)/E-4$, $w_0=v-2$,
$$
 G=w^2(1-4tp^2)-4tH^2(4-1/E)/E,\qquad
 \Gamma=\frac{4(1+v)^2((H/E)^2-p^2w^2)}{G}.
$$
Direct substitution in the exact three-row ODE gives $\gamma=r\Gamma$, $E_x=2tE\Gamma$, and
$$
 (\log p)_x=v,\quad
 v_x=-4(1+v)(1+v+t\Gamma)/w-(2+v)(1+v),\quad
 (\log H)_x=4(1+v)^2(1/E-16tp^2)/G-1.
$$
The last simplification cancels the two $p^2w^2(1-4tp^2)$ terms in the equation for $h''$. Start the continuation at $x_0=\log(.01)$, while
$$
 .30<p<.42,\quad 3<H<4.3,\quad |v|<.10,\quad .98<E<1.02 .
$$
In this box $N_z>0$ and $Y>0$ for $t\le10^{-4}$ by their explicit formulae. The initial period is exactly one, hence remains one wherever the nondegenerate horizontal metric develops. On each circle some angle must have $Y=1$. Set $C=\cos(2\theta)$, $Z=H+p(2+v)C$ and $n=1-4tpZC/[1-4tp^2(1-C^2)]$. At that angle
$$
 E=\frac{n^2+tZ^2}{1-4tp^2(1-C^2)}.
$$
Since $|Z|\le5.182$ and $|n-1|<8.71t$, it follows that $|E-1|<47t$.

Separate the $E=1,t=0$ parts:
$$
 v_x=\lambda(v)v+e_v,\qquad
 (\log H)_x=\mu(v)v+e_H,\qquad
 \lambda(v)=\frac{(1+v)(4+v)}{2-v},\quad
 \mu(v)=\frac{3(4+v)}{(2-v)^2}.
$$
Here $\lambda>1.65$, $|\mu|<3.41$, $|e_v|\le210t$ and $|e_H|\le340t$. To check the last two estimates, $1.85<|w|<2.14$, $1.9\le|w_0|\le2.1$, $G>3.4$, $|\Gamma|<29$, and
$$
 |w^{-1}-w_0^{-1}|<29t,\quad |G-w_0^2|<665t,\quad
 |E^{-1}-16tp^2-1|<51t .
$$
Indeed $|w-w_0|\le2.1(47/.98)t$, the correction to $w^2$ in $G$ costs at most $[4(.42)^2(2.14)^2+4(4.3)^2(4-1/1.02)/.98]t$, and $|G-w_0^2|$ also includes $(2.14+2.1)|w-w_0|$. The two errors now cost at most $4.84(29)t+4.4(29)t/1.85<210t$ and $4.84[51/3.4+665/(3.4(1.9)^2)]t<340t$ respectively.

Integrate the $v$ equation backwards with the true variable positive rate. The kernel is bounded by $e^{-1.65(s-x)}$ for $x\le s\le x_0$. Hence $|v|<.00014+210(10^{-4}/2)=.01064$ and $\int_x^{x_0}|v(s)|\,ds<.01064/1.65<.00645$. This gives $|\log(p/p(x_0))|<.00645$ and $|\log(H/H(x_0))|<3.41(.00645)+340(10^{-4}/2)<.0391$. Consequently $p<.358$, $H<3.82$, and all four bootstrap bounds improve strictly. The denominators stay uniformly regular in the normalized variables, giving existence for every $x<x_0$. The same kernel gives $v\to0$ as $x\to-\infty$. Both $p$ and $H$ tend to finite strictly positive limits, say $p_*,H_*$, and $E\to1$. Moreover $\Gamma>0$, since $(H/E)^2-p^2w^2>0$, so $K=\Gamma/E>0$ there.

## Removable spatial pole and shape

The equations imply $h''\to H_*$, $f''\to2p_*$, $h'/r\to H_*$, $f'/r\to2p_*$ and $f/r^2\to p_*$. Thus in Cartesian material coordinates the Hessian of $h+f\cos(2\theta)$ extends continuously with value $\operatorname{diag}(H_*+2p_*,H_*-2p_*)$. To see this without differentiating at the singular point, the ordinary radial Hessian components involve only $h'',h'/r,f'',f'/r,f/r^2$ and bounded trigonometric factors; inserting the displayed limits gives the Hessian of $H_*r^2/2+p_*(x_1^2-x_2^2)$. Vertical gradient tends uniformly to zero. The metric $g=I+(E-1)e_r\otimes e_r$ is $C^1$ at the added point, since $E-1=O(r^2)$ and $E'=O(r)$. The flat horizontal metric $g-dz^2$ thus tends to the identity with first derivatives $O(r)$ in Cartesian material coordinates. The plane development on the punctured disk has one-valued frame, and its coordinate derivatives satisfy $\partial_{ij}X_{\rm hor}=\Gamma_{ij}^k\partial_k X_{\rm hor}$ there, with $\Gamma=O(r)$. The first derivatives are bounded by the metric and converge to a common orthogonal frame (integrate along radial segments and along circles of vanishing length). Their derivatives tend to zero, hence the development extends as a regular $C^2$ chart. Its shrinking projected parallels tend to this point, and strict nesting and embedding on all punctured parallels give a globally embedded disk.

For the shape estimate in the small tail, $|(\log H)_x|<3.41(.01064)+.034<.071$, $|\lambda|<2.38$, and $|v_x|<.047$. Thus $|h''|\le H(1+.071)<4.10$ and $|f''|=p|v_x+(2+v)(1+v)|<.745$. Also $|\gamma z_r|<.014$, $|E-1|<.0047$, $N_z>.998$ there. In orthonormal components $\mathrm{II}_{rr}=(h''+f''C-\gamma z_r)/(EN_z)$, $|\mathrm{II}_{r\theta}|\le2p(1+|v|)/(\sqrt E N_z)<.73$, and $|\mathrm{II}_{\theta\theta}|\le(H/E+2.14p)/N_z$. Both absolute row sums are $<6$. The two principal curvatures at the pole are $H_*\pm2p_*$ after orientation; they are distinct. With the compact certificate and the original annulus this proves the claimed full-disk curvature bound.

The angular support of every added convex projected parallel is smaller than the outer one by the positive Jacobian and strict turning. Thus filling the pole does not consume any of the original support gap. It also does not by itself produce the other side of a closed surface or a compensating motion fixing an open subset of this nonaxisymmetric positively curved polar disk.

## Source identity and execution

The small supplementary program is committed above with Git blob `fc61c292a6c8444905b2fbbe151d998a3949288c`; it imports the exact-annulus kernel with Git blob `632ac4030ed6600fdee62ded283645cfce44d82d`. Run it with `node` from the topic's `notes/` directory. The successful native run used the displayed exact decimal initial bracket, all specified closed radial cells and the 224-bit outward arithmetic of R424. Printed decimal values are rounded presentation only; each asserted geometric inequality is tested against exact integer endpoints. Reproducible arrays are not retained. This result is an intermediate theorem and is not a closed-surface completion.
