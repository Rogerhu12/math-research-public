# A division point over the actual tame field

Keep $Y,X,\pi,s,D,t,N$ and $h_K>1$ of [the cusp descent theorem](R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps.md). Let $M_0=(M')^{\langle\sigma\rangle}$, so $[M_0:K]=(p+1)/b$. For $c\mid C$ take a compatible CM frame at $p$ of conductor $c$ away from $p$ and denote its image on $X$ by $x_c$. Put
$$
  D_c=\operatorname{Tr}_{H_{cp}/M_0}x_c,\qquad
  V_c=[N D_c-(\deg D_c)\Omega_X]\in J(X)(M_0),
$$
where $\Omega$ denotes the reduced divisor of all cusps. Take $x_C=\pi y$. Compatibility means using the marking transported by the ascending isogenies from $x_C$, up to scalars, which also gives the inverse correspondence by duality. The field $M_0$ is contained in $H_p$ by the actual quotient at level $p$.

**Theorem (proved).** If the full wild CM projections all vanish in characteristic zero, then
$$
   V_C=\prod_{q\mid C}\big(T_q-1-\chi_K(q)\big)V_1
                   \in pJ(X)(M_0).                                    \tag{1}
$$
On $X_{\rm ns}^+(p)$ write $Z_c$ for the full canonical conductor-$c$ CM divisor over the ideal classes, $h_c=h(\mathcal O_c)$ and $N_+=(p-1)/2$. Then
$$
                 [N_+Z_C-h_C\Omega_+]\in pJ_{\rm ns}^+(p)(\mathbf Q).
                                                                         \tag{2}
$$
Thus when no pole is shallow, in particular for integral $j$, (2) tests the maximal order itself. Neither conclusion assumes that $p$ is prime to the class number.

## 1. Exact descent of the normalized trace

By [the vanishing theorem](R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps.md), the hypothesis implies $[(s-1)D]=0$. Indeed the characteristic-zero projections detect every character nontrivial on the order-$p$ subgroup, so their vanishing first gives torsion. The class
$$
                              B=[N D-t\Omega_Y]
$$
is fixed by $s$, and it is fixed by the compensating inertia action in §2 of that theorem. Its degree is zero. By §3 there is a unique $R\in J(X)(\overline{\mathbf Q})$ with $\pi^*R=B$. The class $B$ is defined over $M'$ and fixed by $\sigma$, hence $R\in J(X)(M_0)$ by injectivity and the rationality of $\pi$.

The relative group of $H_{Cp^2}/H_{Cp}$ has order $p$ and maps isomorphically onto $\langle\sigma\rangle$ by last-step inertia. Therefore restriction identifies $\operatorname{Gal}(H_{Cp^2}/M')$ with $\operatorname{Gal}(H_{Cp}/M_0)$. It follows that $\pi_*D=D_C$. Each cusp has exactly one preimage, so $\pi_*\Omega_Y=\Omega_X$. Now $\pi_*B=pR$ gives the asserted division point.

## 2. Removing all shallow conductors

For a prime $q\mid C$, the actual elliptic curve has potentially multiplicative reduction, and the Tate extension is trivial on inertia modulo $p$ after removing the quadratic scalar twist. The Frobenius eigenvalues in that twist are $q$ and $1$. At a split pole $q\equiv1\bmod p$ the projective Frobenius is therefore trivial: it is unipotent in a group of order prime to $p$. Hence both primes above $q$ in $K$ have trivial Artin image in $M_0/K$, a quotient of this very representation. This is where the actual elliptic curve is used in removing the horizontal terms.

Take $c\mid C$ with $q\nmid c$. At a split $q$ the two horizontal isogenies on the conductor-$c$ CM points act by the two ideal classes with their transported markings, by CM reciprocity. Thus each preserves the trace $D_c$. At inert $q$ there is no horizontal isogeny. The $q-\chi_K(q)$ descending edges give exactly $D_{cq}$ on summing over $D_c$. Indeed the unique ascending isogeny recovers the parent including the frame up to scalar, and the fibre group of $H_{cqp}/H_{cp}$ is transitive on the descending edges by the local unit action on the nonstable lines. There is no nontrivial projective global unit. Consequently
$$
                        T_qD_c=D_{cq}+(1+\chi_K(q))D_c.
$$
On the reduced sum of all cusps $T_q$ acts by $q+1$, since on Tate labels the two types of edges permute the labels with multiplicities $1,q$. This proves the equality of classes in (1), including the degree correction. Modulo $p$ the factors are $T_q-(1+q)$.

## 3. Projection to the rational normalizer

The map $X\to X_{\rm ns}^+(p)$ is rational since the chosen residual $w$ belongs to the normalizer. Each conductor-$C$ ideal class occurs $b$ times in the image of $D_C$: the full relative group at $p$ has size $p+1$ and maps onto $\operatorname{Gal}(M_0/K)$ by inertia. The cusp fibres have size $p+1$, since the geometric normalizer acting on the component has order $p+1$ and intersects each unipotent cusp stabilizer trivially. Thus the pushforward of $V_C$ is
$$
                        b(p+1)[N_+Z_C-h_C\Omega_+].
$$
Complex conjugation preserves the canonical normalizer marking and permutes these ideal classes. The bracket is rational. Trace the division point from $M_0$ to $\mathbf Q$ and use that $b(p+1)[M_0:\mathbf Q]$ is prime to $p$. Bézout gives (2) in the integral rational point group.
