# A Dirichlet kernel for the genuine unweighted even trace near the turning circle

For the actual moving pair $p=(u,v)=T-Q_b$, the true full even root condition is $v(a,\phi)=z_a$, constant. Set $\mu=\sqrt K,\ s=-\gamma m_T,\ \sigma=s\mu,\ x=\int_a^r\sigma,\ \alpha=1/3,\ n=2/3,\ p_0=5/6$, on a positive root neighbourhood. For an observation $r_0>a$ put $b=x(r_0)$. Then
$$
 G(x,y;b)={(xb)^n\over2\pi}\int_0^\pi {\sin^n\theta\,d\theta\over[(x-b)^2+y^2+2xb(1-\cos\theta)]^{p_0}}
$$
is the unit Dirichlet Green kernel for $-{\rm div}(x^\alpha\nabla)$ on the half-plane. It yields the actual unweighted even estimate (3) below and a slope-independent $O(\sqrt{r_0-a})$ modulus for approaching the true trace. All claims are about the genuine equation with its free odd root and independently running mean.

## Normalization

Let $\lambda=2-\alpha=5/3$. The product rule gives ${\rm div}(x^\alpha\nabla(x^n w))=x^{-n}{\rm div}(x^\lambda\nabla w)$. For $D=x^2+b^2+y^2-2xb\cos\theta$ direct differentiation of $D^{-\lambda/2}$ gives zero under $\partial_{xx}+(\lambda/x)\partial_x+\partial_{yy}+x^{-2}[\partial_{\theta\theta}+(\lambda-1)\cot\theta\,\partial_\theta]$. The last bracket integrates to zero with weight $\sin^{\lambda-1}\theta$, by its divergence form and the additional factor $\sin\theta$ in the first angular derivative. The integral therefore solves the homogeneous equation away from the pole, and vanishes at $x=0$. Its singularity at $(b,0)$ is at most logarithmic: split the angular integral at $\sqrt{(x-b)^2+y^2}/\sqrt{xb}$, then use $2\sin(\theta/2)\ge2\theta/\pi$. The differentiated integral similarly costs $O(1/\sqrt{(x-b)^2+y^2}+1+|\log\sqrt{(x-b)^2+y^2}|)$ in a compact pole neighbourhood. Integration on a shrinking puncture shows the distributional source is a scalar point mass.

For $M=\int_{\mathbb R}G\,dy$, the resulting $x^\alpha M'$ is constant away from $b$. The integral has $M(0)=0,\ M$ bounded at large $x$, and $M(x)/x^n\to 1/n$ at the flat edge by
$$
 \int_{\mathbb R}(1+y^2)^{-5/6}dy
 \int_0^\pi\sin^{2/3}\theta\,d\theta
 ={\rm B}(1/2,1/3){\rm B}(1/2,5/6)=3\pi .
$$
These integrals follow by the substitutions $y=\tan t,\ u=\sin^2t$ and the beta recurrence. Continuity across the integrated logarithmic pole gives $M=n^{-1}\min(x,b)^n$, so the jump in the normal flux is precisely unit mass.

## Ordinary angular kernel norms

Put $B=G(x,0;b),\ H=nM/x+(10/3)B$. In unnormalized measure on the whole angular line,
$$
 \|G_y\|_1=2B,\quad \|y G_y\|_1=M,\quad
 \|G_x\|_1,\ \|yG_{xy}\|_1\le H,\quad \|yG_{yy}\|_1\le6B. \tag{1}
$$
The first two follow from monotone decrease in $|y|$. Set $D=A_\theta^2+y^2$; then $|x-b\cos\theta|\le A_\theta$. Differentiation of the prefactor in $G_x$ costs $nM/x$; the remaining term costs $4p_0 B$, since $\int_{\mathbb R}(1+y^2)^{-p_0-1}dy\le2$. In $yG_{xy}$ integration by parts gives $2(p_0+1)\int y^2D^{-p_0-2}dy=\int D^{-p_0-1}dy$, leading to the same two bounds. The two terms in $yG_{yy}$ cost $2B,4B$ respectively by integrating $|y|D^{-p_0-1}$ and $|y|^3D^{-p_0-2}$. For $d=|x-b|>0$ there is the scalar enclosure
$$
 B\le C\min\{(xb)^{2/3}d^{-5/3},\ (xb)^{-1/6}[1+\log_+(\sqrt{xb}/d)]\}. \tag{2}
$$
Use the positive denominator directly for the first bound. For the second use $\sin\theta\le\theta,\ 2\sin(\theta/2)\ge2\theta/\pi$, splitting at $\pi d/(2\sqrt{xb})$ if below $\pi$.

## The genuine observation

At each output use the true scalar characteristic $y=\phi-\Phi(r)$, $\Phi'=-d_T(r,\Phi),\ \Phi(r_0)=\phi_0$. The [oriented system](R254-full-pointwise-positive-interior-from-true-characteristic-Cauchy-kernels.md) is $u_x+\mu v_y=(F_1+\Delta d\,u_y)/\sigma,\ v_x-u_y/\mu=(F_2+\Delta d\,v_y)/\sigma$, where $\Delta d=d_T(r,\Phi+y)-d_T(r,\Phi)$. Replace $v$ in the differentiated slots by $\widetilde v=v-z_a$, retaining the actual $F_1,F_2$, in particular the independent running mean. Let $0\le\chi(r)\le1$ be radial, one at the observation, and zero before the right endpoint. Test the equations against $-\chi G_y,-\chi\mu G_x$. The odd flux $(-G_y,G_x)$ is divergence-free. The even flux $-\mu(G_x,G_y)$ has divergence $\mu(r_0)b^{-\alpha}\delta-(\mu_x-\alpha\mu/x)G_x$. The flat boundary terms vanish since $G_y=0$ there and $\widetilde v$ has zero trace. True periodic angular inputs may be integrated over the entire angular line with these integrable kernels and their tails. No periodic primitive or angular mean is replaced by a local primitive or a mean-free state.

Set $U_r=\|u(r)\|_\infty,\ V_r=\|\widetilde v(r)\|_\infty,\ D_r=\|(d_T)_\phi\|_\infty,\ N_i(r)=\|F_i(r)\|_\infty$. Integrate the real transport by parts using $|\Delta d|\le D_r|y|$ and (1), then return to $dx=\sigma dr$. The result is
$$
 \begin{split}
 |\widetilde v(r_0,\phi_0)|\le {b^{1/3}\over\mu(r_0)}
 \int_a^{r_{\rm end}}\{&
 \chi[2B N_1+\mu H N_2+D_r(8B U_r+2\mu H V_r)
                 +|\mu_r-\mu\sigma/(3x)|H V_r]\\
 &+|\chi'|(2B U_r+\mu H V_r)\}\,dr .\tag{3}
 \end{split}
$$
At the interior puncture the additional drift flux tends to zero since $\Delta d=O(|y|)$ multiplies a first derivative of $G$. The coefficient $b^{1/3}/\mu(r_0)$ stays bounded up to the actual root.

By the [exact cancellation at the turning root](R262-full-angular-pointwise-estimate-at-true-turning-circle.md), $|\mu_r-\mu\sigma/(3x)|=O(\sqrt{r-a})$ when $K'',s'$ are bounded and $K'(a)>0$. This follows directly from $3K'(r)x-2s(r)K(r)^{3/2}=3\int_a^r[K'(r)s(t)-s(r)K'(t)]\sqrt{K(t)}\,dt$. For $t_0=r_0-a$ small, $x\asymp(r-a)^{3/2},\ \mu\asymp\sqrt{r-a}$. Where $x\le b/2$, (2) gives $B\lesssim x^{2/3}/b$; where $x\ge2b$ it gives $B\lesssim b^{2/3}/x$. In the middle use the logarithmic bound and $|x-b|\gtrsim\sqrt{t_0}|r-r_0|$. Integration gives
$$
 \int B\,dr=O(\sqrt{t_0}),\qquad
 \int[\mu+|\mu_r-\mu\sigma/(3x)|]H\,dr=O(t_0[1+|\log t_0|]).
$$
The contribution from a cutoff changing only away from the root is $O(t_0)$. Hence for uniformly bounded states and full ordinary forcing (3) is a uniform $O(\sqrt{r_0-a})$ modulus for the even field relative to its prescribed ordinary root. Its constants depend on the genuine coefficient neighbourhood and chosen cutoff. This lemma alone supplies no numerical global contact exclusion.

