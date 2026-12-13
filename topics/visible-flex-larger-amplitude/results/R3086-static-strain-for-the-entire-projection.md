# R3086. A single static strain correction for all thirteen-position motions

**Proved on the actual R2698 sphere.** There is a single linear strain problem, independent of the moving time, for decreasing the transfer allowance in R3074. Its uniform nonlinear conversion error can be kept below $.006$ ppb without controlling the second derivatives of its unknown. The three-vector unknown may have a normal component. This applies simultaneously to every choice of moving bodies in R3082.

Use $x=A_1(p)$, $U=dA_1$, the second spatial derivatives $H$ in any regular coordinates, $n=n_1$, $S=D^2\rho_1(x)$ and the six-distance ray $N$ of R3058. Choose a spatial $C^2$ field $Z$ along the initial sphere, measured in world length units, satisfying
$$
 |W+Z|\le D=2\cdot10^{-7},\qquad
 \|dZ\|_{g_1}\le L=1.2\cdot10^{-6}.
$$
For $g_1$-unit $\xi$ put $v=U\xi$, $h=n\cdot(W+Z)$. Form the directional price
$$
 T_Z=2\cdot10^9\big(v\cdot dZ\,\xi+h\,n\cdot H(\xi,\xi)\big). \tag{1}
$$
Require $-25\le l\le T_Z\le u\le25$ at all labels and directions. These are affine matrix inequalities in $Z,dZ,l,u$ after multiplication by the initial Gram. One can minimize $u-l$ on a fixed spline space. The normal component alone drops out of the variation in (1), since $n\cdot H(\xi,\xi)=-v\cdot dn\,\xi$. The formulation avoids differentiating a normal twice to restrict the dictionary to tangent fields.

Take $\alpha=1-s$ and define $\psi_s$ by
$$
 A_s(\psi_s(p))=x+\alpha Z(p)-\nu N(x),\qquad
 |\nu|\le2\alpha D .
$$
Then for every $s$ the nonlinear relative error of $\psi_s^*g_s$ on this direction, in ppb, differs from $\alpha T_Z$ by less than $.0057$. Dilating by squared factor $(1+\alpha(l+u)10^{-9}/2)^{-1}$ gives cost below $(u-l)/2+.0058$ ppb. In particular a width at most $28.5$ suffices to improve the certified R3074 allowance. This implication does not assume that such a width has been attained.

**Proof of the nonlinear bound.** R3058 gives $|N-n|<10^{-25}$, $\|DN-S\|<10^{-9}$ and $|n_s(p)-n|\le1.01\cdot10^{-7}\alpha$. At $y=x+\alpha Z$, distance from $A_s(p)$ is at most $\alpha D$. On the search segment the gradient of $\rho_s$ is within $2\cdot10^{-6}$ of $N$ by the R3030 Hessian bound 3.024. Thus the ray derivative is at most $-(1-3\cdot10^{-12})$. There is a unique root, with $|\nu|\le1.000001\alpha D$. Taylor expansion at $A_s(p)$ followed by the ray estimate gives
$$
 |\nu-\alpha h|
 \le\alpha^2(1.512D^2+1.01\cdot10^{-7}D)+4\cdot10^{-12}\alpha D
 <8.1\cdot10^{-14}
$$
and the actual foot normal $n'$ differs from $N$ by less than $1.32\cdot10^{-6}$, using $(1+1.000001)D$ in the spatial estimate.

Write $P=I-NN^T$ and $w=v+\alpha dZ\,\xi-\nu DN\,v$. The exact squared speed is
$$
 |Pw|^2+\left(\frac{n'\cdot Pw}{n'\cdot N}\right)^2 .
$$
Indeed the missing component is determined by tangency. The second term lies between zero and $1.75\cdot10^{-12}$. In the first square, $|Pv-v|<10^{-25}$ and $|P(w-v)|<1.806\cdot10^{-6}$. Replacing the linear contribution of $\nu DN$ by that of $\alpha h S$ costs at most
$$
 2(3.025)(8.1\cdot10^{-14})+2D\cdot10^{-9}<4.91\cdot10^{-13}.
$$
The square of the remaining increment, the projection onto $N^\perp$ in the linear term and the extra normal square thus give total error below $5.7\cdot10^{-12}$. Here $v^TSv=-n\cdot H(\xi,\xi)$ as in R3058. This proves the conversion bound for (1), also proving nonsingularity from the lower speed bound. The implicit root and covering argument of R3030 gives an actual family of diffeomorphisms continuous in spatial $C^2$.

Compose the moving maps with these labels and apply the dilation. At $s=1$ neither operation changes any label or image, so the entire R3085 arc, all thirteen prescribed maps, and both end maps of the rational R3082 version persist. Reach everywhere remains above $.3307(1-2\cdot10^{-8})>.1D'_0$. The pre-transport bound $16.201$ ppb of R3054 and R3085 gives the explicit whole-time price
$$
 16.207+(u-l)/2\quad\text{ppb}
$$
by multiplication of relative factors. The same single choice of $Z$ can be used on every refinement level. The control problem for the interiors of the time pieces remains separate.
