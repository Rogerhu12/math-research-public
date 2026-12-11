# R1911 — Binary ray class convolutions and the exact old part of the ramified one-logarithm test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-binary-ray-class-convolutions-and-the-exact-old-part-of-the-ramified-one-logarithm-test.md)。以下保留全部证明正文。

# Binary ray class convolutions and the exact old part of the ramified one-logarithm test

Use the rational sources of discriminant $-w$ with the single marking root of [the ordered cluster calculation](../notes/2026-12-11-simultaneous-large-class-numbers-in-an-ordered-cluster-with-a-common-rough-divisor.md). Thus $w\equiv3\bmod4$, $K=\mathbf Q(\sqrt{-w})$, $q$ is inert in $K$, and $w,q$ are distinct good primes for $E:y^2=x^3+225$ of conductor $N=24300$. Put $L=Nw$. For $p\mid n$ as in [the common-modulus test](../notes/2026-12-11-the-common-squarefree-modulus-on-a-fixed-genus-and-the-rational-frobenius-projection.md), $p>11$ and $q,w\equiv-1\bmod p$. Write $f(y)\in\mathbf F_p$ for the same coordinate of
$$
                     [d_w](Y(y)+\pi_w Y(y))
$$
after taking its $p$-projection. Here $Y$ clears the cuspidal images of the fixed modular parametrization. Choose integer lifts $\widetilde f(y)$ at the marked supersingular vertices. Use the torus $T=(\mathcal O_K/q)^\times/\mathbf F_q^\times$ of the oriented $q$-lines, a nonzero logarithm $\ell:T\to\mathbf F_p$, a primitive $p$-th root $\zeta$, and $\chi=\zeta^\ell$.

We construct a sum $G_\chi$ of products of binary theta series with opposite characters, giving a cusp form in $S_2(\Gamma_0(Lq^2))$ with trivial character and $W_{q^2}=+1$. It has the exact decomposition
$$
            G_\chi=V_q U_qG_\chi+G_\chi^{\rm new},
             \qquad U_qG_\chi\in S_2(\Gamma_0(L)),                  \tag{1}
$$
where the remainder is new at $q$ and $V_q$ substitutes $X^q$ in a series in $X=\mathbf e(\tau)$, $\mathbf e(t)=\exp(2\pi i t)$. Denote the original sum over **all** rational sources $x$ of the specified discriminant and marking by
$$
                    S_0=\sum_x\sum_{U\subset x[q]}
                                      \ell(U)\,f(y_{x,U}) .
$$
The origin for $\ell(U)$ is immaterial at each source since the sum over the $q$-quotients is zero. If $F_E=\sum_{m\ge1}a_m(E)X^m$ is the normalized newform, we prove at **every** coefficient that
$$
        \boxed{\quad
           U_q\,\frac{G_\chi-G_{\chi^{-1}}}{4(\zeta-1)}
                  \equiv S_0(F_E+V_w F_E) \pmod{\zeta-1}.
                     \quad}                                        \tag{2}
$$
The quotient has integral coefficients at $\zeta-1$. No coprimality of $p$ with a class number is needed.

## 1. The marked Hom lattice

For each source $x$ and marked supersingular target $y$ take
$$
         M_{xy}=\operatorname{Hom}_N(x,y)
                 =\{v:x\to y:\ v(C_x)\subset C_y\},
                   \qquad Q(v)=\deg v .
$$
Here $C_x,C_y$ are the cyclic markings of order $N$. The inclusion allows a kernel meeting the marking. Write $a_y=|\operatorname{Aut}_N(y)|$. All Hom and automorphism groups are geometric. This positive quaternary lattice has level $L$ and polar determinant $L^2$. Away from $w$ the local Hom lattice is the full matrix lattice with lower-left entry in $N\mathbf Z_t$ at each place $t$, in bases adapted to the markings. The determinant form is scaled by a unit depending on the bases. These descriptions follow from the supersingular Hom description on the Tate modules, since the full morphism spaces are taken over a common field where Frobenius is scalar. They give a hyperbolic pair and an $N$-scaled hyperbolic pair, also at two. At $w$ one has the maximal order of the division algebra with its norm, up to unit scaling, with two unramified binary norm blocks scaled by a unit and by $w$ times a unit. This gives the asserted level and determinant. In particular
$$
                         \Theta_{xy}=\sum_{v\in M_{xy}}X^{\deg v}
$$
has weight two on $\Gamma_0(L)$ with trivial character.

At a given $x$ use the embedding of $K$ by its oriented Frobenius. Its maximal order preserves the marking. Write the endomorphism algebra in the form
$$
        K+K\iota,\qquad \iota^2=-1,\qquad \iota a=\bar a\iota .
$$
Indeed $(-w,-1)$ is ramified at $w$ by $w\equiv3\bmod4$ and at infinity, split at all other odd primes and hence also at two. Conjugacy of the embeddings gives this description with the specified $K$. At $q$ identify the Tate lattice with the unramified quadratic integers as a module over $\mathcal O_{K,q}$. In these coordinates $\iota(z)=b_x\bar z$ with $b_x\bar b_x=-1$, so $b_x$ is a unit and $\iota$ integral there.

Choose $t_y\in\operatorname{Hom}_N(y,x)$ of degree $d_y$ prime to $q$, possible by the local description at $q$. These choices may depend on $x$. For a fixed $w$ they may be made once for all $q$ outside the prime divisors of finitely many degrees. The lattice
$$
              J=t_y M_{xy}\ \subset\ K+K\iota
$$
is stable on the right by $\mathcal O_K$. In the notation $t_yv=A+B\iota$ one has
$$
                        Q(v)=(\mathrm N A+\mathrm N B)/d_y .
$$
The completion of $J$ at $q$ is the full direct sum of the two local integer rings, by the matrix model $z\mapsto Az+B b_x\bar z$. We use the same letters for residues at $q$ and extend every multiplicative character by zero at the zero residue.

Define
$$
 \begin{split}
 G_{\chi,x,y}(\tau)&=\chi(b_x)
             \sum_{v\in M_{xy}}\chi^{-1}(A)\chi(B)X^{\deg v},\\
 G_\chi(\tau)&=\sum_x\sum_{[y]}\frac{\widetilde f(y)}{a_y}
                                               G_{\chi,x,y}(\tau).
 \end{split}                                                       \tag{3}
$$
For the $q$-line $U=\mathbf F_q z$ we use $\chi(U)=\chi(z)$ in the chosen coordinates, and likewise for the logarithm. The factor $\chi(b_x)$ normalizes the input rather than the output line of the matrix. If $t_yv$ has rank one modulo $q$, both $A,B$ are units there and its kernel line is characterized by
$$
                           z/\bar z=-B b_x/A .
$$
Thus its weight in (3) is $\chi(z)^2$. Left multiplication by $t_y$ leaves the kernel unchanged. The zero matrix gives zero weight.

## 2. Two binary factors, including nonprincipal lattices

Put $I=J\cap K$, $I'\iota=J\cap K\iota$, interpreted in the indicated summands. They are full fractional ideals of $\mathcal O_K$ by right stability. Choose representatives $(r,s)$ for the finite gluing quotient $J/(I\oplus I'\iota)$. For $\rho=\chi$ or $\chi^{-1}$ put
$$
       \theta_{r,I,\rho}(\tau)
                    =\sum_{\alpha\in r+I}
                            \rho(\alpha)\mathbf e(\mathrm N\alpha\,\tau/d_y).
$$
The corresponding definition for $s,I'$ uses the same $d_y$. Then
$$
               G_{\chi,x,y}=\chi(b_x)
                   \sum_{(r,s)}\theta_{r,I,\chi^{-1}}\theta_{s,I',\chi}.
                                                                    \tag{4}
$$
The individual expansions can have fractional indices. These are weight-one binary theta components on a finite level, by taking residue classes modulo $qI$ or $qI'$ and using the norm divided by $d_y$. The components occur in the dual lattices since the original gluing pairs integrally with both summands. The products in (4) have integral indices by construction.

Here is an ideal description of each factor. Extend $\rho$ to a finite character $\widetilde\rho$ of $C(q)$, using the convention $\widetilde\rho((\alpha))=\rho(\alpha\bmod q)$ for principal fractional ideals prime to $q$. The local subgroup is $T$ by the ring class sequence, so extension exists by the character extension property of finite abelian groups. One can take a $p$-power character by keeping its $p$-part, but its order need not be $p$ if $p\mid h(-w)$. The actual products (3)–(4) require only the original character of order $p$.

For the coset $r+I$ define
$$
       \mathfrak d=(r)+I,\qquad
       \mathfrak m= I\mathfrak d^{-1},\qquad
       c_r=[(\alpha_0)\mathfrak d^{-1}]_{\mathfrak m},
$$
where $\alpha_0\in r+I$ is nonzero and a unit at $q$, and the bracket is the ordinary ray class modulo the integral ideal $\mathfrak m$. Such a choice is possible because $I_q=\mathcal O_{K,q}$. Both $\mathfrak d$ and $\mathfrak m$ are prime to $q$. Let $u_r$ count signs preserving the coset $r+I$. Then
$$
 \theta_{r,I,\rho}
   = u_r\widetilde\rho(\mathfrak d)
      \sum_{\substack{\mathfrak a\text{ integral},\
                                  (\mathfrak a,\mathfrak m q)=1\\
                                    [\mathfrak a]_{\mathfrak m}=c_r}}
                    \widetilde\rho(\mathfrak a)
                       \mathbf e(\mathrm N\mathfrak d\,\mathrm N\mathfrak a\,
                                                            \tau/d_y).
                                                                    \tag{5}
$$
Indeed $\mathfrak a=(\alpha)\mathfrak d^{-1}$ has exactly the indicated class since $\alpha/\alpha_0$ is one modulo $\mathfrak m$ locally at its prime divisors. Conversely a ray generator gives a vector of the required coset there and integrality in $\mathfrak d$ imposes all remaining local conditions. The allowed generators differ by the $u_r$ signs, with equal character values. This includes $r=0$ with $\mathfrak m=(1)$. Formula (5) uses partial ray classes directly and entails no division by a ray class number before reduction.

## 3. The local transformation at $q$

For the theta sum of a single pair $x,y$ with $\tau$ replaced by $\tau/q$, use the lattice $qM_{xy}$ with form $Q/q$. Its level is $Lq$, its dual $M_{xy}^\vee$ for the original polarization. The finite Weil module has old part at the zero coset for (3) and the new quadratic space $M_{xy}/qM_{xy}$ at $q$ with phase $Q/q$. On the old part the zero vector is fixed under $\Gamma_0(L)$ in the finite action. For example lift an old residue to an element of $\Gamma_0(Lq)$ trivial modulo $q$. The total zero vector has trivial character by the square determinant and the $q$ action of the lift is trivial. This also checks the local scalar convention.

The color $\chi^{-1}(A)\chi(B)$ is invariant under simultaneous rational unit dilation. On the split four-dimensional space the normalized Fourier scalar has sign $+1$. For either nontrivial $\rho=\chi^{\pm1}$ and the standard additive character $\psi$ of $\mathbf F_q$, the one-factor transform is
$$
  \sum_{z\in\mathbf F_{q^2}}\rho(z)
           \psi\big(-\operatorname{Tr}(z\bar u)/d_y\big)=q\rho(u).
$$
For $u=0$ both sides vanish. At a nonzero argument, scaling out the frequency gives the factor $\rho(u)$ by conjugation and triviality on rational units. For the remaining Gauss sum, sum over rational lines. The unique trace-zero line has character value one since its square is rational and the character has odd order. Each other line has additive sum $-1$ on its nonzero points and all character values on the line set sum to zero. This proves the formula. The product transform is therefore fixed after the factor $q^{-2}$.

Returning to the unscaled variable in (3), conjugation by $\operatorname{diag}(q,1)$ takes $\Gamma_0(Lq^2)$ to matrices in $\Gamma_0(L)$ diagonal modulo $q$. A representative
$$
       W=\begin{pmatrix}q^2 a&b\\Lq^2 c&q^2 d\end{pmatrix},
                               \qquad\det W=q^2
$$
of $W_{q^2}$ becomes, up to a scalar, $\left(\begin{smallmatrix}qa&b\\Lc&qd\end{smallmatrix}\right)$, antidiagonal at $q$. The two checks give the required modularity and the sign $+1$. For cuspidality act locally by right multiplication by an element $t\in\mathbf F_{q^2}^\times$ of norm one with $\chi(t)^2\ne1$. Such an element exists because the norm-one group maps to the square subgroup of $T$ and $p$ is odd. This is an isometry commuting with the finite Weil transformations. On the color it acts by the nontrivial factor $\chi(\bar t/t)$ or its inverse, whereas the zero coset is fixed. Thus the coefficient of that coset after any slash is zero, proving vanishing at the cusps by positive definiteness.

## 4. The old part in characteristic zero

For any coefficient of index $m$ after $U_q$, the maps of degree $qm$ with nonzero reduction are in bijection with pairs of a kernel line $U$ and a marked map out of $x/U$ of degree $m$, subject to exclusion of zero reduction of the composite. The latter exclusion can be dropped in the weighted sum. Indeed a map killing all $q$-torsion factors once through every line and contributes the sum of $\chi(U)^2$, which is zero. This also handles the zero map. Since the first isogeny carries the marking isomorphically, the factorization preserves exactly the inclusion in Section 1. Thus
$$
          U_q G_\chi
            =\sum_x\sum_U\chi(U)^2
                        \sum_{[y]}\frac{\widetilde f(y)}{a_y}
                                              \Theta_{x/U,y}.       \tag{6}
$$
In particular the resulting form is on level $L$ and is cuspidal since $U_q$ preserves cuspidality at the upper level.

For completeness, put $F=G_\chi-V_q U_qG_\chi$. Then $U_q F=0$ and $F|W_{q^2}=F$ since $V_q$ of a level-$L$ form has this sign by the same matrix conjugation as in Section 3. These two identities imply newness at $q$. Indeed take $W'=\left(\begin{smallmatrix}qA&B\\Lq C&q D\end{smallmatrix}\right)$ of determinant $q$ at level $Lq$. The matrices
$$
              W^{-1}\begin{pmatrix}1&i\\0&q\end{pmatrix} W',
                                  \qquad 0\le i<q,
$$
represent $\Gamma_0(Lq^2)\backslash\Gamma_0(Lq)$. They are integral of determinant one and the lower-left entry divided by $Lq$ runs through all residues modulo $q$ with constant nonzero lower-right residue. This follows by multiplication since $b,c,B,C$ are units at $q$. The trace of $F$ to level $Lq$ is consequently zero by $U_qF=0$ in weight two. This gives orthogonality to the first old space. The involution $W$ takes the first old space onto the other degeneracy image since
$$
               W=\begin{pmatrix}qa&b\\Lq c&q^2d\end{pmatrix}
                              \operatorname{diag}(q,1),
$$
with the first factor an Atkin–Lehner representative at level $Lq$. This proves (1).

## 5. Reduction and the bad indices

For the chosen primitive root $\zeta$ the identity
$$
                  \frac{\chi(z)^2-\chi(z)^{-2}}{4(\zeta-1)}
                                      \equiv\ell(z)\pmod{\zeta-1}
$$
holds on the line set. The antisymmetric difference of the two series (3) divided by the same denominator is integral at $\zeta-1$, since the two colors have identical support and agree after reduction. Applying the identity to (6) gives
$$
         \sum_x\sum_U\ell(U)\sum_{[y]}\frac{f(y)}{a_y}
                                                    \Theta_{x/U,y}. \tag{7}
$$

For any marked supersingular source $z$ and any positive $m=w^k m_0$ with $w\nmid m_0$ we claim
$$
             [X^m]\sum_{[y]}\frac{f(y)}{a_y}\Theta_{z,y}
                                      =a_{m_0}(E) f(z).            \tag{8}
$$
In counting maps of positive degree, postcomposition by the marked automorphism group acts freely, so the mass counts each kernel and compatible target marking once. The $w$ part is a relative Frobenius power since a supersingular elliptic curve has no nontrivial étale $w$-torsion. Its action on $f$ is trivial by the positive projection. When $(m_0,N)=1$ each kernel of order $m_0$ gives the unique transported marking. The full Hecke sum, with noncyclic kernels included, gives $a_{m_0}(E)$ by the newform relation and the clearing of cuspidal constants.

If $t\mid(m_0,N)$, first factor off the prime-to-$t$ kernel, carrying along the possible choices of the other marking components. At the final $t$-power step, of degree $t^e$, split into two cases. With kernel disjoint from the marked $t$-part, the kernel is cyclic and the target marking forced. These chains are precisely $U_t^e$ on marked points: at each step one takes a line other than the current marked line, so the marking maps isomorphically and a reverse step is excluded. Their full sum is zero since $a_t(E)=0$ at all $t\mid N$.

Otherwise the image of the old $t$-part has order at most $t^{v_t(N)-1}$. Fix the quotient curve and group the choices of target marking by their subgroup of order $N/t$. For any such subgroup containing the image, **all** cyclic lifts of order $N$ contain the image. Their sum of $Y$-values vanishes by the trace to level $N/t$ under the forgetting degeneracy. Indeed newness kills the trace of the differential, so the map obtained by summing along that fiber is constant in characteristic zero, and the constant is zero on the cusps by the choice of $Y$. This identity specializes at the good prime $w$. There are no extra elliptic-point multiplicities here: each level $N/t$ is divisible by nine, excluding an automorphism of order three preserving the cyclic marking, and divisibility by three excludes order four. These assertions follow from the absence of roots of $X^2+X+1$ modulo nine and of $X^2+1$ modulo three. Taking the positive projection preserves the zero sum. This proves (8) also in the bad case, since $a_{m_0}(E)=0$ then.

Finally $a_w(E)=0$ and $-w=1$ modulo $p$, so $a_{w^i}(E)$ reduces to one for even $i$ and zero for odd $i$. Thus $F_E+V_w F_E$ has coefficient $a_{m_0}(E)$ at $m$. The constant term of (7) vanishes by the full line logarithm sum. Substitution of (8) into (7) proves (2), including all powers of $q,w$ and the old primes.

In particular the old component of the divided difference is determined by the one original total $S_0$. The formulas give an ideal-theta convolution and a characteristic-zero new part whose reduction can be compared to it. They do not yet prove that the old component has nonzero reduction.
