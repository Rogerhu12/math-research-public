# R3327 — The exact intersection with every rational point division tower and two-sided height bounds for a single rational generator of the original field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-intersection-with-every-rational-point-division-tower-and-two-sided-height-bounds-for-a-single-rational-generator-of-the-original-field.md)。以下保留全部证明正文。

# The exact intersection with every rational point division tower and two-sided height bounds for a single rational generator of the original field

Let $P_1,P_2$ be a basis of $A(\mathbf Q)$ modulo torsion for $A=E_{225}$. At a strong split prime $p=\pi\bar\pi$ put $l_i=\log_{\bar\pi}P_i$, using the connected logarithm at the $\bar\pi$ place, let $a\mathbf Z_p=l_1\mathbf Z_p+l_2\mathbf Z_p$, and write $r=(l_2/a,-l_1/a)$. Over $K^{\rm ab}$ the two opposite-CM-line Kummer characters of $P_1,P_2$ give a surjection onto $\mathbf Z_p^2$, by the [primitive Kummer calculation](../notes/2026-12-13-two-independent-arakelov-torsion-classes-from-the-original-rational-basis-and-the-exact-order-of-the-original-graph-in-the-arakelov-class-group.md). Denote by $D^*$ the $\mathbf Z_p$-extension given by the row $r$. Denote by $D(P)$ the single $\bar\pi$-division tower of a nontorsion $P=uP_1+vP_2$ over the same base. Torsion additions do not change these towers.

For a $p$-primitive pair $(u,v)$ the intersection is finite, and its exact degree is
$$
     [D^*\cap D(P):K^{\rm ab}]
                        =p^{\,v_p((u l_1+v l_2)/a)}.                    \tag{1}
$$
For a nonprimitive pair first divide out its common $p$-power, which leaves $D(P)$ unchanged. If the usual primary at $p$ is finite, $D^*$ is exactly the union of all the original Stickelberger division fields over $K^{\rm ab}$, whereas for infinite usual primary their union over this base is trivial. Thus the finite case can never be represented to all depths by one fixed rational point.

There are also two-sided, unconditional height estimates for modeling the genuine **finite** fields by one rational point. Set $F_b=K(A[p^b])$, and let $\mathcal E_b$ be the full field of the original ordinary division fiber of its genuine numerator $Y_b$. Suppose $k=b-\nu_p>0$ with $\nu_p$ the original strict class content. Among rational points $P$ such that adjoining their $\bar\pi^b$-division points to $F_b$ gives exactly $\mathcal E_b$, let $H_{p,b}$ be the minimum Néron–Tate height. There are constants $C_i>0$ depending only on the fixed curve and basis such that, for sufficiently large $p$,
$$
 C_1p^{2\nu_p}p^{2\epsilon_p k}
       \ \le H_{p,b}\le\
 C_2p^{2\nu_p}p^{2(1-\epsilon_p)k},
       \qquad \epsilon_p=\frac{C_3}{p^3(\log p)^3}.                    \tag{2}
$$
For $k=1$ the simpler upper bound $H_{p,b}\ll p^{2\nu_p+1}$ holds. At fixed $p$ the lower bound in (2) grows exponentially with $b$, including when the rational generator is chosen anew at every depth. The estimates are for rational point origins of the indicated one-sided Kummer field, irrespective of any multiplicative representative of its radical.

## Intersections and the exact lattice of possible origins

In the common translation plane $\mathbf Z_p^2$, the rows $(u,v)$ and $r$ are both primitive. The quotient by the sum of their two kernels has order the $p$-part of the determinant of the rows, by the elementary divisor theorem. This quotient is the Galois group of the intersection. Its determinant is $(u l_1+v l_2)/a$. It is nonzero since a nontrivial combination of the two rational points is nontorsion and the kernel of the elliptic logarithm on the local group is torsion. This proves (1).

Over $F_b$, the translations on the divisions of the two rational points still fill the whole plane modulo $p^b$, already on $G_{K^{\rm ab}}$. By the [one-sided field identification](../notes/2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md), the desired character has kernel that of $p^{\nu_p}r\bmod p^b$. Two rows with that kernel differ by a scalar unit on the image. It follows that precisely the desired point coordinates are
$$
        (u,v)=p^{\nu_p}(u',v'),\quad
        (u',v')\notin p\mathbf Z^2,\quad
        (u'l_1+v'l_2)/a\equiv0\bmod p^k .                              \tag{3}
$$
Here equality of kernels on $G_{K^{\rm ab}}$ suffices for the characterization over $F_b$, because both characters over $F_b$ are the indicated rows in the same two rational Kummer characters. The last congruence and primitivity are equivalent to being a unit multiple of the strict row modulo $p^k$. Centered residues already show existence.

## A lower bound for short integral rows

For an integer row $m=(m_1,m_2)$ put $\|m\|=\max(|m_1|,|m_2|)$. For every primitive row modulo $p$ satisfying $(m_1l_1+m_2l_2)/a\equiv0\bmod p^j$,
$$
                        \log(2\|m\|)\ \gg\ \frac{j}{p^3(\log p)^2}.      \tag{4}
$$
To retain this power of $p$ one can take a CM endomorphism to move the points into the formal group. Let $\lambda$ be the Frobenius endomorphism at the chosen $\bar\pi$ place in the CM model and $\delta=\lambda-1$. Its norm is $\#A(\mathbf F_p)\ll p$. The points $[\delta]P_i\in A(K)$ reduce to the origin, hence $u_i=\log([\delta]P_i)=\delta l_i$ lie in the formal logarithm disk. Their Néron–Tate heights are $O(p)$ by the CM degree formula. Both $u_i$ are nonzero. With $U=\max_i|u_i|_p$ one has
$$
      \log p\ \ll\ \log(p^{-1/(p-1)}/U)\ \ll\ p.                       \tag{5}
$$
For the lower bound both formal logarithms have valuation at least one. For the upper bound the valuation equals that of the formal parameter, and the local logarithmic denominator of the $x$-coordinate is twice this valuation times $\log p$. Its contribution to absolute height is bounded above by the global $x$-height, times the fixed degree of $K$, and that height is $O(p)$ by the fixed-curve canonical height comparison. These bounds also show $v_p(u_i)\log p\ll p$ for each $i$.

When both $m_i$ are nonzero, divide by a coefficient that is a $p$-adic unit. Up to interchange and sign the resulting linear form is $\beta u_1-u_2$ with $\beta\in\mathbf Q$ and $h(\beta)\le\log(2\|m\|)$. Its absolute value is at most $p^{-j}U$, and it is nonzero by independence of the rational points. Apply Corollary 2.1 of [Hirata-Kohno and Takada](https://www.jstage.jst.go.jp/article/kyushujm/64/2/64_2_239/_article). Their two point-height factors are each $O(p)$; the auxiliary logarithmic factor called $g$ there is $O(\log p)$; their normalized degree $d$ is bounded by (5) and $[K:\mathbf Q]=2$; and their $\log E$ is $O(p)$ by (5). Their bound therefore gives
$$
      j\log p\ll p^3(\log p)^3\log(2\|m\|),
$$
as claimed. The formal domain and the rationality conditions of their theorem hold for the fixed short integral model, since the exponential points are $[\delta]P_i$ over $K$ and the logarithms are in the formal disk. If one coefficient vanishes, its nonzero partner is a $p$-adic unit and (5) and the individual denominator bound give $j\log p\ll p$. This also gives (4).

## The upper estimate and primitive representatives

Let $\mathcal L_k$ consist of all integral pairs satisfying the congruence in (3) without the primitivity condition. It has determinant $p^k$, since $(l_1/a,l_2/a)$ is primitive. Equation (4) implies that every nonzero element of this lattice has norm at least a fixed multiple of $p^{\epsilon_p k}$, after taking $C_3$ small enough. For an element divisible by $p^j$, $j<k$, apply (4) to its primitive part at level $k-j$ and multiply the lower bound by $p^j$. For $j\ge k$, its norm is at least $p^k$.

In dimension two there is a basis whose larger norm is $\ll p^k$ divided by the shortest lattice norm. For example choose a shortest vector, which is primitive inside the lattice; choose a generator modulo it and subtract a multiple of the first vector to bound its parallel component. Its perpendicular component is the determinant divided by the first length. Minkowski's bound on the shortest length controls the remaining parallel component by the same order of magnitude. At least one of the two basis vectors is primitive modulo $p$, since $\mathcal L_k$ contains lifts of the primitive row $r$. Thus a primitive representative of norm $\ll p^{(1-\epsilon_p)k}$ exists. For $k=1$ a shortest vector already has norm $O(\sqrt p)<p$ at sufficiently large $p$ and is primitive. Finally the canonical height on the fixed rational Mordell–Weil lattice is a positive definite quadratic form, uniformly comparable with $\|(u,v)\|^2$. Applying these bounds to (3) proves (2).

This quantifies how the original field sits in the divisions of two fixed points. It does not prove that $\nu_p$ is finite for any new study prime.
