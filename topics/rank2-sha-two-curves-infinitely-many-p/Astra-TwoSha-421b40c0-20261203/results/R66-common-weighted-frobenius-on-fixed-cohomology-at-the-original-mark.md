# R66. A common weighted Frobenius on fixed coherent cohomology reads both original central digits

Let $b=1,3$ index the two original marked theta rows of R23–R27. Use their actual scalar functions $F_b(t_b)$ in their respective algebraic Hodge frames; all constants and marks are placed in one fixed number field $K$. No new vector in the tame representation is selected. We construct one cohomology space, one marked principal part and one weighted Frobenius endomorphism in each sufficiently large inert characteristic. Its pairings against two fixed differentials in the original fine frames give the two original first digits.

## The common coordinate, cover and original scalars

Write $v_b=b^3$ and $s=t_b/v_b$, so the two discriminant factors $d_b(t_b)=1-27t_b^2/(4b^6)$ both pull back to $d(s)=1-27s^2/4$. The original even solution $B_b$ and odd solution $T_b$ of the Picard–Fuchs equation have respective initial conditions $(1,0),(0,1)$ in $t_b$. Changing coordinates in that equation gives
$$
 B_b(v_b s)=B_1(s),\qquad T_b(v_b s)=v_bT_1(s),\qquad
 X_b(v_b s)=v_b X_1(s),\qquad X_b=T_b/B_b.                         \tag{1}
$$
In particular $\widehat F_b(s)=F_b(v_bs)$ means pullback of the *given scalar* on its fine cover. Transporting an abstract weight-one form to a newly chosen differential and discarding its scaling could change this scalar. Our prescription (1) fixes it from the outset. It is also induced by $x=b x_1,\ y=b^{3/2}y_1,\ t_b=b^3s$ on the Weierstrass family after adjoining $\sqrt b$, if that identification is desired.

Take the normalization of the component through the pair of original marks of the fiber product of their fixed fine covers over the $s$-line, and its smooth compactification $X/K$ (enlarge $K$ once). Both maps are unramified above the chosen center on the given branch, where $t_b$ are parameters. Thus the pair determines a single smooth point $O\in X(K)$, with parameter $s$. After excluding finitely many primes all these fixed data, including the regular parameter and distinct branch divisors where required, spread out. On $X$ fix the two meromorphic differentials
$$
              \eta_b=\widehat F_b(s)\,ds/d(s).
$$
In particular they are regular at $O$; each has order four there. Formula (1) in characteristic zero gives, for every $m$,
$$
   [X_1^m](B_1\widehat F_b)=v_b^m[X_b^m](B_b F_b)
                              =v_b^m\kappa_{b,m}.                       \tag{2}
$$
This equality avoids any assumption that the two Witt-coordinate Frobenius lifts for $t_b$ and $s$ agree after a scalar change: both rows will be read using only the original $b=1$ relative Frobenius with $s\mapsto s^p$. The normalized period jet needed for the second row is the same by (1).

## A single sheaf map and its Serre pairing

For any sufficiently large $p\equiv3\bmod4$ and place of $K$ above it, work over the perfect residue field $k$, enlarged for a rational mark if needed. Put $q=p^2$. Let $B_{\rm Fr}(s)$ and $h(s)$ denote the upper coordinates of the two global normalized relative elliptic Frobenius columns for $b=1$ in the global-companion supplement to R64. Thus $h=s+O(s^3)$ is the actual Hasse polynomial after scalar normalization, the divided Hodge column has upper coordinate $B_{\rm Fr}=B_1\bmod (p,s^{p-2})$ in the required scalar jet, and their determinant is $d(s)^{p-1}$. Define the rational function with coefficients in the specified residue field
$$
                  m_p=s^{q-2p}B_{\rm Fr}(s)h(s)^{p-2}.                 \tag{3}
$$
On the base line the poles of $B_{\rm Fr}$ at infinity and the discriminant points have orders $O(p)$, and $h$ is polynomial of degree $<p/6$. Pulling to the fixed cover multiplies pole bounds only by its fixed ramification indices. Choose a single effective divisor $D$ on $X$, away from $O$, supported on the inverse images of infinity and the discriminant and on the poles of the two $\eta_b$. Taking fixed, sufficiently large multiplicities gives, at all sufficiently large good primes,
$$
        (m_p)+(q-1)D_k\ \ge0,\qquad \eta_b\in H^0(X,\Omega^1(D)).       \tag{4}
$$
Here $(m_p)$ is the full principal divisor and (4) includes regularity at every other point.

Let $L=\mathcal O_X(-D)$ and $V=H^1(X,L)$, a fixed number-field space with good integral reduction after further finite exclusions by coherent base change. The absolute $q$-power Frobenius $F_X^2$ in characteristic $p$ and (4) give an actual morphism of sheaves of abelian groups, semilinear on scalars, on $X_k$:
$$
                 L_k\longrightarrow L_k,\qquad a\longmapsto m_p a^q .
                                                                          \tag{5}
$$
Equivalently there is an $\mathcal O_{X_k}$-linear map $(F_X^2)^*L_k\to L_k$ by $m_p$. If $a$ vanishes to order $D_k$, then $m_p a^q$ vanishes to order at least $qD_k-(q-1)D_k=D_k$, which proves (5) in every local ring. Write $A_p:V_k\to V_k$ for the induced $q$-semilinear map.

Take the fixed principal-part class $\epsilon_O=\partial(1/s)\in V$, from $L(O)/L$ at $O$; use the residue convention $\langle\partial u,\eta\rangle=\operatorname{Res}_O(u\,\eta)$. Under (5) its representing Laurent part becomes $m_p/s^q$. One can use the standard principal-parts representation of $H^1(L_k)$ to see this directly: (5) acts on the rational functions and their local completions, preserves local regular $L_k$ sections, and therefore descends to their cohomology quotient. Consequently
$$
 \begin{split}
 \langle A_p\bar\epsilon_O,\bar\eta_b\rangle
    &=\operatorname{Res}_O\!\big(s^{-q}m_p\bar\eta_b\big)\\
    &=[s^{q-1}]\,s^{q-2p} B_{\rm Fr}h^{p-2}\widehat{\bar F}_b/d\\
    &=v_b^{\,p+1}\,\bar\kappa_{b,p+1}.                                  \tag{6}
 \end{split}
$$
For the last equality, the untwisted double-Cartier residue calculation of R64 applies to the $b=1$ coordinate with the pulled-back $\widehat F_b$; its proof uses only the original order-four condition, (1), the two low period jets, and (2). Equivalently the coefficient at $s^{q-1}$ is $[s^{p-1}]\widehat{\bar F}_bB_{\rm Fr}/(dh^2)$, which is the first moment for $X_1$. Thus no Serre pairing normalization or Frobenius root of the marked coefficient is suppressed. For $a,c\in k$, the pairing with $A_p(a\bar\epsilon_O)$ against $c\bar\eta_b$ is $a^q c$ times (6). The rational unit $v_b$ arises from the change of the moment variable (2), not from this semilinearity. The original first signed digit is $-\langle A_p\bar\epsilon_O,\bar\eta_b\rangle/((p+1)c_b^{\rm node}v_b^{p+1})$ by R64, with the unchanged original isogeny-frame constant.

In particular a primitive central digit for either curve is precisely a nonzero one of the displayed two matrix entries, and implies usual finiteness at this prime. Simultaneous infinite usual primary groups force the single vector $A_p\bar\epsilon_O$ into the simultaneous kernel of the two fixed covectors. The construction is global coherent cohomology on a fixed curve, with a single multiplier extracted from the actual elliptic Frobenius, common to both original rows. Nonvanishing for infinitely many $p$ is still required.

## The ramification of the actual rank-one multiplier

At any noncentral nonzero root $r$ of $h$ on the $s$-line, $h'(r)\ne0,\ d(r)\ne0$ and $B_{\rm Fr}(r)h'(r)=d(r)^{p-1}\ne0$ by the normalized determinant. Thus $\operatorname{ord}_r(m_p)=p-2$. The number of such roots grows with $p$, and all but a bounded number avoid the fixed branch locus of $X$ and the support of $D$. On points of $X$ above those roots this is the same exact order. A rational change of frame $u$ for the rank-one semilinear sheaf map (5) changes the divisor of its multiplier by $(q-1)(u)$ up to the orientation of the frame change. The corresponding prime-to-$p$ Kummer cover over $\bar k(X)$, given by a $(q-1)$-st root of $m_p$ or of its reciprocal, has inertia order
$$
              \frac{p^2-1}{\gcd(p^2-1,p-2)}
                    =\frac{p^2-1}{\gcd(3,p-2)}
$$
at every such point. An additional fixed finite cover cannot remove this ramification at arbitrarily many of those unbranched points. This explicitly precludes a rational gauge making the *same rank-one map* an everywhere invertible Frobenius away from a fixed divisor. Formula (6) requires only the coherent weighted map, which is defined even at its zeros. It gives no identification of these entries with the unweighted Frobenius of a fixed absolute motive.
