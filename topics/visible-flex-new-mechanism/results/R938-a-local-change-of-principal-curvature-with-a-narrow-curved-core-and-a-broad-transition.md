# A local change of principal curvature with a narrow curved core and a broad transition

A returned point of the translating sphere has principal curvature $91.1148$ while both normalized Gram eigenvalues are between $.93$ and $1.33$. The following position change targets the measured second fundamental form. It uses separate scales for the high-curvature core and for its return to the unmodified surface.

Let $M$ be a material surface with a $C^2$ immersion $P:M\to\mathbb R^3$ defining the spatial coordinates used for the correction, and let $Y$ be the current immersed physical position. At $p_0$ choose one of its orthonormal principal directions $v$ in the physical first form $I_Y$, with eigenvalue $k$, and a choice of unit normal $n_0$. The covector $b=I_Y(v,\cdot)$ has $b(v)=1$ and vanishes on the other principal direction. In material coordinates with row Jacobian $C=(\partial_iP)_{i=1,2}$ take the ambient covector $a=C^{\mathsf T}(CC^{\mathsf T})^{-1}b$. Then $d[a\cdot(P-P_0)]_{p_0}=b$, where $P_0=P(p_0)$. This lift is uniquely determined by requiring $a$ to be tangent to $P(M)$ there.

For $d\in\mathbb R^3$ define
$$
 K_\epsilon(d)=\epsilon^2\bigl(\sqrt{1+(a\cdot d/\epsilon)^2}-1\bigr),\quad
 \chi_R(d)=(1-|d|^2/R^2)_+^3,\quad F(d)=\chi_R(d)K_\epsilon(d).
$$
Both scales are positive. At the center $F=0$, $DF=0$ and $D^2F=a\otimes a$. The complete field
$$
                 Z=Y+\alpha F(P-P_0)n_0
$$
therefore preserves position, both tangent vectors, first form and normal at $p_0$. Its second form at that point is exactly $II_Z=II_Y+\alpha b\otimes b$. Thus the two principal values are $k+\alpha$ and the unchanged other eigenvalue, with the same principal axes (up to the freedom when they coincide). This is a finite identity in $\alpha$. Adding the same construction for the other principal coframe changes both principal values independently. For a time family use a spatially constant vector $n_0$ and an actual coefficient function in time; evaluating it at the selected time gives the identity above.

The cost of the wide transition has an explicit bound. With $u=a\cdot d$,
$$
 |DK_\epsilon|\le\epsilon|a|,\qquad
 0\preceq D^2K_\epsilon=(1+(u/\epsilon)^2)^{-3/2}a\otimes a\preceq a\otimes a .
$$
Within the support $0\le K_\epsilon\le\epsilon R|a|$. Writing $s=|d|^2/R^2$, the radial eigenvalue of $R^2D^2\chi_R$ is $-6+36s-30s^2$ and the other two are $-6(1-s)^2$. Their magnitudes are at most six on $0\le s\le1$. The gradient norm is $6\sqrt{s}(1-s)^2/R$, whose maximum occurs at $s=1/5$ and is less than $2/R$. The cutoff and its first two derivatives vanish at the outer boundary. Consequently
$$
 \|D^2F-\chi_R D^2K_\epsilon\|_{\rm op}
 \le 2\|D\chi_R\|\|DK_\epsilon\|+
            \|D^2\chi_R\|K_\epsilon
 \le 10\epsilon|a|/R,\qquad |DF|\le3\epsilon|a|.
$$
The first bound controls curvature added by terminating the convex kernel. Throughout the material patch, with any chosen material connection $\nabla$,
$$
 \nabla^2(F\circ(P-P_0))(w,w)=
 D^2F(DP\,w,DP\,w)+ DF\cdot\nabla^2P(w,w).
$$
In particular the possible negative part along $w$ is bounded by
$10\epsilon|a|\,|DP\,w|^2/R+3\epsilon|a|\,|\nabla^2P(w,w)|$. At the center the second term vanishes exactly. These bounds concern the displacement field and its derivatives. The physical principal curvatures away from the center still use the actual deformed metric and normal. The broad transition can meet remote partners of the shell, so a physical trial also needs both orders of the normal-ball tests there.

The [actual 22 changes](../notes/2026-12-01-r938-twenty-two-changes-of-the-translating-sphere-with-simultaneous-curvature-and-contact-constraints.md) locate a use for this construction on the terminal sphere. The preceding identities do not depend on a numerical estimate of the reference's third derivatives.
