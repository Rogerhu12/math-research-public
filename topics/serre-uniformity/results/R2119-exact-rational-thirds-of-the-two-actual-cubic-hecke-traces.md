# Exact rational thirds of the two actual cubic Hecke traces

**Proved.** Assume the actual B2 hypotheses of
[the ternary block construction](R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md),
and suppose $p>37$ and $v_3(p+1)=1$. Put
$$
 p+1=3m,\qquad M=\mathbf Q(\omega),\qquad
 J=1728-3u^2,\qquad Y=u/24,\qquad d=J/1728=1-Y^2.
$$
Thus $m$ is even and prime to three. Let $T=M(\sqrt[3]d)$, let $L$ be the actual projective $p$-field, and put $\mathcal F=TL$. The three actual blocks on $A:y^2=x^3+1$ are $S_0,S_1,S_2$. Use the orientations
$$
 \sigma S_j=S_{j+1},\qquad
 \tau(\sqrt[3]d)=\omega\sqrt[3]d,\qquad
 \tau S_j=[\omega^{-1}]S_j,\qquad
 cS_j=S_{-j},
$$
where $c$ is complex conjugation. Choose a rational representative $\kappa_p$ of the cubic character of $L/M$ with
$$
               \sigma\sqrt[3]{\kappa_p}=\omega^{-1}\sqrt[3]{\kappa_p}.
$$
Both cube roots are chosen real. Set
$$
 \xi_\pm=d^2\kappa_p^{\pm1},\qquad
 E_\pm:y^2=x^3+\xi_\pm^2,\qquad
 W_\pm=S_0+[\omega^{\pm1}]S_1+[\omega^{\mp1}]S_2.
                                                               \tag{1}
$$
Regard $E_\pm$ as $A$ over $\mathcal F$ by
$$
        (X,V)\longmapsto
          \left(\frac{X}{(\sqrt[3]{\xi_\pm})^2},\frac V{\xi_\pm}\right).
                                                               \tag{2}
$$
Then $W_\pm$ are rational points of $E_\pm$ and
$$
                             W_\pm\in6E_\pm(\mathbf Q).          \tag{3}
$$
There are unique $Q_\pm\in E_\pm(\mathbf Q)$ such that $3Q_\pm=W_\pm$ and their images in $A(\mathcal F)$ are in the formal group at every place over three. They are even rational points and satisfy the exact identity
$$
                                  S_0=Q_++Q_-                  \tag{4}
$$
on $A(\mathcal F)$. At least one has infinite order.

For $Q_i\ne O$ write $Z_i=V(Q_i)/\xi_i$ and define
$$
 c_i=\left[\frac{Z_i-1}{Z_i+1}\right]\in\mathbf Q^\times/\mathbf Q^{\times3}.
$$
Put $c_i=1$ when $Q_i=O$, and put
$$
                    \kappa_2=\left[\frac{Y-1}{Y+1}\right].
$$
There are $a,b\in\mathbf F_3$ for which
$$
                             c_+c_-=\kappa_2^m d^a\kappa_p^b.   \tag{5}
$$
For any rational representatives $C_i$ of $c_i$, the two specified cubic curves
$$
                    \frac{V_i^3}{C_i^2}-C_i^2U_i^3
                                           =2\xi_i Z_i'^3       \tag{6}
$$
both have rational points obtained from the very same decomposition (4).

The assertion covers both $p\equiv5$ and $11\pmod {12}$, integral and nonintegral $J$, and both possible valuations of $u$ at three in B2. It is a necessary condition on the actual exceptional curve. No exclusion of all such curves follows merely from the rational points in (6).

## 1. The fields and transformation laws

The earlier block theorem gives
$$
 \operatorname{Gal}(\mathcal F/M)=C_3\times C_{p+1},\qquad
 \operatorname{Gal}(\mathcal F/\mathbf Q)
                       =(C_3\times C_{p+1})\rtimes\langle c\rangle,
                                                               \tag{7}
$$
with $c$ acting by inversion. In particular $T\cap L=M$. Every completion of $\mathcal F$ at two is $\mathbf Q_2(\omega)$. These facts include the independence of the wild cubic character of $T$, the dyadic triviality of that character, and the projective order two of dyadic Frobenius in $L$.

The actual points satisfy
$$
 S_0+S_1+S_2=O,\qquad
          \delta_{1-\omega}(S_j)=\kappa_2^{2m}
                              \quad\text{in }\mathcal F^\times/\mathcal F^{\times3}.
                                                               \tag{8}
$$
The displayed class is nonzero. The binary cubic remains nontrivial in $\mathcal F$ by its dyadic ramification, whereas $T$ and $L$ are unramified there.

The identities in (1) give
$$
 \sigma W_\pm=[\omega^{\mp1}]W_\pm,\qquad
 \tau W_\pm=[\omega^{-1}]W_\pm,\qquad cW_\pm=W_\pm .
$$
The subgroup of $C_{p+1}$ fixing its cubic quotient fixes these points. Under (2), precisely these laws describe a rational point of $E_\pm$. This proves their rationality, including when a point is zero or torsion.

The normalization of $\kappa_p$ fixes the subscripts. If the opposite generator is used for its Kummer line, the two signs are exchanged.

## 2. Full two-descent makes each block even

For $A$ over $\mathcal F$, full two-descent consists of the square classes
$$
                          [x+1],\quad[x+\omega],\quad[x+\omega^2].
                                                               \tag{9}
$$
Their product is one. The two ratio classes determine all three entries, since in the exponent-two class group the product of the ratios equals the first entry.

We recall why every actual neighbor has the same vector in (9). On the full projective level-three cover use the Hesse parameter $h$ and its necklace coordinate $t$,
$$
 t=3h\frac{h^3+8}{h^3-1},\qquad
 \left(\frac{h^2-2\nu h-2\nu^2}{h^2-2h-2}\right)^2
                                    =\frac{t-12\nu}{t-12}
                       \quad(\nu=\omega,\omega^2).              \tag{10}
$$
The two square roots give the two labeled characters of the Klein four cover. A degree-$p$ isogeny reverses its symplectic determinant at three. Since $p\equiv-1\pmod3$, this exchanges the two labels. Consequently, for every actual cyclic kernel $H$,
$$
 \left[\frac{x(R_H)+\nu}{x(R_H)+1}\right]
          =\left[\frac{x(R)+\nu^{-1}}{x(R)+1}\right]
                    \quad\text{in }\mathcal F^\times/\mathcal F^{\times2}.
                                                               \tag{11}
$$
Here $R$ is the original marked point and $x(R_H)=-t_H/12$. Equation (10) fixes the constants in (11). Non-CM excludes the branch values where a displayed denominator vanishes.

Thus the vector (9) of $R_H$ is independent of $H$. A block has even cardinality $m$. The homomorphism property of full two-descent gives
$$
                              S_j\in2A(\mathcal F).
$$
It follows that $W_\pm\in2A(\mathcal F)$.

This divisibility descends rationally. Let $V=E_i[2](\mathcal F)$. It is the full two-torsion module. The normal subgroup
$$
                         C_3=\operatorname{Gal}(\mathcal F/L)
$$
acts without invariants on $V$, because $\xi_i$ has a nontrivial $d^2$ factor and the three two-torsion abscissas are
$$
                  -(\sqrt[3]{\xi_i})^2,\quad
                  -\omega(\sqrt[3]{\xi_i})^2,\quad
                  -\omega^2(\sqrt[3]{\xi_i})^2.
$$
Since three is invertible on $V$, $H^1(C_3,V)=0$. Inflation-restriction and $V^{C_3}=0$ imply
$$
                  H^1(\operatorname{Gal}(\mathcal F/\mathbf Q),V)=0.
$$
The Kummer restriction map has this group as its possible kernel. Hence
$$
                                  W_i\in2E_i(\mathbf Q).         \tag{12}
$$

## 3. The exact cubic classes make each trace three-divisible

Put $\pi=1-\omega$. Using (8),
$$
 \begin{split}
 W_+&=\pi\bigl((1+\omega)S_0+[\omega]S_1\bigr),\\
 W_-&=(1-\omega^2)\bigl((1+\omega^2)S_0+[\omega^2]S_1\bigr).
 \end{split}                                                     \tag{13}
$$
The $\pi$-Kummer map on $A/M$ is given by $y-1$, with its extended values at the kernel. The automorphism $[\omega]$ leaves that map unchanged. The two points inside parentheses in (13) therefore have class
$$
                        \delta_\pi(S_0)^2\delta_\pi(S_1)=1
$$
by (8). Both belong to $\pi A(\mathcal F)$. Since $1-\omega^2$ is a unit times $\pi$ and $\pi^2=-3\omega$, this proves
$$
                                   W_i\in3A(\mathcal F).         \tag{14}
$$

Every nonzero three-torsion point of $A$ outside $\{O,(0,\pm1)\}$ has abscissa satisfying $x^3=-4$, as follows from
$$
                              \psi_3(x)=3x(x^3+4).
$$
It generates the ramified cubic extension obtained by adjoining $\sqrt[3]2$ to $M_2$. By the dyadic property of $\mathcal F$, these points are absent. Under (2) we get exactly
$$
                        E_i[3](\mathcal F)=\{O,(0,\pm\xi_i)\}.
                                                               \tag{15}
$$
This subgroup is rational. The abelianization of (7) has exponent two, so
$$
 H^1\bigl(\operatorname{Gal}(\mathcal F/\mathbf Q),E_i[3](\mathcal F)\bigr)
                       =\operatorname{Hom}(\operatorname{Gal}(\mathcal F/\mathbf Q),C_3)
                       =0 .
$$
Kummer restriction applied to (14) gives $W_i\in3E_i(\mathbf Q)$. Combining it with (12) proves (3).

## 4. The unique formal thirds

Take any rational $Q_i$ with $3Q_i=W_i$. Its class modulo $2E_i(\mathbf Q)$ is zero by (12), since multiplication by three is the identity on that quotient. Thus $Q_i=2D_i$ for a rational point $D_i$.

We show that every such $Q_i$, viewed on $A$, has smooth reduction at three. For $D_i\ne O$ put $z=V(D_i)/\xi_i\in\mathbf Q$. If $z=0$, then $D_i$ is two-torsion and $Q_i=O$. For $z\ne0$ the doubling identity on $A$ is
$$
                       y(2D_i)=\frac{z^4+18z^2-27}{8z^3}.        \tag{16}
$$
If $v_3(z)<0$, then $D_i$ is formal, and its double is formal. If $v_3(z)=0$, the point has nonzero ordinate in characteristic three and is smooth, so its double is in the smooth subgroup. Finally, for the integer $t=v_3(z)>0$, the numerator of (16) has valuation exactly three. Hence
$$
                             v_3(y(2D_i))=3-3t\le0 .
$$
A negative valuation puts the point in the formal group, while valuation zero gives smooth affine reduction.

The ordinate of $Q_i$ in the normalized equation of $A$ is rational. The special fibre has equation
$$
                               y^2=(x+1)^3.
$$
When the ordinate is a unit, its residue is $\pm1$, and the unique cube root in the residue field makes the abscissa zero. Thus the smooth reduction of $Q_i$ is one of
$$
                                O,\quad(0,1),\quad(0,-1).
$$
These points form the rational subgroup of order three. Translating $Q_i$ by a unique element of (15) places it in the formal group. Its rational ordinate gives the same choice at every place above three. The translation preserves $3Q_i=W_i$ and preserves evenness.

The [all-height theorem](R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md)
puts $S_0$ in this same formal group and proves it has infinite order. Also
$$
                                  W_++W_-=3S_0.
$$
Therefore $S_0-Q_+-Q_-$ is a formal three-torsion point. The displayed polynomial $\psi_3$ has no root with negative valuation, so the formal group has no nonzero three-torsion over any finite extension. This proves (4), and the infinite order of $S_0$ proves that at least one $Q_i$ has infinite order.

The other exact block identities follow by applying $\sigma$ to (4),
$$
                    S_j=[\omega^{-j}]Q_++[\omega^j]Q_- .
                                                               \tag{17}
$$

## 5. The two rational cubic covers of the actual points

The nonzero formal $Q_i$ cannot have $Z_i=\pm1$. Its equation on $E_i$ gives
$$
                 Z_i^2-1=\xi_i\left(\frac{X(Q_i)}{\xi_i}\right)^3 .
                                                               \tag{18}
$$
In rational cube classes, (18) implies
$$
                     [\xi_i(Z_i-1)]=c_i^2,\qquad
                     [\xi_i(Z_i+1)]=c_i^{-2}.                   \tag{19}
$$
The first is the usual rational descent map for the dual three-isogeny into $E_i$, evaluated by $V-\xi_i$. On $\mathcal F$ the coefficient $\xi_i$ is a cube, so (19) is also the $\pi$-Kummer class of the normalized point on $A$.

Applying that homomorphism to (4) and using (8) yields
$$
                      (c_+c_-)^2=\kappa_2^{2m}
                                  \quad\text{in }\mathcal F^\times/\mathcal F^{\times3}.
$$
Squaring is invertible in a group of exponent three. The kernel of
$$
             \mathbf Q^\times/\mathbf Q^{\times3}
                           \longrightarrow\mathcal F^\times/\mathcal F^{\times3}
$$
is exactly $\langle d,\kappa_p\rangle$. Indeed restriction first to $M$ is injective by the quadratic norm. The group $C_3\times C_{p+1}$ in (7) has a two-dimensional space of cubic characters, and its two Kummer generators are $d,\kappa_p$. This proves (5).

For any representatives $C_i$, equations (19) give rational $U_i,V_i$ with
$$
                  \xi_i(Z_i-1)=C_i^2U_i^3,\qquad
                  \xi_i(Z_i+1)=C_i^{-2}V_i^3 .
$$
Subtracting proves (6) with $Z_i'=1$. If $Q_i=O$, its class is trivial and (6) has a rational point at infinity. A change of the representative $C_i$ by a cube changes the coordinates accordingly.

Thus the simultaneous covers have specified rational points arising from the original Hecke orbit. The remaining task is a global restriction on their joint occurrence as $d,\kappa_p$ and the original curve vary. The present theorem does not establish that restriction.

## Earlier inputs

* [The actual sextic trace and simultaneous covers](R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers.md), Section 3 for the full marked Hesse identities.
* [The ternary block construction](R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family.md), Sections 1–3 for the actual fields, cubic Kummer values and dyadic completions.
* [Every actual B2 block has infinite order at all heights](R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md), for the formal property of every block.
