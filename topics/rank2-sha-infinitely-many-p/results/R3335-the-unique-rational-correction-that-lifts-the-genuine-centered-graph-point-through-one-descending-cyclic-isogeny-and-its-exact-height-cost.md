# R3335 — The unique rational correction that lifts the genuine centered graph point through one descending cyclic isogeny and its exact height cost

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-unique-rational-correction-that-lifts-the-genuine-centered-graph-point-through-one-descending-cyclic-isogeny-and-its-exact-height-cost.md)。以下保留全部证明正文。

# The unique rational correction that lifts the genuine centered graph point through one descending cyclic isogeny and its exact height cost

Let $A:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, and fix the original rational basis $P_1,P_2$ modulo torsion. Work at a sufficiently large strong split prime $p=\pi\bar\pi$ and put $N=p^b$, $b\ge1$. Use the true graph field $L=K((\psi_A/\bar\psi_A)\bmod N)$, its marking $\sigma_a$, and its original graph point $X_b\in A(L)$ with the fixed old trace. Take the actual integer numerator and its centered version
$$
 Y=\sum_{a\in(\mathbf Z/N)^\times}[a]\sigma_{a^{-1}}X_b,\qquad
 Y^0=2Y-[N]\operatorname{Tr}_{L/K}X_b ,
$$
where $a$ is represented in $[1,N-1]$. Thus $\sigma_{-1}Y^0=-Y^0$ exactly. Write $t=\min(b,\nu_p)$, with $\nu_p$ the content of the original strict class and $\nu_p=\infty$ for infinite usual primary.

Fix any free cyclic subgroup $C\subset A[N]$ transverse to **both** CM lines. All such subgroups are defined over $L$. Let $\phi:A\longrightarrow E=A/C$ denote the corresponding descending isogeny and $\widehat\phi:E\longrightarrow A$ its dual. There exists a **unique** residue pair
$$
                      (m_1,m_2)\pmod N                                      \tag{1}
$$
such that, putting $P=m_1P_1+m_2P_2$ for any integer lifts,
$$
                   Y^0+[\pi^b]P=\widehat\phi(W),\qquad W\in E(L).            \tag{2}
$$
The solution $W$ for specified lifts is unique. The ordinary content of (1), measured in $\mathbf Z/N$, is precisely $p^t$ (content $N$ for the zero pair). For $t<b$, dividing its two coordinates by $p^t$ gives, up to a common unit modulo $p^{b-t}$, the primitive relation between the two fixed elliptic logarithms defining the original strict rational line. In particular a single descending cyclic isogeny on the actual elliptic curve suffices at each depth. The pair (1) is zero at every depth if and only if the whole usual primary is infinite.

For every solution, the normalized Néron–Tate heights satisfy the exact identity
$$
                   \widehat h_E(W)=\frac{\widehat h_A(Y^0)}N+
                                           \widehat h_A(P).                \tag{3}
$$
The integer correction can therefore be minimized in the genuine positive-definite rational point lattice. If $b>\nu_p$ the minimum height excess in (3) is
$$
       \min\big(\widehat h_E(W)-\widehat h_A(Y^0)/N\big)
                   \gg p^{\,2\nu_p+2\epsilon_p(b-\nu_p)},\qquad
              \epsilon_p=\frac{c}{p^3(\log p)^3}.                         \tag{4}
$$
The implicit constants depend only on the curve and chosen basis. No choice of geometry of the varying elliptic curve or of a polarization scale enters (3).

## The cyclic isogeny condition

Choose ordinary bases of the two CM coefficient lines $V_+=A[\pi^b]$ and $V_-=A[\bar\pi^b]$. Over $L$ the Galois actions agree and are scalar. Write $C=\{(s v,v):v\in V_-\}$ with $s:V_-\to V_+$ an isomorphism. For any $D\in A(L)$ let $\delta_N(D)$ denote its ordinary Kummer class, with projections $\delta_+,\delta_-$. Since $\widehat\phi\phi=[N]$, its obstruction to lifting through $\widehat\phi$ is the image of $\delta_N(D)$ in $H^1(L,A[N]/C)$. Identifying the quotient by $(v_+,v_-)\mapsto v_+-s v_-$, this obstruction is $\delta_+(D)-s\delta_-(D)$. The kernel of $\widehat\phi$ is the same scalar quotient. A diagonal CM automorphism acting by $-1$ belongs to $G_L$, so the kernel has no $L$-rational point of nonzero order.

The [ordinary division field](../notes/2026-12-13-the-complete-affine-galois-group-of-the-usual-division-points-of-the-original-stickelberger-numerator-and-one-fixed-split-prime-selecting-its-smallest-field.md) and [one-sided rational origin](../notes/2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md) give $\delta_-(Y)=0$. Over $F=K(A[N])$ the remaining class and the opposite rational-point class of $p^t R_p^*$ generate the same cyclic group after identifying coefficient lines, where $R_p^*=r_1P_1+r_2P_2$ is the primitive strict rational combination. Indeed their homomorphisms from $G_F$ have precisely the same kernel and cyclic image of order $p^{b-t}$. Any change of coefficient identification is a unit. These class statements descend to $L$, since the inflation kernel $H^1(\operatorname{Gal}(F/L),V_\pm)$ vanishes by the central scalar $-1$ and oddness of $p$. Centering doubles the class, a unit, and the trace term disappears modulo $N$. Finally $[\pi^b]$ kills $V_+$ and acts on $V_-$ by a unit.

The classes $\delta_-(P_i)$ are independent of full order $N$ already over $L$. Over $K$ this is the ordinary CM Kummer injection together with primitivity of the two basis points over $\mathcal O_K$ at all sufficiently large $p$; it can also be tested over $K^{\rm ab}$ by restriction, whose kernel vanishes by the same central scalar on the abelian quotient. For primitivity, $A(K)$ modulo torsion is generated up to fixed index by the rational points and their CM multiples: conjugation separates the rational part from its $\sqrt{-3}$ multiple after inverting $6$. This gives the asserted injection of $(\mathbf Z/N)^2$ into the opposite Kummer component.

It follows that (2) has a single residue solution, zero for $t=b$ and otherwise a unit multiple of $p^t(r_1,r_2)$. This proves all the integral assertions. The quotient $E$ has endomorphism ring $\mathbf Z+N\mathcal O_K$ over the algebraic closure. Indeed the lattice of the mixed quotient is a superlattice of cyclic index $N$ of the original maximal CM lattice. Its multiplier order at $p$ consists of pairs $(x,y)$ integral with $x\equiv y\bmod N$, as seen by applying the multipliers to a generator on the mixed line. Integrality in the maximal order is automatic for every elliptic endomorphism. At other primes the old multiplier order is unchanged.

## The height and the opposite point

Since $\sigma_{-1}$ fixes $A(K)$ and negates $Y^0$, its canonical bilinear pairing with $[\pi^b]P$ vanishes. A cyclic isogeny scales the canonical height by its degree, and the CM multiplication $[\pi^b]$ has degree $N$. This proves (3). The true field generated by (1) is that of the opposite rational-point combination in the [one-rational-generator estimate](../notes/2026-12-13-the-exact-intersection-with-every-rational-point-division-tower-and-two-sided-height-bounds-for-a-single-rational-generator-of-the-original-field.md). Its lower bound applies to every lift of (1), including the one of minimum height, proving (4).

In the opposite direction write $C'=\sigma_{-1}C$ and $E'=A/C'$. The conjugate $\sigma_{-1}W$ is the unique lift of $-Y^0+[\pi^b]P$ through the dual of $A\to E'$. The element $\sqrt{-3}$ has opposite CM coordinates, both units at $p$. It sends $C$ bijectively to $C'$ and hence induces an actual degree-three $L$-isogeny $E\to E'$ at every depth. Thus both corrected points live on two explicit descending CM curves related by one fixed degree. Equations (1)–(4) identify the geometric cost once the original class is nonzero. They do not establish such nonvanishing for infinitely many $p$.
