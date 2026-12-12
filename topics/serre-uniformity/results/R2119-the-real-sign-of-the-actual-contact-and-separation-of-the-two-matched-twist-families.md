# The real sign of the rational contact

Assume $\log |j(E)|_\infty\ge cp$ as in the [first archimedean term theorem](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md), with precisely its exclusions on the polarizations. Let $\psi_\infty$ be the sign over $\mathbf R$ taking $E$ to the real Tate model of small real nome $Q$, on which complex conjugation acts on the multiplicative parameter by ordinary complex conjugation. Write $\varepsilon$ for the Cartan character, $\tau_C$ for the Torelli twist and $\rho$ for the permutation character of the two contacts. Put $\chi=\tau_C\rho$.

**Theorem (proved).** For all the retained polarizations,
$$
                  \chi|_{G_{\mathbf R}}=\psi_\infty,\qquad
             (\chi\varepsilon)|_{G_{\mathbf R}}=-\psi_\infty
                           \quad\text{on complex conjugation}.
$$
The second equality is an equality of values at conjugation. Thus no horizontal twist character $\chi$ in this family equals a vertical twist character $\chi'\varepsilon$ anywhere in the family. This holds in particular for integral $j$, independently of the Cartan field.

## Proof

Use the intermediate cube of the [period lattice calculation](R2119-the-stable-graph-a-primitive-cross-ratio-and-the-common-sign-at-every-true-pole.md). After removing the common sign $\psi_\infty$, conjugation acts by ordinary conjugation and interchange of the last two factors. Indeed the original third factor is twisted by $\varepsilon$, which is negative at complex conjugation. The two-gluing change of coordinates replaces this sign by the interchange. On characters $(x,y,z)$ in the binary and vertical notation of that calculation the interchange negates $z$ and preserves $(x,y)$. Thus on the basis $e_0,e_1,e_3$ it sends
$$
                  e_0\mapsto-e_0,\quad e_1\mapsto e_1+e_0,
                              \quad e_3\mapsto e_3 .
$$
It preserves the period group together with complex conjugation because the quotient is defined over the reals.

On the threefold before the Torelli twist the contact difference has conjugation eigenvalue $\chi$ by the definition of $\rho$ and descent of the Jacobian. Use the representative of one of its two signs found in §3 of the first archimedean term theorem. In the basis just chosen write
$$
              (X,T,Z)=L^{-1}\big(\log|e^{2\pi i x}|,\log|y|,\log|z|\big)
$$
for its vector of logarithms of absolute values. The period vectors are exactly $G\mathbf Z^3$ up to the immaterial common sign. There $x=x_*+o(1)$ with $x_*=h-w-v/2$ and $\Im x_*=O(L)$. Also $Y=s_0y$ and $z$ are controlled on both sides, and $|s_0|=e^{-(n+1)L/2}$. Thus, uniformly since $L\gg_c1$,
$$
                 X=O_c(1),\qquad 2T=n+1+O_c(\log p),\qquad
                 Z=O_c(\log p).
$$

If the sign after removing $\psi_\infty$ were negative, adding the logarithm vector and its transformed vector would give a period. This would require
$$
 \begin{pmatrix}0\\2T+X\\2Z\end{pmatrix}
     =\begin{pmatrix}
        2&-1&0\\ -1&1+n+l_1&-l_1\\0&-l_1&l_1+l_2
       \end{pmatrix}
       \begin{pmatrix}m_0\\m_1\\m_3\end{pmatrix}
                    \qquad(m_0,m_1,m_3\in\mathbf Z).
$$
The first row forces $m_1=2m_0$. Adding $l_1/(l_1+l_2)$ times the last row to the middle row gives
$$
        \left(n+\frac12+\frac{l_1l_2}{l_1+l_2}\right)m_1
                               =n+O_c(\log p).
$$
This is impossible for an even integer since $n>(\log p)^2$. Hence $\chi$ equals $\psi_\infty$ at conjugation, as asserted.

In particular the vertical point $[2]f'([U-V])$ lies on the real twist with conjugation acting by $u\mapsto\overline u^{-1}$ in Tate coordinates. The representative near one in the first archimedean term theorem has absolute value one. Indeed its product with its conjugate must be a power of $Q$, and the only such power near one is one.
