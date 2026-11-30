# R938. Complete hard-end meridians with a radius margin

Use the fixed material of R924 and the length $L=47/40$ of R917. On an open material-angle interval containing $\phi=\pi/2$ the entire first shoulder can be immersed with $g_{ss}=1$, with the two actual open Enneper collars, and with normal-ball radius $3/25$ for **every ordered pair on each complete meridian**, including pairs in different turning planes. The construction works at the genuine tilted end in three-dimensional space. The angular and mixed components of the target metric, balls comparing distinct material angles, and completion around the complementary angles are outstanding.

## 1. A spatial displacement equation

Write $P_i,T_i$ for endpoint positions and outward-in-material unit velocities, $i=0,1$, and $d=P_1-P_0$. For $|v|=1$ put
$$
 \theta_i=\arccos(v\cdot T_i),\quad q_i=\tan(\theta_i/2),\quad
 S_R(v)=d\cdot v+R\sum_i(\theta_i-\sin\theta_i).
$$
A unit-speed curve with these data and curvature at most $1/R$ satisfies $S_R(v)\le L$ whenever $R(\theta_0+\theta_1)\le L$. Indeed the angle of its tangent to $v$ can decrease from either endpoint at rate at most $1/R$. Integrate $1-v\cdot T$ on the two disjoint endpoint intervals.

Conversely suppose $\max S_R=L$ occurs away from $v=\pm T_i$, and $\ell=L-R(\theta_0+\theta_1)>0$. The two vector components of stationarity and the scalar value give
$$
  d=R\sum_i q_i(T_i+v)+\ell v .
$$
Turn the unit tangent along its minor great circle from $T_0$ to $v$ at angular speed $1/R$, use constant tangent $v$ for length $\ell$, then turn from $v$ to $T_1$ at the same speed. Integration gives exactly the displayed displacement. The two circular arcs may have different binormals. For $e_i=(T_i-(T_i\cdot v)v)/\sin\theta_i$ the sphere Hessian at a match is
$$
 \nabla^2 S_R=-\ell I-R\sum_i q_i(I-e_i\otimes e_i).
$$
This follows by differentiating the scalar function of $v\cdot T_i$ with derivative $-q_i$, and using $d\cdot v=\ell+R\sum\sin\theta_i$. Thus the displacement equations have invertible derivative in the two coordinates of $v$ and $R$. In scalar-and-tangential coordinates the top row is $(0,\sum_i(\theta_i-\sin\theta_i))$ and the two-by-two tangential block is the displayed Hessian. Changing from those three residuals to Cartesian displacement multiplies by an invertible matrix at the root.

## 2. Strict bracket at the actual lower axis

Use $r_l+r_l^3/3=3/4+(3/4)^3/3+1/200,\ r_-=1/32-1/2048,\ \lambda=(6/5)/(1/32+(1/32)^3)$. Let $c=(1-(1/32)^2)/(1+(1/32)^2)$, $b=2(1/32)/(1+(1/32)^2)$. At $\pi/2$ the two points and directions are
$$
 \begin{split}
 P_0&=(0,r_l-r_l^3/3,-r_l^2),\\
 P_1&=(-\lambda b r_-^2,\lambda(r_--r_-^3/3),4/25-\lambda c r_-^2),\\
 T_0&=(0,1-r_l^2,-2r_l)/(1+r_l^2),\\
 T_1&=(-2b r_-,1-r_-^2,-2c r_-)/(1+r_-^2).
 \end{split}
$$
The monotone cubic brackets $r_l$ between .75319 and .75320. Substitution gives $.5689<d_y<.5691,\ .6910<d_z<.6912,\ |d_x|<.003,\ |(T_1)_x|<.004$, $ .27<(T_0)_y<.28,\ .959<-(T_0)_z<.963$, and $.060<-(T_1)_z<.062$.

A comparison curve in $yz$ uses $D=(d_y,d_z)$, $T_0$ and the normalized $yz$-projection of $T_1$. With $t_\alpha=(\cos\alpha,\sin\alpha)$, $n_\alpha=(-\sin\alpha,\cos\alpha)$, the endpoint angles satisfy $-1.30<\alpha<-1.28,\ -.063<\beta<-.059$. Set $r=1/8,\ w=D-r(n_\alpha+n_\beta)$. Its entries lie in $(.440,.444)$ and $(.530,.535)$; $.68<|w|<.70$. Define $\gamma=\arg w+\arcsin(2r/|w|)$ and $h=(|w|^2-4r^2)^{1/2}$. Then $.86<\gamma<1.27,\ .63<h<.654$. Turn left from $\alpha$ to $\gamma$, go straight a distance $h$, and turn right to $\beta$. The displacement is $r(n_\alpha+n_\beta)-2r n_\gamma+h t_\gamma=D$. Its length lies between .99 and $.654+(2(1.27)+1.30+.063)/8<1.145$. Both terminal estimates in §1 apply for every **spatial** $v$ at $R=.123$ since $2\pi R<.99$. Changing back to the actual $d,T_1$ costs at most $.003+2(.123)(.005)$, using the spherical triangle inequality and $|(x-\sin x)'|\le2$. Hence $\max S_{.123}<1.15$.

At $R=.15$ take $v=(0,7/25,24/25)$. The same endpoint bounds give $d\cdot v>.8225,\ T_0\cdot v<-.842,\ T_1\cdot v<.2224$, so $\theta_0>2.57,\ \sin\theta_0<.54,\ \theta_1>1.34$ and $S_{.15}>.8225+.15(2.57-.54+1.34-1)>L$. These are bounds from the displayed endpoint data. Specifically the cubic at the two quoted $r_l$ bounds straddles its target; substitution bounds the four components of $d$ and $T_i$ used above. Normalize the projected terminal direction by the positive $\sqrt{1-(T_1)_x^2}$. The differences $-\alpha,-\beta,\arg w$ are in the first quadrant, so comparing $z/y$ to $\sin t/\cos t$ at each displayed endpoint bounds their arguments. Likewise $2r/|w|<.25/.68<\sin(.38)$; use $\cos(2.57)>-.842$ and $\cos(1.34)>.2224$ for the upper-radius test. These scalar checks require only rational arithmetic, squaring positive quantities, and the alternating sine and cosine series (through power 24 with the next term as remainder suffices on $[0,2.57]$). The first quadrant direction normalization, and the strict displacement bound, compare only the $yz$ **surrogate**. The actual $x$ displacement and actual tilted tangent are both restored before bracketing the true support value.

The maximum is continuous in $R$, giving an $R\in(.123,.15)$ at level $L$. At $v=-T_0$, $d\cdot v<.515$, $-T_0\cdot T_1\in(-.35,-.29)$, so $S_R<.515+.15(\pi+2-.93)<L$. At $-T_1$, $d\cdot v<-.50$ and the total angular loss is at most $2\pi$. At either $+T_i$, $d\cdot v<.57$ and the loss is at most $\pi$. Thus every maximizer at this level is regular. The triangle inequality applied to the antipode gives $\theta_0+\theta_1\le2\pi-\angle(T_0,T_1)<2\pi-1$. In particular $\ell>L-.15(2\pi-1)>.38$. This leaves a strict margin in the inverse function theorem and in the distance between the turns.

## 3. The two original open collars and all six endpoint traces

Fix $\delta>0$ smaller than the width of each matched Enneper collar. First trace the prescribed meridians in unit material arclength from 0 to $\delta$ and from $L-\delta$ to $L$. Apply the trial construction of §1 to the inner endpoints and their actual tangents with central length $L-2\delta$. It is defined for nearby directions and radii even before closure. Attach the terminal tangent germ by translation during the integration. The raw tangent is continuous with bounded piecewise first derivative. The true hard germs have $|T_s|\le2$ there, as follows by differentiating their Enneper formulas (the tilted one has the additional factor $1/\lambda$). The turns have $|T_s|=1/R$.

Convolve the extended tangent with a smooth symmetric nonnegative kernel of mass one supported in $[-h,h]$. Blend to the original germ on each true hard collar by a smooth cutoff which is zero up to $\delta/3$ from the hard endpoint and one after $2\delta/3$. Normalize the resulting nonzero vector pointwise and integrate it from the fixed left world point. The error before normalization is $O(h)$. The derivative bound before normalization is $\max(2,1/R)+O(h/\delta)$ since convolution preserves a Lipschitz bound. After normalization divide this by $1-O(h)$. For $\delta$ small and then $h\ll\delta^2$ the resulting curvature can be kept below $1/.122$.

The integrated displacement and its derivatives in the two direction coordinates and radius tend to those of §1. To see the derivative statement, partition the raw curve at its finitely many smooth moving breakpoints. Parameter derivatives are uniformly bounded on each piece. Moving-limit terms in the derivative of its integral cancel by continuity; convolution takes bounded averages of these same derivatives away from and across the joins. The normalization is smooth near unit vectors. Removing strips of vanishing measure around the joins gives uniform convergence of the integrated derivatives on a compact parameter neighborhood. The two hard-germ lengths vanish with $\delta$. Invertibility in §1 therefore gives a nearby exact closure. The same choices of $\delta,h$ and one branch work on an open interval of actual $\phi$ by smooth dependence and the inverse function theorem. The final position and tangent agree with both prescribed Enneper worlds on open material collars. Differentiating there gives the true positions, $s,\phi,ss,s\phi,\phi\phi$ derivatives, and changing from $s$ to the prescribed material clock uses its actual first and second derivatives. Everywhere on the bridge $|Y_s|=1$; the target material has not been changed.

## 4. Both source orders along every entire meridian

On the reference piecewise circle–straight–circle curve, any pair in one turn together with its adjacent straight segment satisfies
$$
 2R\,|\Pi^\perp_{T(p)}(q-p)|\le |q-p|^2 .
$$
For completeness choose the source tangent as the first axis in the turn plane and orient so all intermediate tangent angles vary between 0 and $u<\pi$. Their arclength measure in angle is $R\,d\theta$ plus a possible positive atom from the straight tangent, including an atom at the starting angle in reversed order. Write the chord as $a+w$ with $a=R(\sin u,1-\cos u)$, and $w$ the positive combination of intermediate unit tangents. For the inward normal $e_2$, $|a-Re_2|=R$ and $(a-Re_2)\cdot t_\theta=R\sin(u-\theta)\ge0$. For the opposite normal $e_2\cdot(a+w)\ge0$. Reflection treats the other turning sense, and reversing arclength treats the other source. The full perpendicular projection has this same magnitude because the chord is planar. For a pair belonging to opposite turns the common $v$-projection between the points is $\ell+R\sin u_0+R\sin u_1\ge\ell>.38>2(.12)$, with $u_i$ the remaining angular lengths to the straight. Every reference pair is thus separated and has a strict reserve at $\tau=.12$ away from the parameter diagonal.

After smoothing, all pairs with small arclength gap $\sigma$ have chord length at least $\sigma(1-K\sigma/2)$ and perpendicular source projection at most $K\sigma^2/2$, where $K\le1/.122$. Thus $(1-K\sigma/2)^2>.12K$ suffices and holds on a uniform diagonal neighborhood. On its compact complement, the old strict reserve and uniform $C^1$ convergence ensure both signs and orders remain valid. Shrinking the angular interval preserves the same strict bounds. These estimates apply to every ambient unit normal perpendicular to the source tangent.

## 5. Immersion of the whole angular sector

The reference meridian is embedded by the estimates in §4. An angular family can be arranged to be everywhere immersive on a sufficiently small full-length strip. Here are details to avoid assuming that solving the displacement equation automatically achieves transverse rank. Write $Y(s,\phi)$ for the smoothed solution above, $T=Y_s(s,\pi/2)$, and $W$ for smooth vector fields supported in the interior away from slightly shorter true collars. The first length variation is $I(W)=-\int T'\cdot W$. There are two disjoint interior subarcs on which $T'\ne0$. At each interior $s$ one can prescribe $W(s)$ freely and impose $I(W)=0$, by subtracting a multiple of a bump times $T'$ in a disjoint curved subarc. On the open hard collars transverse rank is already positive from the Enneper formula. Compactness on their complement gives finitely many such $W_j$ whose evaluations span the normal plane there.

For $W=\sum p_j W_j$, the section $s\mapsto\Pi_T^\perp(Y_\phi+W)$ has no zero for arbitrarily small choices of $p$. In each trivialization its value is a submersion in the $p$ variables along possible zeros. Its zero set has dimension $\dim p-1$ in the joint $(p,s)$ space, so its projection has Lebesgue measure zero. Small $p$ preserves transverse rank on the remaining collar portions. Realize this variation by adding $(\phi-\pi/2)W+\xi U$ to the physical curve, where $U$ is an interior bump with $I(U)\ne0$. Solve its length equal to $L$ for $\xi(\phi)$ and normalize by true cumulative arclength. Then $\xi(\pi/2)=\xi'(\pi/2)=0$, and the tangential reparametrization leaves the chosen transverse normal component unchanged. The two open end germs remain exactly registered because their speed is one and the total length is $L$. On a smaller sector, transverse rank and the strict pair estimates persist. If distinct points on strips of widths tending to zero could have equal images, the limiting pair would lie on the embedded reference meridian. Compactness then brings the pair into one local immersion chart, contradicting local injectivity. Hence one such sector is embedded.

Reflection $y\mapsto-y$ in the actual physical world corresponds to $\phi\mapsto-\phi$ on **both** Enneper germs, since the terminal tilt is about the $y$ axis and the original Enneper $x,z$ components are even in $\phi$. Reflection therefore supplies a second full-length sector around $-\pi/2$. The two results do not grant a ball estimate between the sectors.

The remaining terms $Y_s\cdot Y_\phi$ and $|Y_\phi|^2-D(s)^2$ have to be solved together in the fixed material. Cross-angle normal balls, the complementary angular interval, the other shoulders, and a qualifying motion of the whole shell require further work.