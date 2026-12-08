# The original genus character on the equal-similitude torus

Put $K=\mathbf Q(i)$, $k=\mathbf Q(\sqrt{-30003})$, $F=\mathbf Q(\sqrt{30003})$ and $M=Kk$. Let $c$ denote the nontrivial automorphism of $M/F$. Use $\sqrt{-30003}=i\sqrt{30003}$. Let $\chi_0=\chi_{137}\circ N_{k/\mathbf Q}$ be the unramified genus character of the original class sum. Fix odd $p$ and finite $p$-power characters $\eta,\theta$ of the projective adelic tori of $K,k$, respectively. In the uses below their conductors are supported at the moving odd primes, with the original marking at $2$. This calculation keeps the unramified order-two class at $3$ in the matching of the two similitudes.

## Two fixed unramified characters on the quartic field

Set $\pi=-11+4i$, so $\pi\bar\pi=137$ and $\pi\equiv1\pmod{4\mathbf Z[i]}$. On ideals of $K$ prime to $\pi$ define
$$
 \chi_\pi((a))=\left(\frac{a\bmod\pi}{137}\right).
$$
The class number of $K$ is one, and its four units are squares modulo $\pi$ since $137\equiv1\pmod8$. This defines the quadratic character of conductor $\pi$. Equivalently its field is $K(\sqrt\pi)$. Its relative discriminant divides $(\pi)$ by the integral polynomial for $(1+\sqrt\pi)/2$, it ramifies at $\pi$, and the cyclic ray group $\mathbf F_{137}^\times/\mu_4$ has just one quadratic character. Write $\chi_{\bar\pi}$ for its conjugate and set $\Xi_\pi=\chi_\pi\circ N_{M/K}$. The extension $M/K$ ramifies at $\pi$, since $v_\pi(-30003)=1$. At this odd place the composite of the two ramified quadratic extensions over $K_\pi$ is unramified over $M_\pi$: their squareclasses differ by a unit. At every other finite prime the original quadratic character was unramified. Consequently both $\Xi_\pi$ and $\Xi_{\bar\pi}$ are characters of the ideal class group of $M$.

The restriction of $\chi_\pi$ to rational idèles is $\chi_{137}$. This can be checked on the positive rational prime ideals prime to $137$ and at infinity, or by the ray class formula. The restrictions of $\Xi_\pi$ to the three quadratic subfields are therefore
$$
 \Xi_\pi|_{\mathbf A_K^\times}=1,\qquad
 \Xi_\pi|_{\mathbf A_k^\times}=\chi_0,\qquad
 \Xi_\pi|_{\mathbf A_F^\times}=\chi_{137}\circ N_{F/\mathbf Q}.                 \tag{1}
$$
Indeed the three restrictions of $N_{M/K}$ on idèles are squaring, $N_{k/\mathbf Q}$, and $N_{F/\mathbf Q}$. The same statements hold with $\bar\pi$. On ideals $(a)$ of $K$ prime to $137$,
$\chi_\pi((a))\chi_{\bar\pi}((a))=\chi_{137}(a\bar a)$. Hence
$$
 \Xi_{\pi}\Xi_{\bar\pi}=\chi_{137}\circ N_{M/\mathbf Q}
              =\chi_0\circ N_{M/k}.                                           \tag{2}
$$
This last character factors through $N_{M/F}$ and is trivial on $M^1=\ker N_{M/F}$.

Let $\mathfrak p_3$ denote the ramified prime of $k$ and $\mathfrak r_3$ that of $F$. Since $3$ is inert in $K$, it has a unique prime in the compositum; its ramification index and residue degree over $\mathbf Q$ are both two. Thus
$$
 \mathfrak b=\mathfrak p_3\mathcal O_M=\mathfrak r_3\mathcal O_M,\qquad
 \mathfrak b^2=(3),\qquad N_{M/K}\mathfrak b=(3)\mathcal O_K .
$$
In particular $\Xi_\pi(\mathfrak b)=(3/137)=-1$. There is also a norm obstruction that proves directly that the class has exact order two. If $\mathfrak b=(a)$, then $N_{M/K}a=3u$ with $u\in\mu_4$. At $\pi$ the element $a$ is a unit and the quadratic extension is ramified with trivial residue extension. The residue of its norm is the square of its residue. But every member of $\mu_4$ is a square in $\mathbf F_{137}$ and $3$ is a nonsquare there. In the forty ideal classes of $k$, extension to the $M$-ideal lattice consequently distinguishes each pair related by $\mathfrak p_3$. Identifying the two lattices by a global $M$-scalar would erase the very sign in the original sum.

## Full norm matching, including the dyadic component

Over $\mathbf Q$ form the torus
$$
 H=\{(x,y)\in\operatorname {Res}_{K/\mathbf Q}\mathbf G_m
             \times\operatorname {Res}_{k/\mathbf Q}\mathbf G_m:
                  N_K x=N_k y\}/\mathbf G_m^{\rm diag}.
$$
Multiplication $w=x/y$ identifies $H$ with $\operatorname{Res}_{F/\mathbf Q}M^1$. To see the isomorphism integrally on character lattices, split both quadratic algebras and write $x_1x_2=y_1y_2$. In $M^1$ take the independent coordinates $x_1/y_1,x_1/y_2$; the other two are their inverses. Setting $x_1=1$ gives a regular inverse after quotient by the diagonal scalars. The construction descends, and Hilbert 90 for the scalar group gives representatives in equal-norm pairs over each completion and over $\mathbf Q$. The corresponding map of adelic points is surjective too, using integral unit representatives almost everywhere.

Write $T_k=\operatorname{Res}_{k/\mathbf Q}\mathbf G_m/\mathbf G_m$ and use brackets for the compact quotient of adelic points by rational points. Projection to $y$ gives an exact sequence of compact groups
$$
  1\longrightarrow [K^1]\longrightarrow [H]\longrightarrow
  \ker\bigl(\chi_{-4}\circ N_k:[T_k]\longrightarrow\{1,-1\}\bigr)
  \longrightarrow 1 .                                                        \tag{3}
$$
For its image, idelic class field theory for $K/\mathbf Q$ gives
$N_k y=r N_K x$ with $r\in\mathbf Q^\times$ if the displayed character is one. The rational number $r$ is an idelic product of a norm from $K$ and a norm from $k$. The multinorm principle for the two linearly disjoint quadratic extensions gives $r=N_K\alpha\,N_k\beta$, with $\alpha\in K^\times,\beta\in k^\times$. Replacing $y$ by $y/\beta$ and $x$ by $\alpha x$ gives equality of the norms. Conversely every equal-norm pair has trivial displayed character. For the kernel, a $y$ trivial in $[T_k]$ is a rational $k$ element $\beta$ times an adelic scalar. Divide by the scalar. Then $N_k\beta$ is a rational everywhere local norm from $K$; the quadratic Hasse norm theorem supplies a rational lift in $K$. The remaining representatives give precisely $[K^1]$. At $2$, $k_2/\mathbf Q_2$ is unramified, and its local units map onto $\mathbf Z_2^\times$ by norm. They thus supply an element $u_2$ with $\chi_{-4}(N_k u_2)=-1$. The kernel in (3) has index two. For (3) the primary multinorm result is T. P. Pollio and A. S. Rapinchuk, *The multinorm principle for linearly disjoint Galois extensions*, J. Number Theory **133** (2013), 802–821, Theorem on p. 803, https://arxiv.org/abs/1203.0359 .

The point represented by the idèle $y_3=\sqrt{-30003}$ at $3$ and $1$ elsewhere has negative determinant character. Its product with the specified dyadic $u_2$ lies in the image in (3). Both elements represent the same original ideal class, and both give the same value of $\chi_0\theta$, since the original character is trivial on the dyadic units. The marking uses the unramified dyadic toric line, so its vector too is fixed by that right translation at this embedding. In particular each original ideal class has equal Haar mass in the two determinant cosets after taking the dyadic toric average. With probability Haar on each compact group, (3) gives integration over $[H]$ by fiber integration over $[K^1]$ and the probability measure on its image. With the measure inherited from $[T_k]$ instead, that image has mass $1/2$.

## The character of the matched torus

Take the unique square roots of the $p$-power characters within the group of $p$-power characters and define
$$
 \Lambda_\pi=\Xi_\pi\; (\eta^{1/2}\circ N_{M/K})\;
                         (\theta^{-1/2}\circ N_{M/k}).
$$
For every matched pair, (1) gives the exact character, including the class sign at $3$,
$$
     \Lambda_\pi(x/y)=\eta(x)\,\chi_0(y)\,\theta(y).                         \tag{4}
$$
On $\mathbf A_F^\times$ the character is $\chi_{137}\circ N_{F/\mathbf Q}$; replacing $\pi$ by $\bar\pi$ leaves its restriction to $M^1$ unchanged by (2). In the notation for a one-dimensional unitary theta lift, write $\widetilde\Lambda(z)=\Lambda_\pi(z/\bar z)$, where the bar is $c$. Then
$$
 \widetilde\Lambda
  =(\eta\circ N_{M/K})\;((\chi_0\theta^{-1})\circ N_{M/k}).                  \tag{5}
$$
In (5) the odd-order factors follow from anticyclotomic conjugation and the quadratic factor from (2). At a moving prime inert in $K$ and $k$, $F$ is split; on its two factors the finite angular characters in (5) occur with opposite orientations on the $k$ coordinate. When the original characters match there, one factor has the nontrivial squared angle and the other is unramified, exactly as for the original selected quartic character. Swapping the local embedding interchanges these two places.

The identification (3) and character (4) concern the actual toric integration domain. They permit the genus sign to be retained in a comparison of theta kernels. Such a comparison still requires identifying the splittings of the metaplectic cover on this torus, the translated local Schwartz functions at the original CM markings, and the common archimedean period. No value of the genus-character period, or of its leading angular coefficient, has been inferred here.
