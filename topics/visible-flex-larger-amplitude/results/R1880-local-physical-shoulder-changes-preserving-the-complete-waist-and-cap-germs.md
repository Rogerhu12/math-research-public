# Local changes of the physical shoulder mother with the full waist and cap germs fixed

**Status: proved for the R1808 meridian.** The material shoulder between $x=0$ and $x=16/5$ admits infinitely many smooth changes of its generating profile that preserve the original meridian on open neighborhoods of both ends. Both marked isometric end immersions retain the very same waist and cap there, including their positions and all jets. The change can be prescribed on one compact interior interval and compensated on a second, arbitrarily prescribed disjoint open interval of the shoulder. The first construction below uses four scalar corrections to an arbitrary small potential change. The second construction requires two corrections for arbitrary small compact meridian-coordinate changes and automatically preserves the material altitude primitive.

Keep the actual constants $L$, $b=.004$ and the original tilt parameter $d$ in both copies when comparing germs. The common intrinsic metric of the two end immersions on the free material annulus is allowed to change. No intervening isometric annulus follows from the endpoint-pair construction alone.

## Potential transfer with four controls

Write $P(x)$ for the odd mother potential, $r$ for its horizontal radius, $h$ for its bending amplitude and $z$ for its axial height. Put $u=-r'/r$, $w=u+P/2$, $a=\log r$, $c=\log h$. In the coordinates of R1600 and R1736,
$$
 w'=3P^2/4+wP-w^2,\qquad a'=-w+P/2,\qquad c'=-2P,\qquad z'=L e^{2a}.
$$
The incoming Cauchy values are those of the original positive-radius branch. If a perturbed $P$ is identical to the original near the exit and these four states at $x=16/5$ coincide, uniqueness restores every state in an open exit neighborhood and beyond. The same applies at the incoming end by construction.

Let $M(x)$ be the state derivative of the right side. Its nonzero entries are $M_{11}=P-2w$, $M_{21}=-1$ and $M_{42}=2Lr^2$. A potential variation enters through the column $v=(3P/2+w,1/2,-2,0)^T$. Writing $\Phi$ for the homogeneous transition matrix, the derivative of the exit state is integration against the column $\Phi(16/5,x)v(x)$. These four analytic weight functions are independent on every nonempty open shoulder interval. To see this, evaluate successive derivatives of $\Phi(0,x)v(x)$ at zero using the recursion $v\mapsto v'-Mv$. If $p=P'(0)$, the first four columns obtained at zero are
$$
 (0,1/2,-2,0),\quad(3p/2,0,0,-L),\quad
 (0,3p,0,0),\quad(3P'''(0)/2-3p^2,0,0,-10Lp).
$$
Here $w(0)=P(0)=0$, $(r^2)'=(P-2w)r^2$ and $w'''(0)=3p^2/2$. The determinant from the two odd columns in their $w,z$ coordinates is $L(3P'''(0)/2-18p^2)$. On the actual first selected R1736 mother,
$$
 p=\alpha=.010273062979929339\ldots,\qquad
 P'''(0)=6(.5704\cdot1.4375+\beta-4\alpha/3)>4.8
$$
with $\beta=-.0014604577983964\ldots$. These identities follow from the stored potential in $T=\tanh x$; its original cubic coefficient is $.5704\cdot1.4375$. Thus the four columns are independent. A linear dependence on any interior interval would extend analytically through zero. The fixed invertible transport from zero to $16/5$ preserves the conclusion.

Choose four distinct points in the desired compensation interval where the transported columns span $\mathbb R^4$. Small smooth integral-one bumps about them still give independent integrals. The ordinary finite-dimensional implicit function theorem, with any sufficiently small prescribed perturbation as parameter, adjusts their four real coefficients to restore the exit states exactly. Dependence on any smooth finite-parameter prescribed family is smooth. Equivalently one may apply the theorem with a Banach space of compactly supported $C^k$ perturbations as parameter for any adequate finite $k$. Smooth input and bumps give smooth physical meridians.

## A two-control physical deformation

Write $G=1/r$, $V=P^2-P'/2$. The actual positive functions obey
$$
 G''=VG,\qquad h''=4Vh,\qquad z'=L/G^2.
$$
Take a smooth orientation-preserving $\psi$ equal to the identity outside the two interior change intervals. Define
$$
 G_\psi={G\circ\psi\over\sqrt{\psi'}},\qquad
 z_\psi=z\circ\psi,\qquad
 V_\psi=(\psi')^2 V\circ\psi-\tfrac12\{\psi,x\},
$$
where $\{\psi,x\}=\psi'''/\psi'-3(\psi''/\psi')^2/2$. Direct differentiation gives $G_\psi''=V_\psi G_\psi$ and $z_\psi'=L/G_\psi^2$. In particular all incoming and outgoing values of $G,G',z$ are already restored. Let $h_\psi$ solve $h_\psi''=4V_\psi h_\psi$ with the original incoming Cauchy data. It stays positive on the compact shoulder under sufficiently small $C^3$ changes. Only the exit values $h_\psi,h_\psi'$ remain to be matched. The resulting actual potential is $P_\psi=-h_\psi'/(2h_\psi)$. This changes the spatial radius at a given material altitude by the factor $\sqrt{\psi'}$.

To see that the last two exit conditions are independently controllable on any interior open interval, compare $h_\psi$ with $\widetilde h=(h\circ\psi)/\sqrt{\psi'}$. The latter has original end jets and satisfies
$$
 \widetilde h''-4V_\psi\widetilde h=\tfrac32\{\psi,x\}\widetilde h.
$$
At $\psi=x+\epsilon\xi$, variation of constants therefore gives the exit difference in invertible linear coordinates as the two integrals of $\xi'''h^2$ and $\xi'''h h_2$, up to a common nonzero constant. Here $h_2$ is a second solution of $h_2''=4Vh_2$ with nonzero Wronskian. If these functionals on compact test functions were dependent on an open interval, some nonzero solution $k$ would satisfy $(hk)'''=0$ there. By analyticity it holds on the entire connected meridian. Set $f=hk$. Products of solutions of $y''=4Vy$ satisfy
$$
 f'''=16V f'+8V'f.
$$
It follows that $Vf^2$ is constant. The actual meridian has $V(0)=-p/2<0$ and $V(x)\to .5704^2>0$ as $x\to+\infty$. The constant must be zero, forcing $k$ to vanish identically. This contradiction proves the asserted rank. Two sufficiently localized smooth test functions accordingly restore both exit conditions by the implicit function theorem. Compact perturbations prescribed independently on the first interval retain their values there.

## Isometric end pair, total curvature and scope

For either new meridian let $X=r e_r+ze_z$ and
$$
 Y=r h\cos(2q)e_r-\tfrac12rh\sin(2q)e_q+
       h w\cos(2q)e_z/L .
$$
The angular diagonal and the mixed symmetric coefficient of $dX\cdot dY$ vanish by $r'=-ur$, $z'=Lr^2$, $h'=-2Ph$, and $w=u+P/2$. The remaining diagonal is proportional to $u(u+2P)+w'-2Pw=0$. Thus $X+.332Y$ and $X-.332Y$ have exactly the same three Gram components for this new physical mother. Applying the same R1808 constant boost preserves that equality. Reflecting the compact perturbation to the southern shoulder leaves the original smooth equatorial and polar neighborhoods intact. The two pieces outside the free annuli remain the original marked physical surfaces at the same $d$.

For the additional requirement of equal total mean curvature at the two ends, a fixed $d$ imposes an additional scalar condition. One can instead keep $b=.004$ and use R1808, which gives $.629\,10^{-6}<J(0,.004)<.754\,10^{-6}$ and $-.357<J_d<-.113$ on $0\le d\le8\,10^{-6}$ for the original total mean-curvature difference $J$. Thus $J(1.76\,10^{-6},.004)>(.629-.357\cdot1.76)10^{-6}>0$ and $J(6.68\,10^{-6},.004)<(.754-.113\cdot6.68)10^{-6}<0$. The change in the total mean-curvature difference is supported in the two compact shoulders and is continuous in the $C^2$ immersion norm as long as the original immersions are regular. The two signs therefore persist under sufficiently small perturbation. The intermediate value theorem gives a balanced value for each new pair, using that same parameter in both end immersions and both protected pieces. This statement does not identify the new value with a particular binary representative. The original zero is simple. Signs on arbitrarily close sides of it also persist under appropriately small perturbations.

The accompanying annulus experiment on the unchanged mother used the measured R1872 boundary and a spherical frame, giving the geometric setting for these controls. The first word kept a regular projected branch and reduced the angular mismatch to $.0951$ on an independent mesh. The second word found a branch violation on its separate validation mesh. These are finite computations on the original mother and impose no obstruction on the new meridians proved above.
