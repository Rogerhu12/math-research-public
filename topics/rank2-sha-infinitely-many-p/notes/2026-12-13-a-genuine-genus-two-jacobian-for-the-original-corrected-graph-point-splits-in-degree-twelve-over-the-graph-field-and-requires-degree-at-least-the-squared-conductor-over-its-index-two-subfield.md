# A genuine genus-two Jacobian for the original corrected graph point splits in degree twelve over the graph field and requires degree at least the squared conductor over its index-two subfield

Keep $A=E_{225}$, $K=\mathbf Q(\sqrt{-3})$, $N=p^b>1$, the true graph field $L$ and the complementary split CM coordinates of the [descending isogeny lift](2026-12-13-the-unique-rational-correction-that-lifts-the-genuine-centered-graph-point-through-one-descending-cyclic-isogeny-and-its-exact-height-cost.md). Let $\tau=\sigma_{-1}\in\operatorname{Gal}(L/K)$, $L_0=L^{\langle\tau\rangle}$ and let $A^\epsilon$ be the quadratic twist of $A/L_0$ for $L/L_0$. Fix any marking identifying the two free cyclic lines, and write
$$
                j(x,y)=(s y,s^{-1}x),\qquad s\in(\mathbf Z/N)^\times.
$$
Over $L$ this is an automorphism of $A[N]$. An element above $\tau$ has ratio $-1$ between its two entries, so conjugates $j$ to $-j$. Consequently $j$ defines over $L_0$ an anti-isometry $A[N]\to A^\epsilon[N]$. With product principal polarization take the actual quotient
$$
       q:A\times A^\epsilon\longrightarrow J=(A\times A^\epsilon)/\Gamma_j.
$$
The quotient with its descended principal polarization is a genus-two Jacobian over $L_0$. It has the following two different integral splitting degrees.

* Over $L_0$, **every** isogeny between $J$ and a product of two elliptic curves defined over $L_0$ has degree divisible by $N^2$. The bound is attained. Its rational splitting projectors have exact denominator $N$ in the endomorphism ring.
* Over $L$ there is an isogeny of degree **twelve**, uniformly in $p,b,s$, from the square of the single elliptic curve $E_+=A/\ker(j-1)$ to $J$. Its two elliptic directions are the actual descending CM curves of conductor $N$.
* For the unique residue correction of the preceding note, write $P=m_1P_1+m_2P_2$, $D=[\pi^b]P$ and regard the anti-invariant centered numerator $Y^0$ as $Y^\epsilon\in A^\epsilon(L_0)$. Then there is a unique $V\in J(L_0)$ with
$$
                      \widehat q(V)=(D,Y^\epsilon).
$$
Its height for the descended principal polarization is exactly $\widehat h_A(P)+\widehat h_A(Y^0)/N$. Thus the actual corrected lift also descends to this genus-two variety over half the graph field.

## The polarization on every elliptic subgroup

The determinant of $j$ is $-1$, so its graph is maximal isotropic for the product $N$-Weil pairing. The standard polarized quotient has $q^*\lambda_J=N\lambda_{\rm prod}$, and $\widehat q q=[N]$ using the principal polarizations. We verify indecomposability geometrically rather than imposing a primality requirement on $N$. For the polarized gluing construction see [Howe, Leprévost and Poonen](https://math.mit.edu/~poonen/papers/large.pdf).

Over the algebraic closure every elliptic subgroup of $J$ is the image under $q$ of a line $z\mapsto(az,dz)$ in $A^2$, with coprime $a,d\in\mathcal O_K$. Indeed the inverse connected component is an elliptic subgroup of $A^2$, hence is represented by a $K$-rational line in the CM isogeny category. Clear denominators and use that $\mathcal O_K$ is a principal ideal domain. Coprimality makes the parametrization of the line injective. On such a line the degree of the induced polarization divisor is exactly
$$
        \frac{N(\operatorname{Nm}a+\operatorname{Nm}d)}
                   {\gcd(N,\operatorname{Nm}d-\operatorname{Nm}a)} .       \tag{1}
$$
To see this, a point of the line mapping to the kernel of $q$ has $z\in A[N]$, by coprimality. Its two scalar coordinates satisfy $dz=j(az)$. The corresponding matrix has rows $(d_+,-s a_-)$ and $(-s^{-1}a_+,d_-)$. It contains a unit at $p$ by coprimality, and its determinant is $\operatorname{Nm}d-\operatorname{Nm}a$ modulo $N$. Its kernel therefore has size equal to the denominator of (1), including when the determinant vanishes. Pulling $\lambda_J$ back to $A$ by the parametrization before dividing by this kernel gives the numerator of (1).

If both entries are nonzero, (1) is at least two. If one is zero the other is a unit and (1) equals $N$. Thus no geometric elliptic subgroup carries a degree-one polarization divisor. A geometrically indecomposable principally polarized abelian surface in characteristic zero is a genus-two Jacobian over the field of its polarization: over an algebraic closure its theta curve is smooth of genus two, and the curve descends by the genus-two Torelli isomorphism of automorphism groups, including the hyperelliptic involution. This gives the assertion over $L_0$.

## Both splitting degrees and the exact integral order

Over $L_0$, $\operatorname{Hom}(A,A^\epsilon)=0$: every geometric endomorphism of $A$ is defined already over $K$, whereas the quadratic twist acts by negation. The rational endomorphism algebra of $J/L_0$ is consequently $K\times K$. Its two elliptic subgroups over $L_0$ are exactly the images of the two original factors. Each embeds, because the graph kernel intersects either factor trivially. Their intersection has order $N^2$, with sum map exactly $q$. A surjective isogeny from any elliptic product must map the two factors onto these two distinct subgroups. Its degree is therefore divisible by $N^2$. Duality with the principal polarizations gives the same assertion for the reverse direction.

On the two embedded curves any integral endomorphism restricts to integral CM elements. Conversely a pair descends precisely when it preserves the gluing graph. In particular the full integral ring is
$$
  \operatorname{End}_{L_0}J
      =\{(a,d)\in\mathcal O_K^2:\ d\equiv\bar a\bmod N\mathcal O_K\}.
$$
Here $j$ exchanges the two CM coordinates, giving the conjugation in the congruence. Both rational projectors therefore have least integral multiple exactly $N$.

Over $L$ the diagonal and antidiagonal of $A^2$ instead give $E_+=A/\ker(j-1)$ and $E_-=A/\ker(j+1)$ inside $J$. Their product maps to $J$ with degree four: before dividing by the two kernels its sum map is the composition of $q$ with $(z,w)\mapsto(z+w,z-w)$ of degree $4N^2$, and each of the two kernels has order $N$. Multiplication by $\sqrt{-3}$ on $A$ exchanges $\ker(j-1)$ and $\ker(j+1)$, since it has opposite diagonal entries and is a unit at $p$. It descends to an isogeny $E_+\to E_-$ of degree three. Composing gives the stated degree twelve. Both kernels are transverse to the two CM lines, so the two quotient curves have the asserted exact nonmaximal endomorphism order.

Finally the Kummer congruence for $D,Y^0$ over $L$ is precisely $\delta_N(Y^0)=j\delta_N(D)$, using $C=\ker(j-1)$ in the descending isogeny result. Its graph condition kills the obstruction to lifting the pair by $\widehat q$. The kernel of $\widehat q$ has no nonzero $L$-rational point: it is the scalar quotient of $A[N]^2$ by $\Gamma_j$, and the scalar $-1$ occurs over $L$. The unique lift is thus fixed under the descent datum, since $(D,Y^\epsilon)$ is already $L_0$-rational. The identity $\widehat q^*\lambda_{\rm prod}=N\lambda_J$ gives the height claim. This is a geometric descent and a sharp obstruction to splitting over its field of descent. It gives no uniform nonvanishing assertion for the original class.