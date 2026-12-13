# Two round flat tangent mouths force a saddle annulus to be coaxial by rearranging its normal area

**Proved.** Consider a $C^2$ isometric immersion of a closed annulus with metric
$$
                  ds^2+R(s)^2d\theta^2,\quad
           0\le s\le L,\qquad \theta\bmod 2\pi .
$$
Let $R$ be positive and $C^2$. At both ends the images are circles traversed once and the tangent plane of the surface is the plane of the corresponding circle. The annulus leaves each circle toward its interior in horizontal projection in that circle's plane. Thus
$$
           R'(0)=-1,\qquad R'(L)=1 .
$$
Assume $h=R''/R=-K>0$ on $0<s<L$, locally absolutely continuous there, and nondecreasing close to **one** end in the direction into the annulus. Then the circles are coaxial, and with the first circle in the plane $z=0$ the entire immersion, up to a fixed rigid motion and a constant angular origin, is
$$
    X(s,\theta)=
       \left(R(s)\cos\theta,\ R(s)\sin\theta,\
                    \pm\int_0^s\sqrt{1-R'(u)^2}\,du\right).                  \tag{1}
$$
The sign is constant. In particular such a return cannot join two planar circular mouths with changing relative position. This applies to a finite nonzero smooth leading power of $h$ at one end, and also to monotone infinite-order vanishing. Section 3 gives a weaker hypothesis allowing oscillation. The proof neither assumes a sign of the angular normal curvature nor divides by it.

There is a local version. At a single round flat tangent inlet into negative curvature, assume the same growth at that inlet. If the normal map is one-to-one on a full open collar then the collar is rotational. In contrast the [moving sectors with straight radial stations](R940-an-inward-saddle-annulus-can-change-image-under-a-fixed-flat-circular-rim-by-moving-straight-radial-lines.md) truly vary, and their normal map has several sheets. We give the exact count below.

## 1. The whole normal sphere

Orient by $N=X_s\times X_\theta/R$ and put $p=R'$. At each end $N$ is constant. Collapse the two boundary circles separately to points. This gives a continuous normal map from a topological sphere to the unit sphere. On the open annulus it is a local diffeomorphism with reversed orientation and area element
$$
                  -K R\,ds\,d\theta=p'\,ds\,d\theta .
$$
Its total unsigned area is $4\pi$. Off the at most two values of the collapsed points the map is proper and locally invertible, so the number of preimages there is constant. The area formula gives exactly one. Even over an exceptional value there cannot be two interior preimages, since two such local sheets overlap at nearby ordinary values. This proves the injectivity we need. In fact there are no interior preimages at exceptional values. Otherwise an interior sheet covers a whole neighborhood of that value, overlapping ordinary images approaching from the corresponding end. If the two values coincided, the open annulus would now map diffeomorphically onto the once-punctured sphere, which is impossible.

The same injectivity argument for a small collar can instead be replaced by the one-sheet test in Section 4. Only injectivity is required in the following calculation.

## 2. Two area deficits

For definiteness use the end $s=0$ at which the growth assumption holds. Use angular average $\langle\,\cdot\,\rangle$ normalized by $2\pi$. Define
$$
       A(s)=\langle X\times X_\theta\rangle,\qquad
       e=A(0)/R(0)^2,\qquad a(s)=R(s)^2-e\cdot A(s).
$$
Thus $e$ is the unit oriented area direction at the mouth and $N(0)=-e$. Every material circle gives
$$
                a\ge0,\qquad a'=2R(p-\langle N\cdot e\rangle).              \tag{2}
$$
Indeed subtract the angular centroid $C=\langle X\rangle$ from $X$ in $A$. Cauchy–Schwarz and the circle Wirtinger inequality give
$$
          e\cdot A=\langle(e\times(X-C))\cdot X_\theta\rangle
                       \le \langle |X_\theta|^2\rangle=R^2 .
$$
Differentiating and integrating by parts gives $A'=2R\langle N\rangle$. Equality in the area bound forces $X-C$ perpendicular to $e$ and $X_\theta=e\times(X-C)$.

On the unit sphere use normalized area $d\omega/(2\pi)$ and height $q(n)=e\cdot n$. The image $G_s$ of the open collar from $0$ to $s$ has normalized area $1+p(s)$ by injectivity. Among all sets with this area the cap $q<p(s)$ has smallest integral of $q$, because the values removed from that cap cannot exceed the values added. Its integral is $(p(s)^2-1)/2$. Hence the second deficit
$$
       d(s)=\int_{G_s} q\,\frac{d\omega}{2\pi}
                       +\frac{1-p(s)^2}{2}
$$
is nonnegative. This is the step using the whole annulus or the local sheet hypothesis. Its derivative satisfies the exact relation
$$
            d'=p'(\langle N\cdot e\rangle-p)=-\tfrac12 h\,a'.                \tag{3}
$$
Both deficits start at zero. In particular on an interval of nondecreasing $h$ beginning at the inlet,
$$
                W=a+\frac{2d}{h}\ge0,\qquad
                  W'=-\frac{2d h'}{h^2}\le0 .                              \tag{4}
$$
Here $W$ tends to zero at the inlet since $d\le 2\int_0^s p'\le 2s\,h(s)\max R$ there. This proves $a=d=0$ through that interval. On compact subintervals in the rest of the annulus $W'\le |h'/h|W$ propagates the zeros up to the other end.

Equality in (2) at each station gives round circles in planes perpendicular to $e$. Write
$$
               X=C(s)+R(s)v(\theta+\phi(s))
$$
using a positively oriented unit circle $v$ in $e^\perp$. The angle can be chosen continuously differentiable by using the point at $\theta=0$. Orthogonality gives $C'\cdot v'+R\phi'=0$ at all angles. Thus $\phi'=0$ and $C'$ is parallel to $e$. The unit meridian speed then gives (1), since strict convexity of $R$ puts $-1<p<1$ throughout. For the one-ended version the same argument applies wherever the open collar is one-to-one under the normal map and $-1<p<1$.

## 3. How much oscillation can be allowed?

Only a sequence of heights $\epsilon\downarrow0$ is needed with
$$
 \begin{split}
     h(\epsilon)&=\max_{[0,\epsilon]} h ,\\
 \epsilon^2 h(\epsilon)
    \exp\left(\int_\epsilon^{s_*} \big(-(\log h)'\big)_+\,ds\right)&\longrightarrow0
 \end{split}                                                               \tag{5}
$$
for one fixed interior $s_*$. Here the subscript $+$ denotes the positive part. In this application $h(0)=0$ since the normal is constant on the rim. From (2),
$$
       \int_0^\epsilon (a')_+\,ds
            \le 2\max R\int_0^\epsilon (1+p)\,ds
            \le (\max R)^2\epsilon^2 h(\epsilon).
$$
As $a\ge0$ and $a(0)=0$, the same bound holds for $\int_0^\epsilon(-a')_+$. Equation (3) gives $2d(\epsilon)\le h(\epsilon)\int_0^\epsilon(-a')_+$. Thus $W(\epsilon)\le 2(\max R)^2\epsilon^2 h(\epsilon)$. Using $W'\le (-(\log h)')_+W$ on the open interval gives the result by (5). For example, with $h\asymp s^\alpha$ an accumulated downward variation of $\log h$ up to $(\alpha+2-\eta)|\log\epsilon|+O(1)$ on this sequence is allowed for any fixed $\eta>0$.

## 4. Exact sheet count at a single mouth

For clarity the connection with the [winding obstruction](R940-the-winding-of-a-saddle-belt-controls-which-positive-caps-can-close-it-even-at-flat-points.md) works even without a second mouth or growth hypotheses. Use the same inward frame $T=X_s,\ E=X_\theta/R$ and put $m=\langle dN(T),E\rangle_{\mathbb R^3}$ and $n=\langle dN(E),E\rangle_{\mathbb R^3}$. Then the absolute local covering degree $\ell$ over the punctured neighborhood of the inlet normal satisfies
$$
                      \ell=1+\operatorname{wind}_\theta(n+i m).            \tag{6}
$$

Indeed on a thin collar the horizontal projection is a graph chart, and the normal map projected to the horizontal plane is a local diffeomorphism onto its image, reversing planar orientation since $K<0$. All rim labels map to the origin. As in the [inverse gradient covering argument](R940-a-strictly-convex-flat-tangent-loop-cannot-have-an-exterior-saddle-collar-for-any-metric.md), take an interior parallel avoiding the origin, then a small punctured disk below the minimum norm on that parallel. Properness over this disk gives a finite covering. There can be only finitely many interior preimages of the origin since any finite collection persists over sufficiently small nearby values. Thin the collar to exclude all of them. After decreasing the disk the covering is connected because a full thin neighborhood of the rim maps into it and every sheet component must approach the rim. Thus the preimage of a small centered circle is a regular simple generator of the annulus.

Traverse this generator so that its horizontal projection runs once positively around the planar center. The horizontal normal runs $\ell$ times positively around zero. Indeed the smaller normal radii are on the rim side, to the right in the projected physical annulus, and the map reverses orientation. Its derivative along the generator therefore also winds $\ell$ times.

The generator tangent in the frame $T,E$ has relative winding zero. To see this, the tangent of the projected simple curve turns once by the plane turning theorem, while the frame projection is uniformly close to $(-v(\theta),v'(\theta))$ on a thin collar and the angular label turns once. Thus the tangent field along the generator is homotopic among nonzero tangent fields to $E$. Applying horizontal projection of $dN$ preserves nonvanishing because we are in strict negative curvature close to the rim normal. The projected image of $E$ is the projection of $mT+nE$. It is homotopic through nonzero vectors to
$$
                          -m v(\theta)+n v'(\theta),
$$
again by closeness of the frames, uniformly relative to $\sqrt{m^2+n^2}$. In complex notation this is $i e^{i\theta}(n+i m)$ up to a constant phase. Its winding is $1+\operatorname{wind}_\theta(n+i m)$, proving (6) by homotopy along the negative collar.

With $2j$ radial stations the inward winding is $j$ by the linked calculation, so the normal has exactly $j+1$ sheets near the inlet. The two-ended annulus has room for only one. To use oppositely bending sectors for a closed construction, one must therefore change this return geometry, for example by inserting other curvature regions or changing the receiving mouth.

## 5. Quantitative tilt when the intrinsic curvature varies around a parallel

One can also measure the departure needed in a nonrotational replacement. Keep the two round flat tangent mouths and a global geodesic normal chart, but now allow
$$
           g=ds^2+J(s,\theta)^2d\theta^2,\qquad h=J_{ss}/J>0
$$
in the interior. Assume $J>0$ is $C^2$. Put $R(s)=\int J\,d\theta/(2\pi)$, $p=R'$, and use the length average $\langle\cdot\rangle_s$ with density $J/(2\pi R)$ on each circle. At the round mouths $p=-1,1$ respectively by their geodesic curvature. The preceding full normal sphere argument is unchanged since $p'=R\langle h\rangle_s$. Define $A$ by the same parameter-independent line integral and keep $a,d$ as before. Applying the area bound in constant-speed coordinates on each separate curve gives
$$
           a\ge0,\quad d\ge0,\quad
       a'=2R(p-\langle q\rangle_s),\qquad
       d'=R\langle h(q-p)\rangle_s ,
$$
where $q=N\cdot e$.

Choose any latitude in the interior and apply the following estimate separately from each end to that latitude. In the formulas for each side use arclength from that end, keeping the same angular orientation. Use a positive locally absolutely continuous majorant $h_0(s)\ge\max_\theta h(s,\theta)$, nondecreasing close to the chosen end. Put
$$
         V= (-(\log h_0)')_+,\qquad W=a+2d/h_0 .
$$
Then
$$
 \begin{split}
       W'&\le V W+2R(1+p)(1-\langle h\rangle_s/h_0),\\
       W(S)&\le I(S):=
             \int_0^S 2R(1+p)(1-\langle h\rangle_s/h_0)
                   \exp\left(\int_s^S V(v)\,dv\right)ds .
 \end{split}                                                               \tag{7}
$$
In fact $d'+h_0a'/2=R\langle(h-h_0)(q-p)\rangle_s$ and $q\ge-1$. The initial limit of $W$ is zero by $d\le 2\int_0^s R\langle h\rangle_u\,du$ and monotonicity of the majorant near that end.

Let $I_1,I_2$ be the two integrals to the chosen latitude and $H$ the larger of the two majorant values there. Write $\beta\in[0,\pi]$ for the angle between the two oriented mouth area vectors, using the same angular traversal at the two ends. At the chosen latitude, in terms of its $R,p$ from the first side,
$$
        2\left(R^2+\frac{1-p^2}{H}\right)
                  \big(1-\cos(\beta/2)\big)\le I_1+I_2 .                    \tag{8}
$$
Indeed the two area deficits use the same $A$, of norm at most $R^2$, with the two unit mouth directions $e_1,e_2$. Also both normal deficits have the form $(1-p^2)/2+e_i\cdot B$ with the same vector $B=\int_{G_s} n\,d\omega/(2\pi)$. The reversed side takes the opposite normal on the complementary set and the integral of the unit normal over the whole sphere is zero. Rearrangement in any height direction gives $|B|\le(1-p^2)/2$. Now $|e_1+e_2|=2\cos(\beta/2)$, giving (8) by adding the bounds on $W$. Reversing both area and normal conventions leaves the angle unchanged.

This estimate requires actual intrinsic curvature control. Small relative errors of first fundamental forms alone do not provide it.
