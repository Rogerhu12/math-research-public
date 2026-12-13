# A real two-coordinate descent and a single original Fourier row recover every truncated valuation of the marked ordinary moment at both conjugate primes

Take the original $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, a large ordinary $p=\pi\bar\pi$, a place $\lambda$ over $\pi$, and its complex conjugate $\lambda^c$. Use the marked $\omega$ and the original $M_G$, $D$ and $B$ of the [two-prime calculation](2026-12-13-the-exact-two-prime-valuation-of-a-positive-hermitian-first-layer-test-for-the-original-ordinary-derivative.md). For a generator $T$ of $E[\pi]$, write $F_\chi(T)=\sum_{a\ne0}\chi(a)F([a]T)$. Take $H$ from the [fixed rational list](2026-12-13-a-fixed-finite-set-of-rational-torsion-translates-gives-an-exact-connected-tame-leading-term-and-an-opposite-etale-unit-at-every-large-split-prime.md) for $r=1$, so $v_\lambda H_{\omega^{-1}}(T)=1/(p-1)$ and $v_{\lambda^c}H_{\omega^{-1}}(T)=0$. Define the two group-ring readings
$$
   A(\chi)=\pi^{-1}D_\chi(T)H_{\chi^{-1}}(T),\qquad
   C(\chi)=(\bar\pi/\pi)B_\chi(T)H_{\chi^{-1}}(T).                    \tag{1}
$$
At the trivial character use zero: equivalently retain the actual sums in (1), which are zero by the odd unit weight of $D,B$. These products are independent of the primitive generator. Up to one fixed old integer their full coefficient rows belong to $\mathcal O_K[\mathbf F_p^\times]$. For $\chi=\omega$ put $m=v_\lambda M_G(p)$, $t=v_{\lambda^c}D_\omega(T)$, with $X=\gamma-1=p$ the first positive ordinary weight. Then
$$
 \begin{array}{c|cc}
     &\lambda&\lambda^c\\ \hline
 A(\omega)&m&t\\
 C(\omega)&t&m .
 \end{array}                                                          \tag{2}
$$
At every complex embedding the two original rows have the same absolute value. In particular $A(\omega)\overline{A(\omega)}=C(\omega)\overline{C(\omega)}$.

Here are two recoveries that retain the selected orientation. For every integer $h\ge0$ put
$$
 \begin{split}
       L_h&=\bar\pi^h A(\omega)+2\pi^h C(\omega),\\
       T_{h,u}&=u\bar\pi^h A(\omega)+\bar u\pi^h\overline{A(\omega)}
                      \quad (u=1,\zeta_3).
 \end{split}                                                          \tag{3}
$$
The first is nonzero and is the single character evaluation of a genuine integral-up-to-fixed-denominator row on the original $\pi$-line. The second pair lies in the maximal real subfield of $\mathbf Q(\mu_{p-1})$. It has no varying denominator. Exactly
$$
 \begin{aligned}
 \min\{v_\lambda L_h,h\}&=\min\{v_{\lambda^c}L_h,h\}=\min\{m,h\},\\
 \min_{u=1,\zeta_3}v_\lambda T_{h,u}&=\min\{m,h+t\}.
 \end{aligned}                                                        \tag{4}
$$
The same second minimum holds at $\lambda^c$. The minimum counts a zero coordinate as infinity. Consequently both versions determine the originally oriented $m$ to every prescribed depth. Neither version requires the complementary étale derivative to be a unit. At $h=4$, valuation below four is sufficient for finiteness of the entire usual primary. Each of the individual scalars in (3) has house at most $p^{7/2+o(1)}$ and absolute logarithmic height at most $(3+o(1))\log p$ at this depth.

## The two integral directions

Each product in (1) equals the full trace sum $\sum_{U\in E[\pi]\setminus O}H(U)D_\chi(U)$ or the corresponding sum with $B$. This gives a $K$ group-ring row before clearing the explicit scales. For a nontrivial character $\omega^k$ at any place above $\pi$, set $x=k/(p-1)$. Both $D_\chi(T)$ and $B_\chi(T)$ have valuation at least $1-x$ by connected inertia and the opposite Gauss formula respectively, whereas $H_{\chi^{-1}}(T)$ has valuation at least $x$. Thus division by $\pi$ preserves integrality throughout. At a place over $\bar\pi$, $D_\chi(T),H_{\chi^{-1}}(T)$ are étale integral and $v(B_\chi(T))\ge-1$, by the same reverse Gauss formula. The numerator $\bar\pi$ clears this last denominator. At other places the fixed reference list and the fixed old pole argument in the two-prime calculation give one common denominator. Fourier inversion, integral at $p$, proves the coefficient assertion.

At the marked character, $v_\lambda D_\omega=m+1-1/(p-1)$, $v_\lambda B_\omega=t+1-1/(p-1)$ and $v_{\lambda^c} B_\omega=m-1$. These are the exact first-layer identities from the [differentiated symplectic Fourier law](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md). Both marked derivatives are nonzero by the angular Hecke value at one in the two-prime calculation. The two exact valuations of the new reference give (2). The complex identity $|B_\chi(T)|=p^{-1/2}|D_\chi(T)|$ proves the asserted equality of absolute values after the different scales in (1).

## Retaining the original label

At $\lambda$ the two summands of $L_h$ have valuations $m$ and $h+t$; at $\lambda^c$ these are exchanged, since $p>2$. If $m<h$ the smaller is unique at both places. If $m\ge h$, both values are at least $h$. This gives the first equation in (4). In characteristic zero the two summands have complex absolute values in the ratio $1:2$ and are nonzero. In the real descent put $U=\bar\pi^h A(\omega)$, so the pair is $U+\bar U,\zeta_3 U+\bar\zeta_3\bar U$. This change of basis has determinant $\bar\zeta_3-\zeta_3$, a unit at $p$. It preserves the minimum valuation of the pair, which equals $\min(m,h+t)$ at both places. This proves the second equation including the case of equal input valuations. The [ordinary primary bound](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md) gives $m\ge4$ whenever the original usual primary is infinite.

For each fixed $h$ the general house bound is $p^{(h+3)/2+o(1)}$, and the logarithmic height is at most $((h+2)/2+o(1))\log p$. Indeed the old grid gives $|D_\chi|\ll p\log p$ and $|H_{\chi^{-1}}|\ll p$, the latter with root-mean-square $O(\sqrt{p\log p})$ over characters. All constants may be taken uniformly over the finite reference list, whose poles are simple and have fixed torsion order. The factor $|\pi^{-1}|$ in $A$ saves $p^{1/2}$, and $C$ has the same modulus. Restricting the average to primitive embeddings costs only $p^{o(1)}$. Multiplication by $\pi^h$ or $\bar\pi^h$ costs $p^{h/2}$; summing at most two complex numbers and using Jensen's inequality gives the claimed bounds with the fixed old denominator. These estimates concern a specified prime in a varying real field. They do not establish $m<4$ at infinitely many different ordinary primes.
