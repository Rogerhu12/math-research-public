# One point on a genus-two curve for the original 219 pair and its two Poincaré divisors

Let $d=219$, $E:y^2=x^3-d^2x$, $T_0=(0,0)$, $T_+=(d,0)$, $T_-=(-d,0)$, and $[i](x,y)=(-x,iy)$. Retain the two integral generators $P=(-144,1980)$ and $Q=(507,10296)$ from the eighty-ninth supplement. On the smooth projective completion of
$$
 C:\quad d s^2=3(r^2-1)(2r^2+1)(r^2+2)
$$
use the points $W=(1,0)$ and $Z=(13/5,396/125)$. The six finite branch points of $r:C\to\mathbf P^1$ are distinct, so $C$ has genus two.

**The two projections.** Write $u=(1-r^2)/(r^2+2)$, $v=3r^2/(r^2+2)=1-2u$, and $y=d^2s/(r^2+2)^2$. The maps to $E$ are
$$
 \phi_1=(du,y),\qquad \phi_2=(dv,2ry).
 \tag{1}
$$
Indeed $u(u-1)(u+1)=3(r^2-1)(2r^2+1)/(r^2+2)^3$ and $v(v-1)(v+1)=4r^2u(u-1)(u+1)$. The rational maps extend over the smooth complete curve. Their respective degree-two involutions are $(r,s)\mapsto(-r,s)$ and $(r,s)\mapsto(-r,-s)$: generically $r^2$ is recovered from the target $x$, after which its two square roots give the two preimages. The hyperelliptic involution acts on both projections by negation. At $W$ the images are $(T_0,T_+)$. At $Z$ they are exactly $(P,Q)$ with the displayed signs. Here $r=13/5$ is the ratio of the distinct absolute coordinate to the repeated coordinate in the zero-colour shape $(5,5,13)$ of the original Hamilton list. The other two shapes give the square factors of the two ordinates as in the eighty-ninth supplement.

In particular the two points arise above the rational curve $v=1-2u$ on the Kummer quotient of $E^2$. In normalized coordinates the product of the two cubics on that line is $4u^2(u-1)^2(u+1)(1-2u)$; $r^2=v/(u+1)$ parametrizes the resulting conic, with the sign fixed by $y_2=2ry_1$. For the invariant differential $\omega=dx/(2y)$ one has
$$
 \phi_2^*\omega=-\phi_1^*\omega/r.
 \tag{2}
$$
Consequently the tangent row at $Z$ is $(-13,5)$ up to simultaneous scaling.

For $J=\operatorname{Jac}(C)$ set $L=(\phi_{1,*},\phi_{2,*}):J\to E^2$ and let $L^\dagger$ be its dual for the standard principal polarizations. Its two components in the reverse direction are the pullbacks. The first deck involution fixes $\phi_1$ and negates $\phi_2$, giving $\phi_{1,*}\phi_2^*=0$ in the torsion-free Hom group. The diagonal compositions are $[2]$. Thus $LL^\dagger=[2]_{E^2}$; equality of dimensions gives $L^\dagger L=[2]_J$ and both isogenies have degree four. For the actual class $D=[Z]-[W]$ this yields
$$
 LD=(P-T_0,Q-T_+),\qquad
 2D=\phi_1^*(P-T_0)+\phi_2^*(Q-T_+).
 \tag{3}
$$

**The order-four map.** Over $\mathbf Q(i)$ put $\sigma(r,s)=(1/r,is/r^3)$. The right side of the defining equation changes by $-r^{-6}$, and $\sigma^2$ is the hyperelliptic involution. On $E$, addition of $T_\epsilon=(\epsilon d,0)$ for $\epsilon=\pm1$ sends normalized $x/d=z$ to $(\epsilon z+1)/(z-\epsilon)$ and sends $y$ to $-2y/(z-\epsilon)^2$. Substitution in (1) gives, including the ordinates,
$$
 \phi_1(\sigma X)=[-i](\phi_2(X)+T_-),\qquad
 \phi_2(\sigma X)=[-i](\phi_1(X)+T_+).
 \tag{4}
$$
Thus the same marked curve also provides the two CM-rotated projections and specifies their 2-torsion translations.

**Two actual divisors.** On $E^2$ let $\Gamma_\epsilon$ denote the graph $Y=\epsilon X$. Write $\Phi=(\phi_1,\phi_2)$. The restrictions of the two graph differences, which give the two-point moduli on the fibres of the first projection, are
$$
 \Phi^*(\Gamma_1-\Gamma_{-1})
   =\operatorname{div}\frac{2r-1}{2r+1},\qquad
 \Phi^*(\Gamma_i-\Gamma_{-i})=0 .
 \tag{5}
$$
For the first equality, $v=u$ at $r=\pm1/2$. The ordinates are nonzero, $y_2/y_1=2r$, and each root of $v-u$ is simple. At the two points $r^2=-2$ the projections both equal $O$. Both are unramified there (each $x$ has a double pole), and (2) gives tangent ratio $-1/r$, different from $1,-1,i,-i$. The two graphs in either difference therefore contribute the same simple intersection at each such point. For the second equality the only remaining solutions of $v=-u$ have $r^2=-1/2$. The image is $(T_+,T_-)$ and both $i$-graphs meet transversally by (2); the projections are unramified since these points are exchanged by each degree-two deck involution. The points over $r=\infty$ give no further intersection.

For the based maps $\Phi^0=(\phi_1-T_0,\phi_2-T_+)$, which send $W$ to $(O,O)$, the corresponding formulas become
$$
 (\Phi^0)^*(\Gamma_1-\Gamma_{-1})
      =\operatorname{div}\frac{r+1}{r-1},\qquad
 (\Phi^0)^*(\Gamma_i-\Gamma_{-i})
      =\operatorname{div}\frac{r+i}{r-i}.
 \tag{6}
$$
For each of the four graphs the condition now compares $\phi_2+T_-$ with $\epsilon\phi_1$, since $\epsilon T_0=T_0$. The translated normalized abscissa is $v'=u/(1-u)$. The equation $v'=u$ has only $u=0$, namely $r=\pm1$, and $v'-u=u^2/(1-u)$ has order four at each of these branch points. Both elliptic maps are unramified there. Their differential ratio remains $-1/r$ by translation invariance. At $r=-1$ the negative graph therefore has simple multiplicity and the positive graph multiplicity three; at $r=1$ the multiplicities are reversed. Their sum is four since the divisor of the difference of elliptic abscissas near the common two-torsion point is the sum of the two graphs. For $v'=-u$ the same two points have transversal intersection with both $i$-graphs. The other solutions have $u=2$, $r=\pm i$ and $v=-3$. The translated ordinate is $-2y_2/(v+1)^2=-ry_1$ there, giving the positive graph at $r=-i$ and the negative graph at $r=i$, each simple. There is no common pole of $u$ and $v'$.

Equations (5) and (6) are Cartier-divisor identities. The written functions on the $r$-line are normalized to value one at infinity; with this normalization the two values at $Z$ in (5) are $21/31,1$, and in (6) they are $9/4,(13+5i)/(13-5i)$. A change to a different rigidification of the trivial line changes its representing function by a constant. These identities fix the common marked source and the graph sections on it. Comparing an auxiliary Hecke norm of sections on this source with the complete four-colour product remains a separate calculation.


## Source and normalization record

The integral Mordell--Weil basis is proved in the [eighty-ninth supplement](R57-eighty-ninth-supplement-the-two-integral-mordell-weil-generators-from-the-original-219-shapes.md), commit `1fd0d92329d32fac357f4a8dced4f2457c2ba768`. The original Hamilton shapes and their four colour labels are those of [the original R3](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md), blob `b2a8401aa948a99272f2eebbaead7b1e9072ee65`. All identities in this supplement are proved above by the displayed maps and intersection multiplicities; no identification of a theta section with a Miller section up to an unspecified constant is used. The target equality for the complete auxiliary-prime product remains open.
