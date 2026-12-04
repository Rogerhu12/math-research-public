# Finite metric error and a positive normal tube constrain the end tangents of a true shortest curve

Let $X$ be a closed embedded $C^2$ surface with reach at least $r>0$, $B=1/r$, and induced metric $h$ on a fixed material carrier. Suppose $a^2g\preceq h\preceq b^2g$ for positive $a,b$. In a relative metric test with tolerance $\epsilon<1$, one may take $a=\sqrt{1-\epsilon}$ and $b=\sqrt{1+\epsilon}$. Use registered material points and identify their positions with the corresponding letters. Let $\gamma$ be any unit-speed $h$-minimizing geodesic from $A$ to $E$, of length $\ell$ and initial tangent $T$. Choose certified bounds
$$
 0<\ell_-\le\ell\le U,\qquad L_P\le d_h(P,E)
$$
for each fixed neighboring material point $P$. A spatial chord is a lower bound for $\ell$. One may take $U$ to be $b$ times the length of any registered $g$-path from $A$ to $E$. A lower bound on the full $g$-distance times $a$ gives $L_P$. Everything below also holds with bounds obtained directly on the induced surface. In particular, it does not assume that the image of a specified $g$-geodesic remains an $h$-geodesic.

## A linear inequality for every registered neighbor

Use $D=P-A$, a unit normal $N_A$ at $A$, $n=D\cdot N_A$, $v=D-nN_A$ and
$$
 d=\max\{|n|,B|v|^2/2\},\qquad \beta=1-Bd .
$$
When $\beta>0$, for every $0<t\le\ell_-$ one has
$$
 T\cdot D\ \leq\ \beta(U-L_P)+(1-\beta)t+|n|
                     +\frac{|v|^2}{2}\left(\frac1t+\frac{B^2t}{3}\right). \tag{1}
$$
The difference $U-L_P$ may be negative. All neighbors constrain the same unit tangent in $N_A^\perp$.

To prove (1), parallel transport $v$ along $\gamma|_{[0,t]}$ to obtain $V(s)$. In space, $V'$ is normal, $|V'|\le B|v|$, and $\gamma'\cdot V=T\cdot D$ is constant. Put $f(s)=1-s/t$ and $Q(s)=\gamma(s)+f(s)V(s)$. At any point of the surface, a straight tangent displacement of length $y$ lies within distance $By^2/2$ of the surface. Indeed, a unit-speed intrinsic geodesic with that initial tangent has spatial acceleration at most $B$ and reaches within this error after time $y$. Completeness covers the required times. Thus $Q$ lies within distance $d$ of the surface. The segment from $P$ to $A+v=Q(0)$ also lies within distance $|n|$ of $P$.

Nearest-point projection of these paths multiplies their lengths by at most $1/\beta$. In normal coordinates at signed distance $z$ the tangential derivative of the normal map is $I-zS$ for the shape operator $S$. The tube is single-valued and $\|S\|\le B$, so the inverse tangential derivative is bounded by $1/(1-B|z|)$. The two projected pieces start at $P$ and end at $\gamma(t)$. For a unit vector $e$, $|e+w|\le1+e\cdot w+|w|^2/2$. Apply this with $e=\gamma'$ and $w=f'V+fV'$. Tangency of $V$, normality of $V'$, and $\int_0^tf'=-1$ give
$$
 \operatorname{length}(Q)\le t-T\cdot D
         +\tfrac12|v|^2(1/t+B^2t/3).
$$
Following the two projected pieces by the remainder of $\gamma$ gives $L_P\le\ell-t+(|n|+\operatorname{length}(Q))/\beta$. Rearrangement proves (1). The calculation uses only second fundamental form bounds, parallel transport along one minimizing geodesic, and the specified reach.

A second, independent inequality is available if $P$ is farther away. Write
$$
 H=2r\sin\left(\frac{\min(\pi r,[t+L_P-U]_+)}{2r}\right).
$$
The triangle inequality gives $d_h(P,\gamma(t))\ge t+L_P-U$. The short-chord inequality for reach gives $|P-\gamma(t)|\ge H$, also when the chord is at least $2r$. The acceleration estimate gives $|\gamma(t)-A-tT|\le Bt^2/2$. Squaring the resulting lower bound on $|D-tT|$ yields
$$
 2t T\cdot D\le |D|^2+t^2-[H-Bt^2/2]_+^2. \tag{2}
$$
This version has no restriction on $d$. The short-chord inequality used here is Theorem 1 of Boissonnat, Lieutier and Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces* (2019).

## A two-ended test at the actual tolerance

Intersect (1), (2), and the unit tangent circle at $A$ to obtain an outer set of initial tangents. Do the same for paths from $E$ to $A$ and negate these reversed tangents to obtain an outer set of forward end tangents. Infeasibility of either circle intersection excludes the stated metric and reach bounds. For a spatial unit vector $w$ let $\alpha_0,\alpha_1$ be lower bounds for its angular distances from the two resulting sets. Using only the known tangent planes already permits $\alpha_i=\arcsin|w\cdot N_i|$.

Choose $t_0,t_1\ge0$ with $t_0+t_1\le\ell_-$. Any actual minimizing curve pays both end losses
$$
 w\cdot(E-A)\le U-J_B(\alpha_0,t_0)-J_B(\alpha_1,t_1),\qquad
 J_B(\alpha,t)=\int_0^t[1-\cos((\alpha-Bs)_+)]\,ds . \tag{3}
$$
The speed of its unit tangent on the unit sphere is at most $B$. Apply this from both ends on disjoint intervals and use unit speed on the rest. A strict failure is a quantitative obstruction at the stated finite tolerance. Hard-data errors must enter the end points, normals, chord and distance bounds. Failure to find such a witness gives no existence assertion.

For scale, fix a positive $t\le\ell_-$. The two directed normal balls at $A$ give $|n|\le B|D|^2/2$. If a pair of smooth neighboring registered curves approaches $A$ in opposite directions with $|D|\asymp d_0$, the additional terms in (1) are $O(d_0^2)$ with $t,B$ fixed. Suppose the upper and lower comparison distances have first-order expansions matching a common reference distance derivative, with errors $O(d_0^2+\epsilon)$. Dividing the two inequalities by $d_0$ then gives errors $O(d_0+\epsilon/d_0)$ for the tangent component in those directions. Taking $d_0$ of order $\sqrt\epsilon$ yields an $O(\sqrt\epsilon)$ component estimate. An angular estimate with this order additionally requires a uniformly nonsingular component-to-angle inversion and the correct directional branch, or enough independent tangent components. Formulae (1)–(3) hold without these asymptotic assumptions.

## Whole-carrier distance bounds on a rotational metric

On a meridian-length interval $[l,h_0]$ write $g=ds^2+p(s)^2du^2$ with $p>0$. For two points $P,E$ in the band, $s_P\le s_E$, let $\Delta$ be their least unsigned angular displacement. For every $0\le c\le\inf p$, a full-carrier lower bound is
$$
 d_g(P,E)\ge
 \min\left\{
 s_P+s_E-2l,\ 2h_0-s_P-s_E,\
 \int_{s_P}^{s_E}\sqrt{1-c^2/p(s)^2}\,ds+c\Delta
 \right\}. \tag{4}
$$
A path leaving the band pays at least the corresponding radial return distance provided $s$ extends to a real-valued 1-Lipschitz meridian coordinate on the whole carrier, as on the rotational sphere with regular poles. This condition excludes a periodic meridian with a second route from one band boundary to the other. A path inside it lifts to the angular universal cover. Each potential $\int^s\sqrt{1-c^2/p^2}\,ds\ \pm cu$ has gradient of norm one. Choose its sign for the lifted endpoint displacement, whose magnitude is at least $\Delta$. This proves (4), allowing every winding and routes over a pole. In particular the length of a particular through geodesic may be used as an upper bound directly. Using its value as a lower bound requires a separate global minimization or a calibration with both radial escape costs. This is essential when charging a finite metric error at given registered labels.
