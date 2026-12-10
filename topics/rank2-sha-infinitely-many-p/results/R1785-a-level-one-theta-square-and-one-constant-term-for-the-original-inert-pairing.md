# R1785 — A level one theta square and one constant term for the original inert pairing

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-level-one-theta-square-and-one-constant-term-for-the-original-inert-pairing.md)。以下保留全部证明正文。

# A level one theta square and one constant term for the original inert pairing

Let $p>11$ be sufficiently large and inert in $K=\mathbf Q(\sqrt{-3})$. Use $X$, $M_c$, $A$, $\phi$ and the Kodaira–Spencer normalization of [the original inert pairing](../notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md) for $E:y^2=x^3+225$. Take a connected principal level, with effective group $G$ over level one, and put $d=|G|$. Discard the fixed primes dividing $d$. The test differential $\phi$ is killed by Cartier. In characteristic $p$ set
$$
     F=\frac1d\sum_{\gamma\in G}
                    (M_c|_{p+3}\gamma)(\phi|_2\gamma)^p.
$$
This is a level one cusp form of weight $3p+3$. Use $M_r,S_r$ for the level one holomorphic and cuspidal spaces of weight $r$ over $\overline{\mathbf F}_p$. Write $\theta$ for the modular theta operator in that pairing, of degree $p+1$ with expansion $q\,d/dq$. Then there are **unique**
$$
       H\in S_{2p+4},\qquad h\in M_{p+1},\qquad
                        F=A H+\theta^2 h.
$$
The full original sum is
$$
    \boxed{\qquad
        \sum_{x\in X,\ A(x)=0}\frac{M_c(x)\phi(x)^p}{A'(x)^3}
                          = -2d\,[q^0]h .
          \qquad}                                                   \tag{1}
$$
In particular the bad hypothesis of an infinite usual primary forces the level one $h$ to be **cuspidal** for every one of the original rows. This also gives an exact test of the first simultaneous precision in the multiplicative coefficients by varying $\phi$ as in the pairing. We give a fixed rational matrix for computing this single constant.

## Proof on the whole level one space

The standard ring description $M_*=\overline{\mathbf F}_p[Q,R]$ in even weights, $Q=E_4$, $R=E_6$, follows directly from short Weierstrass equations with specified invariant differential in characteristic greater than three. Indeed their two coordinates are the normalized invariants of degrees four and six. Regularity off the nodal locus allows the inverse of $\Delta=(Q^3-R^2)/1728$, and regularity at the nodal locus removes this denominator by the Tate expansion, since $\Delta$ has simple order and the discriminant is irreducible. The missing origin has codimension two. Thus invariants descending from principal level are the stated polynomials. At cusps the expansion of a descended form has integral exponents by translation invariance. The cusp ideal is $(\Delta)$. In particular $M_2=0$.

Consider the map $(H,h)\mapsto A H+\theta^2 h$ on the indicated spaces. Both terms are cuspidal. At every supersingular point the modular theta restriction rule gives
$$
             \theta^2 h=(p+1)(2p+2) A'^2 h=2 A'^2 h .
$$
Thus if the output vanishes, $h$ vanishes at every such point. The Hasse zeros are simple and there are no others, so $h/A$ is holomorphic of weight two at level one. This forces $h=0$, then $H=0$. For $p=12m+5$ the dimensions of $S_{2p+4},M_{p+1},S_{3p+3}$ are $2m,m+1,3m+1$, respectively. For $p=12m+11$ they are $2m+1,m+2,3m+3$. This follows by counting the monomials of the polynomial ring, and proves surjectivity.

The sum in (1) is unchanged by averaging its numerator over the group, since $A'$ on the simple zero divisor is equivariant, and the powers of the Hodge line cancel. This argument counts the points on the fine curve, including all those over elliptic moduli. Substituting the decomposition therefore gives $2\sum_{A=0}h/A'$. On $X$ the differential $h/A$ has simple-pole residues $h/A'$ at that divisor. At each cusp its residue is the cusp width times $[q^0]h$, because $A$ has expansion one. The widths sum to $d$, the degree of the map of coarse curves. The residue theorem gives (1).

## Two fixed series give every unmarked column

Use the following rational series in $q$, with all fractional powers expanded with constant term one:
$$
 z=\Delta/Q^3,\qquad I=R Q^{-1/2},\qquad
 J=\begin{cases}R Q^{-5/4}&p\equiv5\bmod12,\\
                  Q^{1/4}&p\equiv11\bmod12.\end{cases}
$$
Let $a=\dim S_{2p+4}$, $b=\dim M_{p+1}-1$, and $N=a+b+1=\lfloor(p+1)/4\rfloor$. Form a square matrix $D_p$ using rows $1\le t\le N$:
$$
 \left(\ \big([q^t]I z^i\big)_{1\le i\le a},\
       \big(t^2[q^t]J z^j\big)_{1\le j\le b},\
                  t^2[q^t]J\ \right).
                                                                    \tag{2}
$$
All entries are integral away from two. Write $D_p(f)$ for replacement of the last column by $([q^t]f)_{1\le t\le N}$. We have
$$
            \det D_p\ne0\bmod p,\qquad
       \mathcal B_{p,c}(\phi)=-2d\,\frac{\det D_p(F)}{\det D_p}
                                        \quad\bmod p.               \tag{3}
$$

In detail, $S_{2p+4}$ has basis $R Q^{(p-1)/2} z^i$, $1\le i\le a$. For $M_{p+1}$ use $R Q^{(p-5)/4}z^j$ or $Q^{(p+1)/4}z^j$ according to the two cases, $0\le j\le b$. Each is holomorphic by the indicated upper limits. The orders are distinct, so dimension gives the assertion. In the $q$-expansions below index $p$ one can drop $Q^{p/2}$ or $Q^{p/4}$ by Frobenius, proving (2) for the image columns. In the target space the first $N$ positive coefficients give coordinates. Indeed the same construction with leading factor $R Q^{(3p-3)/4}$ for $p=12m+5$ and $Q^{(3p+3)/4}$ for $p=12m+11$, multiplied by $z^i$ for $1\le i\le N$, gives a triangular basis. Thus the direct sum already proved gives invertibility. Only the last source vector contributes to the constant of $h$. Cramer's rule proves (3).

This produces a precise change of rank. With the original marked column in the last position, infinitude forces rank $N-1$, with a minor of that size guaranteed nonzero. With the unmarked last column the rank is always $N$. In either residue class the unmarked columns in (2) are initial segments of the same two infinite arrays. The rank drop for the actual marked column must still be excluded infinitely often.
