# A global polar parametrization with two unequal pole tensors and no unresolved differential constraints

**Proved.** In the [longitude primitive construction](R940-a-longitude-primitive-gives-closed-positions-the-true-strain-and-the-two-curvatures-through-both-polar-disks.md) the differential constraints and both end conditions can be built in. No exact polar collars need be prescribed. In the finite family below every choice of coefficients satisfying explicit open inequalities gives one actual closed $C^2$ immersion and its global target metric. The meridian profile need not be symmetric. The two pole tensors may be unequal and independently oriented along either of the two mirror axes. This is a construction of trial surfaces with a physical error formula. The small error, tube and amplitude conditions are not consequences of the parametrization.

## 1. Projecting away the complete angular moment

Keep the notation of the linked construction. Let $p=P'$, $p(0)=1$, $p(L)=-1$. Take a real $\pi$-periodic function $B(s,v)$ odd in longitude. Write
$$
 M(v)=\int_0^L p'(s)B(s,v)\,ds,\qquad
 \begin{aligned}
 b&=B+\tfrac34(1-p^2)M,\\
 h&=\int_0^s p'(\sigma)B(\sigma,v)\,d\sigma
                 +\tfrac34(p-p^3/3-2/3)M .
 \end{aligned}                                                     \tag{1}
$$
Then $h_s=p'b$, $h(0,\cdot)=h(L,\cdot)=0$ and $b$ retains both traces of $B$. This follows because $\int_0^L p'(1-p^2)=-4/3$, irrespective of the number and order of zeros of $p'$. On the space with $M=0$ the first map is the identity, and its image always has zero moment. Thus the projection is exact for the entire longitude function, including all polar harmonics.

As before assume $J=1+b_v>0$ and $|j|<1$, $j=p+h_v$, in the regular cylinder. In place of the collar hypotheses use the following local conditions. At either pole let $r$ be distance to that pole and $\sigma=1,-1$ at the north and south poles respectively. Locally assume
$$
 P=r-K_0 r^3/6+O(r^5),\quad p=\sigma(1-K_0r^2/2)+O(r^4),\qquad
 B=B_\delta(v)+O(r^2),
$$
with $K_0>0$ the respective intrinsic polar curvature, $-1<\delta<1$ independently at either end, and
$$
 B_\delta(v)=\arctan\left(\frac{\delta\sin 2v}{1-\delta\cos 2v}\right).
$$
Here it suffices to take smooth data even in $r$ for $P/r$ and $B$, with the scalar $\lambda$ of the linked construction smooth and $O(r^2)$. All expansions below can be differentiated through the needed orders in $r,v$. Set
$$
 d=\frac{1+\delta}{1-\delta},\qquad
 k_1=\sqrt{K_0d},\quad k_2=\sqrt{K_0/d}.
$$
The actual map (1) of the linked construction is $C^2$ in geodesic Cartesian coordinates at that pole, with principal curvatures $k_1,k_2$ along the respective axes.

## 2. Proof of polar regularity

Write $u_0=v+B_\delta(v)$, $J_0=1+B_\delta'(v)$. The angle $u_0$ is the increasing lift of $\arg(\cos v+i d\sin v)$ with $u_0(0)=0$. Therefore
$$
 J_0=\frac{d}{\cos^2v+d^2\sin^2v},\qquad
 \sqrt{K_0J_0}\,(\cos v,\sin v)=(k_1\cos u_0,k_2\sin u_0).
$$
The data satisfy
$$
 b=B_\delta+O(r^2),\quad h=(p-\sigma)B_\delta+O(r^4),\quad
 j=\sigma(1-K_0 J_0 r^2/2)+O(r^4),\quad
 w=\sqrt{1-j^2}=r\sqrt{K_0J_0}+O(r^3),\quad
 \gamma=\sigma B_\delta+O(r^2).
$$
The expansion of $h$ uses its zero value at the corresponding pole. In particular the angular inverse exists smoothly to the pole as a function of $r,u$ and $u=u_0+O(r^2)$.

Let $W=P J E_2$, $U=E_1+P b_s E_2$ as in the linked formula. Write $Q(\beta)=k_1\cos^2\beta+k_2\sin^2\beta$. In the horizontal plane
$$
 W_h=r\,\partial_v(\cos u_0,\sin u_0)+O(r^3).
$$
The vertical components satisfy
$$
 W_z=\sigma r^2 J_0\sqrt{K_0J_0}\sin B_\delta+O(r^4)
       =-\tfrac12\sigma r^2\partial_v Q(u_0)+O(r^4),
 \qquad U_z=-r Q(u_0)+O(r^3).
$$
Indeed $\sqrt{K_0J_0}\sin B_\delta=(k_1-k_2)\sin u_0\cos u_0$ and $\sqrt{K_0J_0}\cos B_\delta=Q(u_0)$. The angular primitive of mean zero gives the nonconstant terms, with horizontal mean zero by the half turn. The prescribed vertical mean has radial derivative $\sigma(\langle U_z\rangle+\lambda)$, since $ds/dr=\sigma$. Hence, at fixed material angle,
$$
 X_h=r(\cos u,\sin u)+O(r^3),\qquad
 X_z=H_{\rm pole}-\tfrac12\sigma r^2Q(u)+O(r^3).                        \tag{2}
$$
The remainders with $i$ radial and $j$ angular derivatives are $O(r^{3-i})$ for $i+j\le2$. Expressing Cartesian derivatives via $\partial_r$ and $r^{-1}\partial_u$ proves $C^2$ extension, and the quadratic term gives the claimed tensor with exterior normal $\sigma e_z$. The same estimates hold uniformly with continuously varying coefficients on a compact parameter set satisfying the strict polar hypotheses. In particular (2) gives continuity in spatial $C^2$ at the poles. The Gram, normal and curvature formulas of the linked result hold in the interior and have their actual polar limits by this extension.

## 3. Finite unrestricted coefficients

Take $s=\ell t$, $0\le t\le\pi$, $\ell>0$. For a finite real series use
$$
 \begin{split}
 p(t)&=\cos t+\sum_{k=1}^{m} a_k(\cos kt-\cos((k+2)t)),\\
 P(t)&=\ell\int_0^t p(x)\,dx,\\
 B(t,v)&=\tfrac12(1+\cos t) B_{\delta_N}(v)
             +\tfrac12(1-\cos t) B_{\delta_S}(v)\\
 &\qquad+\sum_{k=0}^{n-1}\sum_{j=1}^{q}
     c_{kj}(\cos kt-\cos((k+2)t))\frac{\sin(2jv)}{2j}.
 \end{split}                                                        \tag{3}
$$
The slope series has integral zero and fixed endpoint values. Thus $P$ vanishes at both ends, has the required odd polar germs, and $K_0$ equals $-p_{tt}(0)/\ell^2$ and $p_{tt}(\pi)/\ell^2$ respectively. In (1) the only radial integrations required to form $h$ and $b$ are of $\sin kt\cos nt$, with the zero-frequency sine taken as zero. One may take any $\lambda=\sin^3 t$ times a polynomial in $\cos t$.

Require $P>0$, $J>0$, $|j|<1$ inside, $K_0>0$ at both ends, and $(1+Z\cdot E_1)^2+(Z\cdot N)^2>0$ inside, with $Z$ as in the longitude primitive. This gives the claimed closed immersion. The inequalities are open in these finite coefficients: the endpoint expansions above supply uniform strict bounds on the normalized quantities $P/r$, $J$, $(1-j^2)/r^2$ and the immersion factor near the ends. Both the initial angular data and any choice of marked latitude within this family can now change without imposing further seam equations. Equality to a fixed metric is a separate physical test using the two entries of the normalized Gram error. In particular the initial assignment (3) does not settle exact isometry or a nonconstant image under angular shifts.
