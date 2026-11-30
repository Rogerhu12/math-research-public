# The two actual ramified poles of the middle coefficient, the Gaussian genus, and its fixed auxiliary edge

**会话核验：2026-11-30。** 接续[三尖点真实中间系数](R1082-physical-three-cusp-teich-and-igusa-root.md)与[原残系统排权](R1082-middle-cusp-theta-cycle-and-actual-weight-exclusion.md)。根逐式核矩、两极整数差、真实 (137) 下降表的 (a\mapsto-a) 置换及 (p)-框的 determinant (11)；geometry 对 R1–R5 另行独核。

Let $E=E_{137}$ and use precisely the uncentered middle-cusp series, the fixed tame square ray, and the simultaneous good-prime Hecke projector $\mathcal P$ of (K1)–(K5) and (L1)–(L3). Work with its original spherical scalar form $h$. All formulas for an individual norm below are identities before projection, and then apply $\mathcal P$ to the **whole** coefficient array. A vanishing after projection does not imply that an unprojected single norm vanishes. All level, orientation, original $137$ and stabilizer factors remain those of (K4). We use the positive polynomial $H_w=-\widehat H_w$ of (A5), normalized simultaneously at all vertices so that its reduction takes the value of the transported $h(w_B)$ on every nonzero direction $B$. Its degree is $m=p-1$.

**R1. The complete quadratic coefficient and the two poles.** In a compatible chart write $Y_z=\left(\begin{smallmatrix}pu&\beta\\p\gamma&-pu\end{smallmatrix}\right)$, $Q(Y)=pn$, with $p\nmid n\beta\gamma$. In the lattice $w$ of the unique stable first line, with basis $(e_1,pe_2)$, put $e=(0,1)$ and $V=(\beta,-u)$. In these coordinates $Y e=pV$. For a primitive lift $(1,pk)$ the projected additive phase $B_k$ of (K3) satisfies
$$
 B_k/a=q_p(\gamma)+(2uk+\beta k^2)/\gamma
       =q_p(-n/\beta)-(\beta^2/n)(k+u/\beta)^2\pmod p .
$$
Indeed $[t_0]/[a]=-[\bar\gamma]^{-1}$, $(1-\gamma/[\bar\gamma])/p=q_p(\gamma)$, and $-n/\beta=\gamma+pu^2/\beta$. The ordinary affine polynomial $H_w(1,k)$ modulo $p$ gives the actual second-end values. For $i=0,1,2$ the complete sum of $k^i H_w(1,k)$ is the negative of the coefficient of $X^i$ in $H_w(X,1)$, by the sum of powers in $\mathbf F_p$ (for $i=0$, the constant term summed over all $p$ affine points contributes zero). Hence
$$
 \sum_k (k+u/\beta)^2 h(z_{A_k})
       =-\frac1{2\beta^2}\partial_V^2H_w(e).
$$
Here and throughout, values at different flags are transported in the fixed tame type. For each such $(z,Y)$, the middle contribution multiplied by $p-1$ is therefore
$$
 h(z)(q_p(\beta)-q_p(n))+
              \frac1{2n}\partial_V^2H_w(e)\pmod p.             \tag{R1}
$$
The scalar $q_p(n)h(z)$ cancels only in the complete original old toric sum of this norm. The index $l$ has disappeared at this order. An arbitrary other normalization of the generators of the flags must use (K3) with its original incidence correction, rather than (R1) without that correction.

This has an integral two-pole interpretation. Set $s^2=-pn$ and $\gamma'=-n/\beta$. The two vectors $e\pm Ye/s$ are the two genuine conjugate eigenvectors of $Y$ at $w$. Then the identical local contribution is the reduction of
$$
 \frac{(\gamma')^{1-p}H_w(e)
 -[H_w(e+Ye/s)+H_w(e-Ye/s)]/2}{p}.                      \tag{R2}
$$
The numerator belongs to the unramified coefficient field and is divisible by $p$. In fact the average equals $H_w(e)-p\partial_V^2H_w(e)/(2n)$ modulo $p^2$ by the integral polynomial Taylor expansion, and $(\gamma')^{1-p}\equiv1-pq_p(\gamma')\pmod{p^2}$. This verifies both the finite determinant term and the exact division. A rescaling of the integral lift preserving its simultaneous reduction gives the same quotient modulo $p$.

**R2. The genuine norm parity and its endpoint.** Fix the auxiliary norm $n_0=11$ and restrict to sufficiently large rational primes in the progression $p=11$ modulo a sufficiently deep fixed modulus supported at $2,7,137$, with $p=11\bmod 56$. In particular $11p$ and $11/p$ are squares at each marked place. Set $L=\mathbf Q(\sqrt{-11p})$, of discriminant $-44p$. For each oriented full marked packet take its actual local test at $2$ on the line for $L_2^\times\simeq\mathbf Q_2(i)^\times$. Such a line and its realization in the untwisted fixed $2$-type are specified in the integral-tests section of the two-complete-packets result. Conjugating the embedding conjugates its actual test as well. Let $\Omega(g)=\chi_{-4}(\mathrm{nrd}\,g)$ using the quadratic idele class character. It is a well-defined sign on the adelic definite quotient, and $\Omega(tg)=\vartheta(t)\Omega(g)$ for $t\in\mathbf A_{L,f}^\times$, with $\vartheta=\chi_{-4}\circ N_L$. This character descends to the marked ring class quotient: at $2$ it kills the entire torus by the local norm character for $\mathbf Q_2(i)$, at every remaining finite prime it kills torus units, and on the center it kills squares. It is the genus character belonging to $-44p=(-4)(11p)$. At the unique ramified prime $\mathfrak p$ above $p$ it equals $\chi_{-4}(p)=-1$.

Consider the original scalar realization with that $2$-toric test. Multiplication by $\Omega$ realizes the automorphic self-twist of $h$, since its representation is induced from the Gaussian field before Jacquet–Langlands. At $2$ the torus line is one-dimensional and its invariance condition is preserved because $\Omega$ kills $L_2^\times$. At $137$ the local character $\chi_{-4}$ is trivial. At all remaining good places the spherical vectors are preserved as lines under the local self-twist; there is no sign on their maximal compacts. At infinity reduced norms are positive. Multiplicity one, or uniqueness of the corresponding automorphic tensor line, therefore gives $\Omega h=\epsilon h$ with $\epsilon\in\{1,-1\}$. Changes of a fixed tame marking are carried by the same right translate, with its actual constant $\Omega$. All $p^2$-edge endpoints have the same $\Omega$ as their initial vertex, while one $p$-edge reverses it. Thus only one of the two cosets of $\ker\vartheta$ in each complete marked packet can contribute to its actual middle sum. The ramified ideal exchanges the cosets. On the opposite coset each $h(z_A)$ in the compatible toric contraction is already zero. Multiplying the remaining total by $\vartheta$ gives only its fixed sign. In particular the Gaussian self-twist supplies no second independent zero equation. This statement refers to scalar toric contractions at the fixed $2$-subgroup; separate unsummed matrix entries at $2$ need not have this property.

The simultaneous lift $H$ has the same Gaussian self-twist. Its finite $p$-compact determinant character in (A5) is preserved by the unramified local $\chi_{-4}$. Its sign is $-\epsilon$: on an actual edge with $h(z)\ne0\pmod p$, evaluation of $H_w$ at the reverse line gives $h(z)$ and the degree-one edge changes $\Omega$. A nonzero such value exists after excluding the finite prime divisors of the fixed scalar realization and weights. Thus the parity selection also holds before reduction for the complete homogeneous polynomial $H_w$.

**R3. Transport to a fixed degree-eleven isogeny.** For $Y^2=-11p$ integral at the original marked ideal lattice $J$, let $J_p$ be the unique neighbor at its stable $p$-line, and let $J_{11}$ be the unique neighbor at its stable $11$-line. At each of these primes the local image of $Y$ has index that prime and coincides with the ramified neighbor. Acting on the left in the lattice convention used here gives
$$
                       (Y/p)J_p=J_{11}.                           \tag{R3}
$$
At $p$ this follows from $Y^2/p=-11$, at $11$ from the factor $1/p$ being a unit, and elsewhere from $Y/p$ being a unit. This is the precise marked version of $\mathfrak p\mathfrak l=(\sqrt{-11p})$, with $\mathfrak l\mid11$. Here $J$ is the underlying ideal lattice prior to the fixed $137$ descending translates. At the fixed primes the change is an embedded torus unit and acts on every retained marking. At $137$, in the original split eigenframe its two eigenvalues are opposite, so the actual chart $a\in\mathbf F_{137}^{\times}$ is sent to $-a$. This is a permutation of all $136$ descending labels and its Gauss factor is $\chi_{137}(-1)=+1$. The whole resulting scalar test is preserved, without fixing each descending lattice. At $2$ use the actual invariant toric line. In the untwisted norm-weight convention also keep the factor $\chi_{137}(11/p)$, which is one on the indicated narrower progression. For separately retained non-invariant frames use the transported frame, not the old frame by name.

At $p$ the matrix of this rational map between the displayed basis of $J_p$ and the old basis of the $p$-lattice of $J_{11}$ is exactly
$$
 U_Y=\begin{pmatrix}u&\beta\\ \gamma&-pu\end{pmatrix},
 \qquad\det U_Y=11,\quad U_Ye=(\beta,-pu),\quad U_YV=-11e_2.
$$
Thus there is **no determinant $p$ in the coefficient lattice**. The actual characteristic-zero polynomial slash includes the unit determinant factor and its compact Legendre in (A5). Its combined scalar reduces to one by Euler's criterion, independently of the dual-action convention. At the order already divided in (R1) it is therefore legitimate to transport the derivative by $U_Y$ without losing precision. In the transported $11$-endpoint frame the derivative term of (R1) becomes exactly
$$
                 \frac{11}{2\beta^{2}}\,
                        \partial_{e_2}^2 H_{J_{11}}(e_1) \pmod p ,
                                                                    \tag{R4}
$$
since $m-2=p-3$. The other term remains $h(z)(q_p(\beta)-q_p(11))$. In (R2) itself the common scalar must first be applied to the whole divisible difference. In particular the middle period is expressed on the twelve fixed degree-$11$ neighbors with the true prime-dependent eigenline and the original Fermat factor retained. The rational quaternion is acting between the actual two adelic representatives. In the algebraic-modular-form convention, left rational invariance puts the archimedean weight in the $p$-component polynomial slash; there is no second factor from an independently chosen real rotation. Equivalently, one may first use the original real polynomial action of the rational quaternion and then change the rational splitting frame to the $p$-adic one. These are the same change of coordinates.

**R4. The entire good-square projection.** The projection at $n_0$ samples $n=11r^2$ with all actual transports made by the simultaneous away-Hecke polynomial, including the terms that lower the index. Work with $p\nmid r$ and $(11,r)=1$; one may choose the auxiliary Hecke primes away from $11$. Here the discriminant field stays $L$. Use $Y/(pr)$ in place of $Y/p$. At $p$ and $11$ the lattices agree with (R3). At each $\ell^j\Vert r$, let $t$ be the content exponent of $Y$ in the actual local maximal matrix lattice. Since $2t\le v_\ell(\det Y)=2j$, the elementary exponents of $Y/(pr)$ are $t-j,j-t$. The extra local mark is therefore exactly distance $2(j-t)$ from the old vertex, with its genuine direction and frame. At the fixed tame places the change is again an embedded torus unit of norm $11/p$. No averaging over these additional even-length paths is asserted. The actual $p$-frame matrix is $U_Y/r$ from (R3), with $\det(U_Y/r)=n/r^2=11$. It sends $e$ to $(\beta,-pu)/r$ and $V$ to $-11r e_2$. Replacing (R4) by
$
               \frac{11}{2(\beta/r)^2}\,\partial_{e_2}^2
                          H_{J_{11,r}}(e_1)\pmod p               \tag{R5}
$
now retains the entire original projector range. The remaining scalar is exactly $h(z)(q_p(\beta)-q_p(11r^2))$ prior to the complete old mass cancellation. Each additional even-distance transform preserves norm parity. The finite ring class sheets, directions of the auxiliary edges, tame transports and original multiplicities are inherited term by term, not replaced by independent radial sums. The nonvanishing of this selected-genus sum *after* the original projector for infinitely many $p$ remains open.
