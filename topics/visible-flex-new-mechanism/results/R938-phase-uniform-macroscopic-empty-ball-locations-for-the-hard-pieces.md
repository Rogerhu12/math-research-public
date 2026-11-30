# The phase-uniform location of an empty ball on the marked half-disk shell

Consider the fixed R938 half-disk, wider stationary side and three bottom marks. Use any smooth completed moving annulus of this material for which the moving image at every phase is the rigid rotation of the phase-zero moving image about the vertical axis. The phase-zero diameter is $D_0$, the source and target diameters in an ordered displacement comparison are $D_s,D_t$, and the required reach is $\tau=D_0/10$. Write $\rho=3D_0/10$. The moving annulus can have arbitrary extent. The following restrictions require only its pure rotation law, the fixed pieces, and the qualification of the putative completed sphere.

## Diameters and orientation

Let $h$ be the actual maximum mark depth, the recorded binary value of $0.000025$. The three mark disks are disjoint. The comparison of an actual phase with the rigid rotation of phase zero is exact on its moving part, the circular side, and the top flange. At every common horizontal position in the bottom disk the two heights differ by at most $h$, since each belongs to the same interval of width $h$. This pointwise correspondence works both ways. Hence the Hausdorff distance of these two entire images is at most $h$, and $D_s,D_t\leq D_0+2h$ for any phases, including a reverse comparison.

Write $S=\operatorname{fl}(0.4)$ and $c=\operatorname{fl}(0.003)$ for the fixed parallel radius and rounding coefficient. At side parameter $\theta=\pi/6$ the circular belt is absent and the meridional curvature radius is $S+c\sqrt2$. Thus $\tau\leq S+c\sqrt2$, implying $D_0<4.05$. The equatorial circle has radius $R_e\geq \operatorname{fl}(1.371)+S+2c$, so $D_0\geq 2R_e>3.54$. In the prescribed orientation the normal on this equator is radial outward. If this were inward for the bounded component of the completed sphere, the two inner-ball centers at opposite equatorial points would be separated by $2R_e+2\tau$. Since their entire open balls are inside, taking limits gives $D_0\geq2R_e+4\tau$. This contradicts $0.6D_0<0.6(4.05)<2R_e$. The specified stationary normal and its continuation across the connected oriented sphere are outward. In particular the Enneper disk uses $(-2r\cos\phi,2r\sin\phi,1-r^2)/(1+r^2)$.

## Two necessary branches

For any true source point $W$ the distance to every stationary inner-ball center $S_i$ is at most $D_s-\tau$. Indeed an interior sample and $W$ both lie in the closure of the bounded body, whose diameter equals its boundary diameter. This equality follows by extending the line of a maximizing pair to its extreme intersections with the boundary. Take the farthest points of the interior ball from $W$ and approach their boundary. The stationary source condition covers the full circle corresponding to any one latitude.

Suppose $W$ is at least $\rho$ from the complete target surface. The open ball centered at $W$ of radius $\rho$ is connected and disjoint from the target surface. It therefore lies wholly in one of its two complementary components. If it lies outside, every target inner rolling ball is disjoint from it. If it lies inside, it is disjoint from every exterior rolling ball and lies within the target body. For every true target hard point $P$ of outward normal $n$ the necessary conditions are consequently

$$
\begin{array}{ll}
\text{outside:}& |W-(P-\tau n)|\geq\rho+\tau,\\[2pt]
\text{inside:}& |W-(P+\tau n)|\geq\rho+\tau,\quad |W-P|\leq D_t-\rho .
\end{array}
$$

A positive-distance witness must lie in the moving part. The target contains the rotated copy of that same physical moving point, of the same height and horizontal radius $R_W$. Its horizontal chord is at most $2R_W$ for every phase difference. Hence $2R_W\geq\rho$ in either branch. This necessary condition also removes the apparent freedom of points on the rotation axis.

The tests in each branch are joint for a **single** point $W$. Rotate coordinates by the target phase. The target Enneper disk then has its original orientation. The source constraints used below are invariant under this rotation because they involve only complete stationary concentric circles. The target restrictions use only this hard disk and unmarked stationary circles. Reflection in either vertical coordinate plane preserves both selected sets and the selected normals. It suffices to use $x,y\geq0$ and arbitrary $z$. This reduction covers every ordered phase pair and uses neither a yaw grid nor a continuous diameter bound from an earlier seed.

## Enclosures for the public search

The source condition on the top rim alone puts $x,y<5$ and $-7<z<5$. The fourth search coordinate is $3.54\leq D_0\leq4.05$. The directed tests use $D_0+2h$ in the two different phase upper bounds above, and use exactly $0.1D_0$ and $0.3D_0$ for the ball radii. For any stationary offset circle of radius $r$ and height $z_c$, the nearest and farthest squared distances from $W$ are $(\sqrt{x^2+y^2}\mp r)^2+(z-z_c)^2$. For a reflected orbit of a selected Enneper offset point the two horizontal absolute coordinate differences give the nearest distance and the two sums give the farthest. The disk test points have rational radius and rational sine and cosine. The short true extension is used only through $r=503/1000$, which satisfies $r+r^3/3<1/2+1/24+1/200$.

For the 17 side circles take $\tan(\theta/2)=j/(16-j)$, including both poles by continuity. The vertical rounding integral is in $[0,22/7]$ and at the bottom belongs to $[2,22/7]$, since $\sin\theta\leq\sqrt{\sin\theta}\leq1$. The exact drop lies between zero and $1/32$, and equals the appropriate endpoint outside the equatorial belt. The radial belt contribution is between zero and $1/1000$. To see its upper bound, put $l=1/16$, $w_0=\sqrt{1-l^2}$, $a=2w_0$, $b=35(1/32)/(32l)$. In the belt the auxiliary variable $e=(l^2-\cos^2\theta)/(\sin\theta+w_0)$ satisfies $0\leq e<l^2/1.9$. The parenthesis $a^3/4+e(3a^2/5+e(a/2+e/7))$ is below $2.01$. The full term is therefore at most $b l^2\,2.01/(1.9)^4<1/1000$. The sampled bottom circles have radii from $1/4$ to $5/4$ and avoid all three marked disks.

The public kernel splits closed boxes with integer dyadic endpoints and keeps outward bounds on every distance. A strict violation of one necessary inequality excludes the entire box in that branch. A box strictly meeting these selected inequalities supplies a location for a proposed spatial lobe. It does not give a surface, a normal at $W$, or clearance from the unexamined parts of the hard or moving pieces. Unresolved and unvisited boxes are retained with their actual domains. An exclusion of the entire macro condition requires complete exclusion in **both** branches.
