# The actual southern inverse needs only the scalar flux and a differentiable squared radius

Use the [height problem](R634-a-fixed-plane-domain-for-the-actual-southern-height.md) and [exact inverse](R634-reconstruction-from-the-southern-height-including-common-zeros.md) on their actual southern domains. For a solution satisfying the one nonnegative flux equality, the square root test is equivalent to $t\in C^1(G)$. When it passes, the joint zeros consist of precisely **three simple zeros of the lifted pair**, one on each of the three mirror rays ending at a negative normal height. The alternative consists of six simple branch points of the squared pair at which $t$ is not differentiable.

## A scalar holomorphic factor

Put $c=\sqrt{R'(t)}$, $P=\nabla\psi$, $h=JP$, $B=Dh$ and
$$
 Z=R(t)-|P|^2-c^2(t-|x|^2)-2ic\,x\cdot h .
$$
Here $t$ is Lipschitz on the closed domain. Indeed in the algebraic root formula, writing $t=y+s$, $y=|x|^2$, varying $y$ at fixed $|P|^2,x\cdot h$ changes $s$ by at most the change of $y$, by monotonicity of $R$ and of $-(x\cdot h)^2/s$. The other two arguments were estimated in the height proof. Thus $Z$ is Lipschitz. The zero set agrees with that of $\Xi$, since
$$
 |Z|=R(t)-|P|^2+c^2(t-y).
$$
Locally off it take either sign of $(l,f)$ as in the inverse. Then $Z=(l+ic f)^2$. In particular the substitution of $c$ for $\sqrt m$ preserves all winding numbers through a homotopy of positive coefficients, including on each nonzero boundary arc.

Use local oriented isothermal coordinates for the complex structure $B/c$, obtained from the positive Hessian metric. They are $C^{1,\alpha}$ with nonsingular derivative. Since $dl=df B$ off the zeros, $dl+ic\,df$ is complex linear. Hence
$$
 |\partial_{\bar z}Z|\le 2|l+ic f|\,|f|\,|\partial_{\bar z} c|\le C |Z|
$$
almost everywhere, including the zero set by the vanishing of weak gradients on level sets. Solve $\partial_{\bar z}v=(\partial_{\bar z}Z)/Z$ locally with the quotient set to zero on the zero set, using the Cauchy transform of a bounded compactly supported extension. Then $v$ is continuous and locally $W^{1,p}$ for every finite $p>1$, and $e^{-v}Z$ is holomorphic. Thus unless identically zero the zeros are isolated with positive integer index. At a simple zero $|Z|$ has a nonzero absolute-linear leading term in each direction.

## Boundary degree and parity

The flux condition supplies the true $P_b$ and $t=w_R^2$ on the boundary. On the first mirror sector $z=p\cdot N_b$ starts positive and ends negative. At every possible zero the [true clearance test](R634-exactly-six-normal-height-crossings-at-either-physical-turn.md) gives $z_\theta<0$, since $|a\cdot N_b-|a|u_R|=|a|u_R<.041<.10374$ there at the turn, with strict margin on nearby cuts. In particular it has exactly one simple zero in this sector. From there to the second mirror
$$
 (f_b)_\theta=w_R(-u_R p\cdot U_b+Q_b z)<0 ,
$$
and $f_b$ is zero at the second mirror by reflection. Consequently $f_b>0$ at the zero of $z$. In the reflected sector $f_b<0$ at the increasing crossing. Threefold rotation repeats these two sectors. It follows that $l_b+ic f_b$ is nowhere zero and winds positively three times by counting crossings of the positive imaginary ray. Thus $Z$ has degree six and no boundary zeros.

At the origin $P=0$ by threefold symmetry and uniqueness, so $t=0$, $Z=1$. All zeros therefore occur in triples with the same index within each triple. The index sum six leaves only two triples of simple zeros or a single triple of double zeros. At a simple zero $|Z|$ cannot be differentiable. If $t$ is differentiable there, the displayed expression for $|Z|$ is differentiable, a contradiction. With only even indices there is a global square root on this disk, uniquely signed by the connected nonvanishing rim. The same holds for $\Xi$ by the homotopy, with the prescribed sign. The inverse proves the converse, including smoothness of $t$.

Finally the height is invariant under the mirror in the projected angular plane (the negative of the corresponding spatial reflection on the horizontal plane). This follows from the invariant scalar equation, domain and data by uniqueness. Accordingly $x\cdot h$ is odd, and the signed pair has $l$ even and $f$ odd by the boundary values and uniqueness of continuation of the square root off its finite zeros. Each of the three rays ending with $l_b<0$ thus contains a joint zero as $l(0)=1$. This accounts for the entire triple. At each zero $|l+ic f|$ is comparable to distance by the holomorphic factor, so smoothness gives invertible real derivative.

No boundary angular reparametrization or spatial nondegeneracy check remains once the flux and differentiability conditions hold. Establishing those conditions and existence of the scalar solution is still required.
