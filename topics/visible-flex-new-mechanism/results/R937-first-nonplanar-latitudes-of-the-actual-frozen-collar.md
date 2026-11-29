# R937. The first genuinely nonplanar circles of the fixed metric

There exists a positive-width exact isometric immersion of the **actual frozen R937 metric** beyond the left cylindrical open collar. Each sufficiently near closed latitude beyond this seam is nonplanar. Its first forced nonplanar height term has order seven in orthogonal material arclength. The width is not quantified.

## 1. A strict coefficient in the actual eight-angle tensor

Keep exactly the R937 angular rule, source parameters and width $a=1/1024$. Write $t_L=.04+.78a$. Work on the first open cell to the right of $t_L$, where the old source has the fixed angular registration $\theta=\theta(\phi)$, its height is below the fold cutoff, and the original acceleration has its first polynomial expression. Write $j=(t-.04)/.76$, and $f=f(j)$. In this paragraph derivatives of $f$ are in $j$. Over the opening transition $j\le 2(.78)a/.76$, $64j<.13$, and
$$
 0\le f''=(128/31)S_5(64j)<1/10,\qquad (f')^2\le 2(\sup f'')f .
$$
The last inequality follows by integrating $2f'f''$, using $f,f'\ge0$ with zero initial values. At $t=t_L$ one has $f>0$.

Let $D_0=.825$, and let $h=(\cos2\theta)/2+(\cos3\theta+\sin3\theta)/4$. The raw cylinder $Y_c$ satisfies $Y_{c,\phi}=D_0 j_\theta$ where $j_\theta=(-\sin\theta,\cos\theta,0)$; its curvature radius is $R_c=D_0+\eta(h+h'')>0$, and $\theta_\phi=D_0/R_c$. The planar center displacement contributes only a first support harmonic and cancels out of its radius of curvature. For the original moving reference on this same chart, differentiate its horizontal support expression and keep the component in $j_\theta$. One obtains
$$
 (Y_{{\rm old},\phi}-Y_{c,\phi})\cdot j_\theta
 =\theta_\phi\left\{ f[.10-\eta(h+h'')]+.105[(1+H_z^2)^{-1/2}-1]\right\},
 \qquad |H_z|\le (.67/.76)f'.
$$
Since $|h+h''|<4.33$, $\eta=1/80$ and the square bracket is at least $-H_z^2/2$, the right side exceeds
$$
 \theta_\phi f\,[.10-4.33/80-.105(.67/.76)^2/10]>0 .
$$
This holds pointwise at the real collar edge even before any angular average.

Set $V=Y_{\rm old}-Y_c$ there. The new zero coefficient reference is $Y_c+\lambda V$, where $\lambda=35[(t-t_L)/(.78a)]^4+O((t-t_L)^5)$. The leading coefficient of its angular metric increment is $2D_0\langle V_\phi\cdot j_\theta\rangle$ times the positive leading coefficient of $\lambda$. Consequently its actual angular norm $D=\sqrt{C}$ increases by $d_4(t-t_L)^4+O((t-t_L)^5)$, $d_4>0$. The frozen tensor has positive meridional speed $m=\sqrt{E-B^2/C}$ with $m(t_L)=1$, and $B=O((t-t_L)^3)$ since the transverse coordinate derivative first changes at this order. In the true orthogonal coordinates
$$
 ds=m\,dt,\quad \alpha=\phi+\int_{t_L}^{t}B/C\,dt,\quad s(t_L)=0
$$
the tensor is $ds^2+D(s)^2d\alpha^2$, and $D=D_0+d_4s^4+O(s^5)$ with the same $d_4$. The metric has analytic one-sided coefficients at this seam: the radius rule is finite, the waist has analytic positive arclength speed, and on the chosen side all radial cutoffs use single analytic branches. On the open cylinder at $s<0$, $D=D_0$.

## 2. Periodic exact continuation and a physical seventh-order term

R925 §4 applies verbatim to this actual one-sided $D$; its argument uses only the analytic coefficients, $D'(0)=D''(0)=0$, and the positive circumferential second-form trace $l(0,\alpha)=D_0^2/R_c$. For precision, if $m_1=\mathrm{II}_{s\alpha}$ and $b=\mathrm{II}_{ss}$ with $N=X_s\times X_\alpha/D$, then
$$
 b=(m_1^2-DD'')/l,\quad
 l_s=(m_1)_\alpha+(D'/D)l+DD'b,\quad
 (m_1)_s=b_\alpha-(D'/D)m_1 .
$$
The initial mixed trace is zero. This is analytic first-order Cauchy normal form because $l>0$ on the full seam. The analytic local solutions on the compact angular circle agree on overlaps, giving a uniform positive annular width. Flat frame transport with the actual periodic waist positions and frames reconstructs a periodic isometric immersion; its two-jets match the cylinder. The strip is embedded after reducing its width, since its initial circle is a compact embedded regular oval, with a transverse vertical unit tangent. Radial geodesics have unit speed and $X_{ss}=bN$.

At zero $N=-(\cos\theta,\sin\theta,0)=-n_\theta$ and $X_s=e_z$. The system gives $(m_1)_s(0)=0$, so $m_1=O(s^2)$, uniformly with angular derivatives by analyticity. Hence
$$
 b=-12d_4 R_c s^2/D_0+O(s^3),\qquad
 (X_s)_{\rm horizontal}=4d_4(R_c/D_0)n_\theta s^3+O(s^4).
$$
In particular the vertical component keeps its positive sign. The unit-speed identity yields the exact leading height
$$
 X_z(\alpha,s)=Z_L+s-\frac87 d_4^2 (R_c(\theta(\alpha))/D_0)^2s^7+O(s^8).
$$
This is a statement at **fixed orthogonal material angle**. The original R937 angular registration is recovered by the displayed radial twist; a $\phi$-independent twist does not affect whether any entire latitude is planar.

The two horizontal coordinate functions of the initial waist, as functions of $\theta$, are trigonometric polynomials of degree at most four. In contrast $R_c^2$ has a nonzero sixth harmonic, since the third harmonic of $R_c$ is nonzero. If a sequence of these latitudes with $s\downarrow0$ lay in planes, use three fixed noncollinear initial horizontal positions. Their height differences are $O(s^7)$; their projected difference matrix stays invertible. The slopes of the planes are therefore $O(s^7)$, and the offset relative to $Z_L+s$ is $O(s^7)$. Divide the plane identity by $s^7$ and pass to a convergent subsequence of the normalized plane coefficients. Uniform convergence of the horizontal positions forces $R_c^2$ to lie in the linear span of 1 and the two initial horizontal coordinate functions. The sixth harmonic gives a contradiction. This proves nonplanarity for every sufficiently small positive $s$, not only for a single formal Taylor coefficient.

## 3. Full-circle continuation equation

For any classical regular continuation let $\Gamma(s,\alpha)=X(s,\alpha)$, write $\ell$ for arclength of the actual spatial latitude and assume its ambient curvature $\kappa>0$. Write $T,n,b_\Gamma$ for its Frenet frame. The exact Gram relations imply $\Gamma_s\cdot T=0,\ |\Gamma_s|=1$; differentiation of $|\Gamma_\alpha|=D$ gives
$$
  (\Gamma_s\cdot n)\kappa=-D_s/D .
$$
Thus on each connected part where the other component is nonzero,
$$
 \Gamma_s= -{D_s\over D\kappa}n+
 \sigma\sqrt{1-(D_s/(D\kappa))^2}\,b_\Gamma .
$$
Conversely this equation, with an arbitrary regular periodic initial curve of pointwise speed $D(0)$, preserves $\partial_s\log|\Gamma_\alpha|=D_s/D$; its solution has all three prescribed Gram entries. In the original $t,\phi$ chart add $(B/C)\Gamma_\phi$ to the right after multiplying it by $m$. At a vanishing binormal component only the continuous signed component, not an imposed constant sign through the zero, is known. At a curvature-zero point the division is unavailable. Endpoint matching must compare the entire second Cartesian jet, not just perimeter or a few Fourier coefficients.

The new exact portion is local in $s$. It can be inserted into the explicit R937 closed shape via a smooth Cartesian cutoff inside a sufficiently short strip, matching both full jets at zero as in R925 §4. The target remains the one already frozen in §1. The interpolation part still has to be solved. Neither the existence theorem nor this curve evolution asserts a solution upon reaching the far folded collar.
