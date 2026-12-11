# Binary orientations remove the Gaussian exception and every higher p-conductor

**Proved.** Let $p>3$, $p\equiv3\bmod4$, and let $E/\mathbf Q$ be non-CM with actual nonsplit-normalizer image at $p$. Write $J=j(E)$, $K$ for the Cartan field and
$$
                       T_0=\mathbf Q(\sqrt{-pD_K}).
$$
For **every** imaginary quadratic order discriminant $D$ prime to $p$ and every $a\ge1$,
$$
                    H_{Dp^{2a}}(J)\in
                             N_{T_0/\mathbf Q}(T_0^\times).          \tag{1}
$$
In particular this holds for $D=-4$ and for $p$ inert as well as split in the CM field. Each value is also a norm from the constant real quadratic field $\mathbf Q(\sqrt{-pD_F})$, where $D_F$ is the fundamental discriminant of $\mathbf Q(\sqrt D)$. Hence its cleared integer $B^{h(Dp^{2a})}H_{Dp^{2a}}(J)$ is a global norm from $\mathbf Q(\sqrt{D_KD_F})$, as in [the double-norm theorem](R2119-the-conductor-p-cm-value-is-always-a-double-norm-for-p-three-mod-four.md).

There are also separate identities
$$
        -H_{-p}(J)\in N_{T_0/\mathbf Q}(T_0^\times),\qquad
         H_{-4p}(J)\in N_{T_0/\mathbf Q}(T_0^\times).                 \tag{2}
$$
These statements are equally valid as norm identities over the function field of $X_{\rm ns}^+(p)$, with its orientation quadratic class in place of $D_K$. No local exceptional set is used.

## 1. The sign coordinate transported by odd isogenies

Put
$$
              w=\gamma_3(\tau)=E_6(\tau)/\eta(\tau)^{12},
                      \qquad w^2=j(\tau)-1728.
$$
Here $\eta$ is Dedekind's eta function. The usual elliptic modular identities $E_4^3-E_6^2=1728\eta^{24}$ give the square identity. Under each of the generators $\tau\mapsto\tau+1$ and $\tau\mapsto-1/\tau$ the function $w$ changes sign, by the eta transformation formulas. Thus its character is the sign of the permutation of nonzero two-torsion. These formulas also follow from the Tate discriminant and the discriminant of the binary-root cubic (J.-P. Serre, *A Course in Arithmetic*, 1973, Chapter VII).

An odd-degree cyclic isogeny transports this orientation. For a $p$-line $L$, write $w_L$ for the resulting sign coordinate on $E/L$. The ratio $w_L/w$ is a rational function on the moduli space of the cyclic isogeny, and at the given curve belongs to its line field $F_L$. Indeed both numerator and denominator change by the same binary sign, and their simultaneous negation has no effect on the ratio. This is a statement about the oriented moduli problem and does not require a choice of a rational square root at the original point.

The field inclusion $T_0\subset F_L$ was proved in §1 of the double-norm theorem, using the scalar and split-reflection elements in a line stabilizer. Consequently every product over the $p+1$ lines of $1\pm w_L/w$, or of $w_L/w$, is a $T_0$-norm. Over the generic normalizer curve the same proof uses the stabilizers of the generic marking. Since $(p+1)/2$ is even, $w^{p+1}=(j-1728)^{(p+1)/2}$ is a rational square, hence a norm.

## 2. The Gaussian initial level

Take
$$
                         G(j)=\prod_L w_L .
$$
Simultaneous orientation reversal preserves this product. It is regular away from the cusp on the $j$-line, so is a rational polynomial in $j$. Its square is
$$
       G(j)^2=\prod_L(j(E/L)-1728)
                         =\Phi_p(j,1728)=H_{-4p^2}(j)^2 .
$$
The last identity uses the cyclic CM lattice description at the Gaussian curve: $p$ is inert, and its $p+1$ subgroups are paired by the projective involution $i$, giving the order of conductor $p$ with multiplicity two.

The sign is positive. To see it take representatives $\tau\mapsto p\tau$ and $\tau\mapsto(\tau+2b)/p$, $0\le b<p$, all identical on the binary marking. From $w\sim q^{-1/2}$ their leading terms multiply to
$$
                q^{-(p+1)/2}\prod_{b=0}^{p-1}\zeta_p^{-b}
                                  =q^{-(p+1)/2}.
$$
The monic polynomial $H_{-4p^2}(j)$ has the same leading term. Thus $G(j)=H_{-4p^2}(j)$. Section 1 proves that this polynomial is a $T_0$-norm on the normalizer curve, covering the even unit index missed by a square-level Hecke norm alone.

## 3. All the conductor recurrences

Fix $D$ prime to $p$, put $H_a=H_{Dp^{2a}}$, $\varepsilon=(D/p)$ and $u=[\mathcal O_D^\times:\{\pm1\}]$. The Hecke products are
$$
 \begin{aligned}
  \prod_L H_0(j(E/L))&=H_0(J)^{1+\varepsilon}H_1(J)^u,\\
  \prod_L H_1(j(E/L))&=H_0(J)^{(p-\varepsilon)/u}H_2(J),\\
  \prod_L H_a(j(E/L))&=H_{a-1}(J)^pH_{a+1}(J)\quad(a\ge2).
 \end{aligned}                                                       \tag{3}
$$
These are polynomial identities in $J$. At the maximal local order there are $1+\varepsilon$ horizontal kernels; the descending ones are identified in groups of $u$ by units. At the first positive conductor each curve has one ascending and $p$ descending kernels. Counting the preimages of each original class gives $(p-\varepsilon)/u$ in the second formula. At subsequent levels the ascending preimage multiplicity is $p$. The same calculation works if $D$ already has conductor away from $p$.

All left sides are $T_0$-norms by the line fields. The initial value $H_1(J)$ is a norm when $u$ is odd, since $1+\varepsilon$ is even. The sole even-unit case is $D=-4$, treated in §2. In every case $(p-\varepsilon)/u$ is even: for $u=2$ it is $(p+1)/2$, and for $u=3$ it is the even integer $(p\mp1)/3$. Thus the second formula proves (1) for $a=2$, and the last proves it for all $a$ by induction.

The nilpotent endomorphism argument of §2 of the double-norm theorem applies to every order of positive $p$-conductor, without a splitting assumption. Its root field contains $\mathbf Q(\sqrt{-pD_F})$. Thus $H_a(J)$ is a norm from that field too. Its degree $h(D)(p-\varepsilon)p^{a-1}/u$ is even, so clearing the denominator multiplies by a rational square. Multiplication of Hilbert symbols and Hasse–Minkowski give the additional norm assertion.

## 4. The two trace-zero diagonal factors

Define
$$
                    G_+(j)=\prod_L(w-w_L),\qquad
                    G_-(j)=\prod_L(w+w_L).
$$
They too are rational polynomials on the $j$-line, and their values are $T_0$-norms by §1. Their product is $\Phi_p(j,j)$. Its diagonal cyclic isogenies occur in dual pairs, except for the ones fixed by duality. In characteristic zero a non-CM curve has no degree-$p$ self-isogeny. For a CM curve a fixed cyclic kernel gives an endomorphism equal to its dual up to an automorphism. Except for the elliptic points this means the endomorphism has trace zero, square $-p$, and its order is either $\mathcal O_{-p}$ or $\mathcal O_{-4p}$. At the elliptic points an endomorphism whose quotient by its conjugate is a unit has norm a square or twice or three times a square, so cannot have prime norm $p>3$. Thus they give no additional fixed kernels.

The nonfixed dual points contribute with equal multiplicity to the **same** $G_+$ or $G_-$, since an odd isogeny and its dual have the same binary sign. Their contribution to each is therefore a square. At a trace-zero CM point the diagonal intersection is simple: on a local complex period the derivative of the self-isogeny action is $-1$. Its unique cyclic kernel contributes once. For the order $-p$ the endomorphism $\pi$ is congruent to the identity modulo two, since $(1+\pi)/2$ belongs to that order. It therefore preserves the binary orientation and gives a root in $G_+$. In the order $-4p$, $\pi$ modulo two is a nonidentity unipotent, a transposition, giving a root in $G_-$. The CM invariants here are not zero or $1728$.

The leading coefficients fix the rational square classes. With the cusp representatives of §2, the canonical quotient term dominates $w$ and the other $p$ quotients are smaller than $w$. Thus the leading terms of $G_+,G_-$ are respectively $-j^p,+j^p$. Consequently for rational polynomials $Q_+,Q_-$,
$$
             G_+(j)=-H_{-p}(j)Q_+(j)^2,\qquad
             G_-(j)= H_{-4p}(j)Q_-(j)^2 .
$$
Evaluating at the non-CM point, all factors are nonzero, giving (2). In particular the two primitive prime-ramified tests cannot be treated as independent unexplained local signs.
