# R4327. Removing the first slow error on a compact common wave

Fix a material metric $G$, use its covariant derivative, and write $\mathcal S V=\nabla V+(\nabla V)^t$ for covectors. Take a phase coordinate $x$ whose level lines are geodesics. Thus with $g=dx$ write $\nabla g=g\otimes p+p\otimes g$. For instance $G=a^2dx^2+dy^2$ gives $p=(-a_x/(2a),-a_y/a)$. Write pairs and triples in these coordinates, without normalization. Given forms $K,K_0$ and real envelopes $A,A_0$ put
$$
 AK-A_0K_0=(\alpha,\beta,\delta),\quad B=(\alpha,2\beta),\quad
 Z=A^2-A_0^2,\quad L=dZ-2Zp,\quad
 D=(\nabla_x B_x,\nabla_x B_y+\nabla_y B_x).
$$
At angle $\theta=x/\epsilon$ take $h=\epsilon A\sin\theta$, $h_0=\epsilon A_0\sin\theta$ and
$$
 V=-\epsilon Zg\sin(2\theta)/8+
 \epsilon^2\big(L\cos(2\theta)/16-B\cos\theta\big)+
 \epsilon^3 D\sin\theta .
$$
With $E(h)=-2hK+dh\otimes dh$ and $E_0$ defined with $K_0$, one has the **finite identity**
$$
\begin{aligned}
 E(h)-E_0(h_0)+\mathcal S V={}&
 \tfrac12 Zg^2-2\epsilon\delta\sin\theta\,dy^2\\
 &+\epsilon^2\left[(dA^2-dA_0^2)\sin^2\theta+
 (\mathcal S L)\cos(2\theta)/16-4\partial_y\beta\cos\theta\,dy^2\right]\\
 &+\epsilon^3(\mathcal S D)\sin\theta .
\end{aligned}
$$
Squares of covectors mean tensor squares. The last entry uses the displayed metric coordinates, so $\Gamma^i_{yy}=0$. The identity allows $\delta$ to be kept as a measured error, in particular when the envelope ratio needs smoothing. At time zero with identical forms and identical envelopes $V=0$. Compact smooth envelopes with both coordinates tapered are allowed. At all times the phase and reference envelope must be the same in a single comparison.

Indeed differentiating the first term of $V$ removes $Zg^2\cos(2\theta)/2$. Its remaining strain together with the cross term of the two normal slopes is $\epsilon\sin(2\theta)(g\otimes L+L\otimes g)/8$, canceled by the next term. The fast derivative of $-B\cos\theta$ removes the first two entries of the linear height difference and that of $D\sin\theta$ removes the first two entries of $\mathcal S B\cos\theta$ with the indicated powers of $\epsilon$. All other derivatives occur in the display. If a slow shift $s$ is needed, replace $h,V$ by $h+s,V-h\,ds$. The only added terms on the right are $-2sK+ds^2-2h\nabla ds$.

### A pair of tests including every taper derivative

Use the two exact decimal rows $(K,10^9 E)$ of R4211 and the reference ranges $K_0$ of R4311. This test is in a fixed Euclidean frame, with constant forms. Take the input tensor $\chi^2 E$ for any product $\chi$ of two nonnegative unit plateau functions, each with one rising and one falling transition of length $.08$ using $10z^3-15z^4+6z^5$ on the unit interval. Use zero extensions. The plateaus and their lengths are arbitrary. The coordinates of this rectangle will be fixed below. In this test one can attain
$$
 10^9\|\chi^2 E+E(h+s)-E_0(h_0)+\mathcal S(V-h\,ds)\|<.0045
$$
throughout the plane, with both total leading second forms of absolute norm below $2.98$. The test includes the scalar shift and its actual first derivatives. It changes the reference and is a two-state calculation, not an enclosure on variable carriers.

Use the **negative** root $-t$ of $\det(10^9 E+zK)=0$ in the variable $z$. The following table uses $u=(10^9 E_{12}-tK_{12})/(10^9 E_{22}-tK_{22})$. Choose unit axes parallel to $(u,1),(-1,u)$ respectively, so $10^9 E-tK=-m\,dx^2$, and let $a,b,c$ be the rotated upper triple and $a_0,b_0,c_0$ the rotated reference triple.
$$
\begin{array}{c|cc}
 &1&2\\ \hline
 t&(.565,.575)&(7.45,7.60)\\
 u&(.035,.039)&(.045,.048)\\
 m&(0,.74)&(0,10.5)\\
 r=c/c_0&(0,.79)&(0,.45)\\
 |b-rb_0|&<.12&<.012\\
 N=1/\epsilon&30000&9400
\end{array}
$$
The first line follows by the opposite determinant signs, the third by the negative trace. For the next two use
$$
 c=(K_{11}-2uK_{12}+u^2 K_{22})/(1+u^2),\qquad
 b=(u(K_{22}-K_{11})+(u^2-1)K_{12})/(1+u^2)
$$
and likewise at zero. In particular in row two $|b|<.0064,\ |b_0|<.0054$. Both rows have $|a-ra_0|<1.7$.

Put $S=\sqrt{2\cdot10^{-9}m/(1-r^2)}$, so $S<.000063,.000163$ respectively. Take $A=S\chi$, $A_0=r A$, $s=10^{-9}t\chi^2/2$. Then $\delta=0$ and the zeroth order term cancels the input exactly after the shift. Use $|\chi_y|<23.44$, $|d\chi|<33.15$, $|D^2\chi|<1454$ by the two quintic derivative bounds $1.875,5.78$. The combined quadratic envelope terms simplify to
$$
 (1-r^2)S^2\epsilon^2\left[
 (1/2-\cos(2\theta)/4)d\chi^2+
 \chi\cos(2\theta)D^2\chi/4\right] .
$$
Writing $b_*=.12,.012$ respectively, the norm including the other terms is bounded by
$$
 \epsilon^2\left[S^2( .75\cdot33.15^2+.25\cdot1454)+4b_* S\cdot23.44\right]
 +2\epsilon^3 (1.7+2b_*)S\cdot1454
 +(2.52\cdot10^{-7})^2+2\epsilon S\cdot1.95\cdot10^{-5}.
$$
Indeed $D$ here is a constant matrix of norm at most $(1.7+2b_*)S$ times $d\chi$, and the last two terms use the first and second derivatives of $s$. The display is below $4.5\cdot10^{-12}$ for each column. Finally add
$$
 S(N+2\cdot33.15+1454/N)+1.95\cdot10^{-5}
$$
to $\|K\|<.93,1.36$ respectively and use the same computation with $rS$ and no shift at the reference. These sums are below $2.98$. The controls vanish with first derivatives at the outer boundaries. Use the displayed derivative identities on the quintic joins by continuity.

The actual physical Gram still requires its nonlinear terms and the variable carrier data. In particular a constant flat metric and either constant nondegenerate form in this example are not asserted to satisfy the Gauss equation. No inference is made that the other clocks admit the specified envelope ratio.


### Finite jet comparison

The first identity also works with a separate $G=g_Y$ at each clock, for the **same** phase coordinate on the material. Choose any covector $p$, do not assume geodesic level lines, and put $M=\nabla g-g\otimes p-p\otimes g$. Add $-\epsilon Z\sin(2\theta)M/4$ to the displayed right side and replace $\partial_y\beta$ by $(\nabla_y B)_y/2$. This follows in the same differentiation. The reference envelope and its differential are unchanged.

Write $W=V-h\,ds$, $H=h+s$. For the R4307 map $Y+dY[W^\sharp]+HN$ the terms in addition to $g_Y+E(H)+\mathcal S W$ are bounded in $G$ norm by
$$
 (\|\nabla W\|_G+|H|\|K\|_G)^2+
 (2\|dH\|_G+\|K\|_G\|W\|_G)\|K\|_G\|W\|_G.
$$
Indeed differentiate the tangent displacement using the induced connection. Its covariant derivative contributes to the tangent component and $K(W^\sharp,\cdot)$ to the normal component. For the reference normal graph add $h_0^2\|(dN_0)^t dN_0\|_G$. For a full comparison include the carrier Gram difference and use the actual initial form in the denominator.

For example in the Euclidean two-state test, these extra polynomial jet terms cost below $.000009$ ppb. To check this, use $b=1.94 S,\ d=33.15,\ l=1454$, and the four terms of $W$, with magnitudes bounded respectively by
$$
 \epsilon S^2/8,\quad \epsilon^2(S^2d/8+b),\quad
 \epsilon^3bd,\quad \epsilon S\cdot 2.52\cdot10^{-7}.
$$
For the derivative take the sum of
$$
 S^2(1+\epsilon d)/4,\quad
 \epsilon(S^2d/4+b)+\epsilon^2[S^2(d^2+l)/8+bd],\quad
 \epsilon^2 b(d+\epsilon l),\quad
 S(1+\epsilon d)\cdot2.52\cdot10^{-7}+\epsilon S\cdot1.95\cdot10^{-5}.
$$
This gives $|W|<4.1\cdot10^{-12}$ and $\|DW\|<4.3\cdot10^{-8}$. Use $|H|,|h_0|<2.13\cdot10^{-8}$, $\|dH\|<.000165$ and both form norms below $1.36$. This last example is still a jet test with constant input matrices.
