# An elliptic theta determinant at a quarter-period

Write $Y=\Im\tau\ge c>0$, $\Lambda=\mathbf Z+\tau\mathbf Z$, with the characteristic convention of [the archimedean period calculation](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md). Use
$$
     A(x)=\vartheta[0,b](x,\tau),\qquad
     B(x)=\vartheta[1,d](x,\tau),\qquad b,d\in\{0,1\}.
$$
Let $v$ be real of exact order $p$ modulo $\mathbf Z$, $p$ an odd prime. For either sign $\eta=\pm1$, set
$$
       U_\eta(x)=A(x+v)B(x)-\eta A(x)B(x+v).
$$

**Lemma (proved).** If $\Im x=-Y/4$, then
$$
               |\log|U_\eta(x)||\ll_c Y+\log p .
$$
The same bound holds for $A(x),A(x+v),B(x),B(x+v)$. No lower bound on the distance of the real part of $x$ from any rational grid is required.

Indeed $A,B$ have simple zeros at half-periods of different imaginary parts modulo $Y$. The individual estimates follow from the elliptic theta product as in §2 of the archimedean period calculation. In that estimate, after translating the zero to the origin and reducing to the half-strip, it suffices to be at distance $\gg_c 1/p$ from the lattice, with the imaginary argument originally $O(Y)$. In particular at a zero $x_A$ of $A$ with imaginary part in $[0,Y/2]$ we have
$$
                  |U_\eta(x_A)|=|A(x_A+v)B(x_A)|
                                      =\exp(O_c(Y+\log p))
$$
in the two-sided sense, since $v$ is real of order $p$. Thus $U_\eta$ is not identically zero.

Use the parity and translation laws for a binary characteristic,
$$
 \vartheta[\alpha,\beta](-x+m+k\tau)
  =(-1)^{\alpha\beta+\alpha m+\beta k}
      e^{-\pi i k^2\tau+2\pi i kx}\vartheta[\alpha,\beta](x)
                    \quad(m,k\in\mathbf Z).
$$
At $x=(-v+m+k\tau)/2$ this compares the values at $x+v$ and $x$. For each $k=0,1$ choose $m_k=0$ or $1$ such that $(-1)^{bk}=\eta(-1)^{d+m_k+dk}$. Then $U_\eta$ vanishes at
$$
                x_k=(-v+m_k+k\tau)/2.
$$
These are distinct modulo $\Lambda$. The function transforms by $-1$ under unit translation and by
$$
               (-1)^{b+d}e^{-2\pi i\tau-4\pi i x-2\pi i v}
$$
under translation by $\tau$. Consequently its quotient by
$$
            e^{-\pi i x}\vartheta[1,1](x-x_0,\tau)
                              \vartheta[1,1](x-x_1,\tau)
$$
is elliptic. Indeed $m_0+m_1\equiv b+d\bmod2$. The quotient is holomorphic, hence a nonzero constant. Its absolute logarithm is $O_c(Y+\log p)$ by evaluation at $x_A$, since $x_A-x_k$ are nonlattice points of denominator dividing $2p$ modulo $\Lambda$. Finally at $\Im x=-Y/4$ both translated arguments are at imaginary distance $Y/4$ from the nearest lattice line. The same product bounds prove the lemma.
