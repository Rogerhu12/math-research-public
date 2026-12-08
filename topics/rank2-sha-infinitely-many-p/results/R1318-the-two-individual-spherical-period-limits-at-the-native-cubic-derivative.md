# R1318 — 原立方导数的两个独立球周期极限

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-two-individual-spherical-period-limits-at-the-native-cubic-derivative.md)。以下保留全部证明正文。

# The two individual spherical period limits at the native cubic derivative

Use the fixed curves $A=E_{-72}$, $E=E_{-648}$, $B=E_{-8}$, the two cubic characters on $K=\mathbf Q(\sqrt{-3})$, and the normalized analytic Hecke line of [the individual refinement](../notes/2026-12-07-the-original-half-slope-tangent-on-one-hecke-eigenline-and-its-two-toric-characters.md). Write $\zeta^2=-p$ for the chosen half-slope root and $\gamma$ for the original group generator, with $L_\gamma=\log(\gamma/\bar\gamma)$. We keep its two actual old compact torus projectors $e_\tau$, $\tau=\eta,\eta^{-1}$. They act on the tame variables, commute with the spherical trace at $p$, and may be applied to an analytic vector whether or not each preserves the one-dimensional eigenline. For the normalized vector $H_s$ put
$$
 E_\tau(s)=\sum_{y=a_y+b_yj}\langle a_y\rangle^{-2s}
     (e_\tau H_s)(y,\phi_y(0)).
$$
Here the summation, stabilizers, and central normalization are the ones in the spherical trace at the identity. Every argument is in the convergence disk used for the original analytic vector. Each $E_\tau$ is analytic on its weight disk, and the signed full period equals $-2(E_\eta+E_{\eta^{-1}})$ there.

At a positive classical weight $s=-d$, with $p^2-1\mid d$ and $d$ close to zero, (1), (3) and (4) of that proof, with the finite projector applied before taking the constant polynomial coefficient, give
$$
 E_\tau(-d)=(\lambda_d-p^{2d}/\lambda_d)
                  \mathcal T_{\tau\vartheta_d}(v_d).                   \tag{1}
$$
The two factors use the same spherical vector $v_d$, characterized by the chosen stabilization. At weight zero its ramified-place types are unchanged. The unitary directed vector is $F_\zeta=f_*-\zeta^{-1}Wf_*$ and $(\zeta+W)F_\zeta=(\zeta-\zeta^{-1})f_*$ by $W^2=1$. Therefore
$$
 E_\tau(0)=(\zeta-\zeta^{-1})(e_\tau f_*)(1)=0.                        \tag{2}
$$
Indeed the value on the right is the adelic torus period for this character (constant coefficient in weight two). Class number one reduces it to the finite compact torus projection; at the ramified place the original vectors have the required full torus character, including the nonunit uniformizer class. Its Rankin central value is $L(E,1)L(B,1)=0$, by the original CM factorization for $\tau=\eta$ and complex conjugation for its inverse. The central-value formula therefore kills the period of every vector of this representation. Equivalently, the additional quadratic self-twist $J$ of the seed is trivial on the torus; right $j$ conjugates the two characters. The two summands already vanish separately.

In particular the following two limits exist:
$$
 L_\tau=\lim_{\substack{d\to0\ {\rm in}\ \mathbf Z_p\\d>0,\ (p^2-1)\mid d}}
       \frac{\mathcal T_{\tau\vartheta_d}(v_d)}{d}
       =-\frac{E_\tau'(0)}{\zeta},
 \qquad
 L_\eta+L_{\eta^{-1}}=\frac{L_\gamma}{p}\,Q'_A(1).                   \tag{3}
$$
Analyticity gives the derivative in (2); in (1), $\lambda_d\to\zeta$ and $p^{2d}\to0$. An old unit $t$ at three with $\eta(t)$ a primitive cube root of unity $\omega$ extracts the other two Fourier rows. The three limits of the constants of the untranslated and the $t,t^2$-translated vectors divided by $d$, with the same un-stabilizing factor removed, are $L_\eta+L_{\eta^{-1}}$, $\omega L_\eta+\omega^2L_{\eta^{-1}}$ and $\omega^2L_\eta+\omega L_{\eta^{-1}}$, interchanging $t,t^2$ if the opposite right character convention is chosen. Their sum is zero. The unshifted row is the one in (3).

## A common real structure at each classical weight

The tame Hecke operator used to isolate the old line can be chosen self-adjoint and real. More explicitly right $j$ and coefficient conjugation take the full toric local test lines of R1289 into one another. Each line is unique by local toric multiplicity one at two and three; the other finite places are spherical. Their composite is an antilinear involution, since $j^2=-1$ is central. Choose the phase of the original seed on this line so that $\overline f_\eta=R_jf_\eta$ (scale back at the end). This is possible over $K$ by quadratic descent. Then its right $j$-antisymmetric part divided by $\sqrt{-3}$, and its $J$-even projection, have rational values. The orthogonal projection onto this special line for the counting measure weighted by stabilizers is a rational matrix. Its lift to the rational tame Hecke algebra exists because the weight-two rational linear system for its entries has a solution over the algebraic closure by the full Hecke algebra argument. Replace the lift by $(h+h^*)/2$ for the Hecke adjoint and sandwich with the two previous real compact projectors. On the chosen old packet the action is still the specified projection. The separating spherical polynomial can also be chosen real, to act as zero on all competing packets and one on the rational packet of $A$, and commutes with the bad-place operators. At each positive classical weight these operators are Hermitian for the unitary polynomial coefficient representation. The eigenvalue of the separating tame operator on the normalized algebraic eigenline is real in the chosen complex embedding.

On the spherical polynomial model put $C_d h(X)=X^{2d}\overline{h(-1/\bar X)}$ with complex conjugation on the coefficients and on values on the finite states, leaving the arguments of the finite automorphic function fixed. This real structure commutes with the unitary quaternion group action and all real tame Hecke operators. It preserves the unrefined line: $C_d v_d$ has the same real tame Hecke eigenvalues, the same isolated tame-operator eigenvalue, and the same self-adjoint adjacency eigenvalue at $p$. Apply to it the stabilization $v\mapsto v-u_d^{-1}Wv$ with the original root. The result lies in the same simple refined eigenspace. This uses the fixed embedding of an algebraic representative at each classical weight; any common nonalgebraic normalization scalar can be restored afterwards. Thus $C_d v_d=c_d v_d$ for some scalar of complex absolute value one. It also satisfies $C_d(e_\tau v_d)=e_{\tau^{-1}}C_d v_d$.

Right $j$ on the old variables interchanges the two projectors and has eigenvalue $-1$ on $v_d$. At the identity a rational left $j$ acts in the infinite polynomial coefficient representation by $X^{2d}h(-1/X)$, interchanging constant and top coefficient (the sign at the ends is $+1$). Its finite components outside the old places are integral units, including at the unrefined $p$ place, so they do not alter the vector there. Combining with $C_d$ gives for each *individual* toric period $z_\tau=\mathcal T_{\tau\vartheta_d}(v_d)$
$$
             c_d z_\tau=-\overline{z_\tau}.
$$
Hence both toric periods are in the same real line in $\mathbf C$, up to their common complex scalar. The two symmetries invert both the finite character and the extreme infinite weight. Their orbits on $(\tau,\pm d)$ are $\{(\eta,d),(\eta^{-1},-d)\}$ and $\{(\eta^{-1},d),(\eta,-d)\}$. This argument supplies neither a fixed relative sign of the two classical periods nor an equality of their two $p$-adic first derivatives. The required nonzero sum in (3) for infinitely many study primes remains open.


There is also a useful invariance of the individual limits under the tame cutting in the single-eigenline construction. Take two admissible cuts with the same normalized seed and the same study-prime Riesz cluster, and let $h$ be the difference of the derivatives at zero of the resulting analytic vectors. The cluster projector identity puts $h$ in its locally constant special fiber. For every unramified tame Hecke operator $T_\ell(s)$ outside the two fixed sets, differentiating both eigenvalue equations gives
$$
 (T_\ell(0)-a_\ell(A))h=(a_\ell'(0)-\widetilde a_\ell'(0))F_\zeta .
$$
The left side is in the image of a semisimple operator on the finite special refined space and the right side in its kernel. They vanish separately. Strong multiplicity one then puts $h$ in the old $A$ packet. The individual $\tau$ endpoint row on $h$ is the zero-weight spherical trace followed by $e_\tau$ and evaluation at the identity, which vanishes there by the central-value argument in (2). Thus neither individual derivative changes. The same argument handles a change of analytic scalar equal to one at zero. This conclusion would not follow from a locally constant cluster alone, since other weight-two packets could have nonzero period in the given character.


For the same tame rotation the full two-endpoint functional has a different transformation from the single constant endpoint. The other endpoint interchanges the $\tau$ labels and negates the values by the original right $j$ action. After translating by $t$, the difference of the two rotated endpoints therefore multiplies the original signed sum by $(\omega+\omega^2)/2$. Thus the two additional Fourier rows of the single endpoint do not furnish two additional arithmetic vanishing equations under $Q'_A(1)=0$.
