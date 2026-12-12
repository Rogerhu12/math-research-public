# Exact cancellation at two polarizations with the same odd minimum

Let $p$ be an actual sufficiently large exceptional prime. Use the retained profiles of [the swapped-ratio theorem](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md), the function $U_2$ of [the two oriented functions](R2119-two-independent-oriented-functions-supported-only-at-non-cm-hyperelliptic-points.md), and a fixed original operator and embedding when comparing profiles. Put
$$
                  X=2n+1,\qquad Y=2l_1,\qquad Z=2l_2,\qquad
                  XY+XZ+YZ=2p,\quad Y<Z .
$$
The odd norms of the binary superbase are $X+Y,X+Z$, its even norm is $Y+Z$. Suppose two inequivalent profiles have the same binary minimum
$$
                    N\le\sqrt p,\qquad N\equiv3\bmod4.
$$
Then $N=X+Y$ in each. Write $b=\lceil n/2\rceil$ and $b'=\lceil n'/2\rceil$.

**Theorem (proved).** We have $b\ne b'$. There are signs $\sigma,\sigma'\in\{\pm1\}$, simultaneous for all true poles and infinity, such that
$$
              W=U_2^\sigma/(U'_2)^{\sigma'}\in K^\times
$$
has norm one and satisfies
$$
         v_q(W-1)=\min(b,b')\,d,\qquad d=-v_q(j(E))/p              \tag{1}
$$
at **every** true pole. If $\log^+|j(E)|\ge cp$ for a fixed $c>0$, let $L=p^{-1}\log|Q|^{-1}$ for the real elliptic nome. When $|b-b'|\ge(\log p)^2$, one has also
$$
           \log|W-1|=-\min(b,b')L+O_c(L+\log p).                  \tag{2}
$$
The individual expansions below also explain why the oscillatory elliptic factors may be removed before using the depth. Neither evaluation requires adjoining the two-division field.

## 1. Which angular group occurs

Use $t$ for the angular two-torsion label. In the dot-product basis of the three slots a zero slot or a slot equal to $t$ gives upper bit one, and any other nonzero slot gives upper bit zero. Thus among the three ratios in
$$
               U_2=\prod_{a\ne0}s_{(0,a,0)}/s_{(0,0,a)}
$$
the two with $a\ne t$ have upper vectors $(1,0,1)$ and $(1,1,0)$ respectively. They are exchanged by the swap. In the period basis $e_0,e_1,e_3$ both therefore have middle bit one, and only the zeroth bit differs.

Both have last bit **zero** in that basis. Indeed on angular points the multiplicity pairing has matrix $pG^{-1}$ modulo two by [the period and characteristic formula, §1](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md), where
$$
 G=\begin{pmatrix}
  2&-1&0\\ -1&1+n+l_1&-l_1\\0&-l_1&l_1+l_2
 \end{pmatrix}.
$$
An upper vector is a functional on these points. Its dot-product norm thus becomes $\alpha^tG\alpha$ modulo two by the dual change of basis. For $\alpha=(\rho,1,s)$ this is $1+n+l_1+s$ since $l_1+l_2$ is odd. The dot-product norm is zero and $n+l_1=(N-1)/2$ is odd, proving the assertion. Within each of the two groups the two lower vectors differ in bit zero, since the translation $(0,t,0)$ or $(0,0,t)$ pairs with the generator $(0,1,1)$ of the image of the swap minus identity, as in [the two-coefficient calculation, §2](R2119-the-first-two-coefficients-of-the-norm-one-free-product-recover-the-polarization.md). For the remaining single ratio $a=t$, both upper vectors are $(1,1,1)$ in the dot-product basis, or $(1+n,0,1)$ in the period basis. The lower vectors differ just in bit one, by the translation $(0,t,t)$ computed in the swapped-ratio theorem.

## 2. The pair and the single ratio

Use $T=Q^{1/p}\zeta_p^{u_{11}/\gamma}$, $\gamma=u_{21}$ in a Tate basis as in §1 of the two-coefficient calculation. At a true pole $v_q(T)=d$, and at infinity take $T$ real with $|T|=\exp(-L)$. Write
$$
             z=e(\tau/2+w)=\zeta_p^{y_1/\gamma},\quad
             e(v)=\zeta_p^{y_3/\gamma},
$$
where $y_i$ are the original second coordinates. Let $G_T(z)$ denote the elliptic product in §1 of [the real product count](R2119-fixed-length-products-of-the-oriented-theta-ratios-at-every-integral-height.md), also a convergent formal expression at a true pole. The two ratios with $a\ne t$ together contribute
$$
                         G_T(z)^{\pm1}(1+E).
$$
Indeed for $i=1/2,j=0$ the paired short series multiply by the triple product exactly as there. The sign depends only on which group has zeroth upper bit one. The angular change of coordinates is in the multiplicity lattice and does not depend on the label $t$. At a finite pole the calculation applies by the algebraic Fourier identity in §2 of the swapped-ratio theorem.

For a quantitative bound recall that the theta summands have exponent $D/(2p)$ in $Q$, with
$$
                 D=k^2+(k-i)^2+n i^2+l_1(i-j)^2+l_2j^2 .
$$
Here $i$ is half-integral nonintegral and $j$ integral. Outside $(1/2,0)$ and its opposite, the long part increases by at least $\min(2(n+l_1),l_2)$, by separating $j=0$ and $j\ne0$. The short minimum does not decrease. We have $Z=(2p-XY)/N\ge7N/4$, so the increase is $\gg N$ and exceeds $2b$ by $\gg N$. Thus $v_q(E)>bd$. At infinity $|E|\le\exp(-(b+c_1N)L+O_c(L+\log p))$ for an absolute $c_1>0$. For the tail bound the long quadratic form in $i,j$ is at least a constant times $N(i^2+j^2)$, using $n+l_1=(N-1)/2$ and $l_2\ge7N/8$. Outside a fixed box this absorbs the short-series bound $\exp(O_c((1+i^2)L))$. In the fixed box use the indicated gap and the paired elliptic products bounded above and away from zero after removing the head powers.

For $a=t$, split the series into $A$ from even $i$ and $B$ from odd $i$, using one of its lower vectors. The single ratio is $((A+B)/(A-B))^{16}$ up to inversion. Now $j$ is half-integral nonintegral. For $A$ the leading long slots are $(0,\pm1/2)$, and for $B$ they are $\pm(1,1/2)$. The long cost difference is $n$. For $n$ even, $k$ is half-integral nonintegral and the short minima are $1/2$ in both cases. For $n$ odd, $k$ is integral and the short minima are zero and one. Thus the total gap is exactly $2b$.

At a true pole each leading sum is a unit after removal of its power of the nome. Opposites add by evenness. For even $n$ the only tie left in the first sum is $k=\pm1/2$ at $i=0,j=1/2$, with squared phase ratio $e(v)$. For odd $n$ the only tie left in the second sum is $k=0,1$ at $i=1,j=1/2$, with squared phase ratio $e(\tau+2w+v)$. Both are primitive $p$-th roots by the period formula, so cancellation is impossible upon reduction since $q\ne2,p$. This proves $v_q(B/A)=bd$.

For infinity sum each short coordinate first. The leading elliptic factors are $\vartheta(v/2)$ and $\vartheta(w+v/2)$ for the same short characteristic. Both are nonzero and their logarithmic absolute values are $O_c(L+\log p)$ by §2 of the period and characteristic formula, since $v$ and $2w+\tau+v$ are nonzero modulo its lattice. The proof there applies to either lower short bit. All other long slots have additional cost $\gg\min(n,l_1,l_2)$ in their respective sums. This follows for $|i|\ge2$ from the $ni^2$ term, for $|j|\ge3/2$ from the $l_2j^2$ term, and for $i=1,j=-1/2$ from the $l_1$ term. The same Gaussian bound as above gives
$$
                        \log |B/A|=-bL+O_c(L+\log p).
$$
In both settings the linear coefficient of the single ratio in $B/A$ is $\pm32$, a unit at the pole and nonzero at infinity. This establishes the exact first error after the elliptic factor for one profile.

## 3. Simultaneous signs and comparison

The norm $N$ determines $y_1^2\bmod p$ by $N\equiv a_0 y_1^2\bmod p$ with $a_0$ the common inverse of the scalar $u^2$ modulo $p$. Thus the two $z$ agree up to a fixed inversion at all places, since the common $\gamma$ merely changes both exponents by the same nonzero factor. Since $G_T(z^{-1})=G_T(z)^{-1}$, the indicated signs make their full factors identical. The norm-one assertion follows from descent.

Finally $Y$ is even, $0<Y<N$ and $Y^2\equiv-2p\bmod N$ by the determinant. Its value determines the full triple and thus the binary class. If the two distinct $n$ gave the same ceiling, the corresponding $Y$ would differ by two. Subtracting their squares gives $N\mid Y+Y'$, impossible since this sum is even and strictly between zero and $2N$. This proves (1) by the ultrametric inequality, and (2) by the stated separation and the complex error bounds.
