# R4164 — Two primitive quartic central periods survive on the actual Fermat nineteen test at sixteen

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-primitive-quartic-central-periods-survive-on-the-actual-fermat-nineteen-test-at-sixteen.md)。以下保留全部证明正文。

# Two primitive quartic central periods survive on the actual Fermat nineteen test at sixteen

Continue with $n=19$ and the actual source $\phi=\phi_{19}$ of [the finite quaternionic transfer](../notes/2026-12-14-one-common-unit-logarithm-against-two-fixed-finite-quaternionic-functions-gives-the-original-fermat-derivatives.md). Fix an equivariant basepoint to identify the primitive norm-$16$ row lines at $2$ with the torsor $T_{16}=(\mathcal O_K/16)^\times/(\mathbf Z/16)^\times$, and quotient by $D=\langle\mu_3,1-\omega\rangle$. The resulting set is a torsor under a cyclic group of order four. For a row $J$ let $g_J$ be a generator of its integral left ideal, and let $B_J(T)$ denote the branch in the original study regulator
$$
 B_J=\int K(LM_p(g_J))\,d\mu_{\rho_{g_J}\phi}(L).
$$
Here $K$ is the entire group-ring character on the study-unit annulus, with either coordinate $z/3$ or $z$. A left global unit and translation of the row by $D$ leave this branch unchanged by the arguments of [the norm-four comparison](../notes/2026-12-14-each-genuine-primitive-norm-four-branch-is-minus-one-half-of-the-original-regulator-and-the-two-rank-zero-twists-are-missed.md). Write $B_*$ for the unramified branch at the auxiliary prime two, with the same normalization.

For opposite elements of the order-four torsor one has
$$
                      B_J+B_{J+2}=B_*/2.                                \tag{1}
$$
At the centre $B_*(0)=0$. Every $B_J(0)$ is nonzero for sufficiently large retained study primes. The only nonzero auxiliary Fourier components of these four central masses are the two faithful order-four characters; both occur in the actual test.

## Four fixed bare entries

The norm-$16$ tree sphere has $24$ lines. The image of $D$ at $16$ has order six, already witnessed modulo four; its order is at most six since $(1-\omega)^2=-3\omega$. The element $a=1+4\omega$ has order four in the quotient: its square is $1+8\omega\bmod16$, which is nonscalar, yet scalar modulo four. A member of $D$ reducing to a scalar modulo four is already scalar in $T_{16}$, by equality of the two orders. The quotient therefore is cyclic of order four.

The function $b_J=\phi(g_J)$ is constant on $D$-orbits. The six bare values at norm four all vanish: $D$ is transitive, the unramified root has value zero, and twice the norm-two zero adjacency relation gives the vanishing of the sum over the six nonbacktracks. At each vertex of depth three the two depth-four child values consequently sum to zero by the norm-two equation. That equation applies to functions on either of the two norm-sign components at $3$, since the norm-two representatives exhaust $U\backslash H_-$. The two children are opposite modulo $D$, by reduction $T_{16}/D\to T_8/D$ with kernel of order two. Thus $b_{J+2}=-b_J$.

Now take $g=(3+\omega)+3j$ of norm $7+9=16$. It is primitive at two and belongs to the main old class modulo three. At $19$ use $\omega=7$ and orient the cubic character by $\xi(2)=\omega$. By the two-row formula its value is
$$
           \phi(g)=\xi(10/3)+\xi(-3/14)=1+\omega .
$$
Indeed the indicated residues are $16$ and $12$, of cubic values $\omega$ and one. Conjugating $g$ by $j$ conjugates the finite weights, so the value $1+\omega^2$ also occurs. These two values are neither equal nor negatives. The four entries are therefore precisely $\pm(1+\omega),\pm(1+\omega^2)$. Their Fourier transform has no imprimitive component. The two remaining coefficients are conjugate under $K(i)/K$, and neither vanishes, since the bare function is nonzero. Reversing the cubic orientation conjugates this calculation.

## Returning the complete study branches

For a fixed depth-three generator $g$ at the auxiliary prime, apply the zero norm-two relation to the translated test $K(LM_p(g))$ and the old source $x\mapsto\phi(xg)$ on its proper norm-sign component. The two nonbacktracking children give the two actual depth-four branches, while the backtrack gives the integral at the depth-two parent. Each depth-two branch equals $-B_*/2$ by the norm-four calculation, proving (1) throughout the finite group rings and their inverse limit.

Write $p=\pi\bar\pi$, choose the orientation corresponding to the marked axis, let $t$ denote the class of multiplication by $\pi$ in $T_{16}/D$, and put $\epsilon=\xi(\pi_+/\pi_-)$ at $19$. The mass equals
$$
 B_J(0)=(\alpha+\alpha^{-1})b_J-\epsilon b_{J-t}-\epsilon^{-1}b_{J+t}. \tag{2}
$$
Indeed the sum of edge measures on the full first sphere is $(\alpha-\alpha^{-1})b_J$. The two excluded study directions are the preimages under $M_p(g_J)$ of the two axes. Factor their two generators times $g_J$ as $g_{J-t}\pi$ and $g_{J+t}\bar\pi$, respectively, up to left units. The factorization follows from the principal row ideal at the study prime, and the row at $2$ is then translated by the inverse of the indicated diagonal factor. Right multiplication by $\pi$ or $\bar\pi$ multiplies the old finite cubic value by the stated phase. Subtracting both axis edges gives (2).

Since all four nonzero bare entries have complex absolute value one, (2) cannot vanish for large $p$: in any complex embedding $|\alpha|=\sqrt p$, and the last two terms have absolute value at most two in total. On an auxiliary Fourier component the factor is $\alpha+\alpha^{-1}-\epsilon\zeta(t)-(\epsilon\zeta(t))^{-1}$ up to inversion of the chosen Fourier convention. This factor is likewise nonzero for $|\alpha|=\sqrt p$. Both primitive character masses in (2) are thus realized by the specified original test. Their complete trace to the auxiliary trivial character has centre zero by (1).
