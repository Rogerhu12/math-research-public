# The exact norm image across every even number of steps in the good projective tower

Use the good-up-to-twist setup of [the rational norm theorem](R2119-the-exact-norm-ideal-of-the-receiving-formal-group-along-the-good-projective-tower.md). For any admissible receiver $t$ take the original completions $F_i$ at $p$ and write $B_i=B(F_i)$ for the actual completed localized points, $C$ for the rational torsion of order $p$, $A_i=B_i/C$ and $N_{j/i}$ for point norms.

**Theorem.** For each $i\ge2$ there is a single index-$p$ subgroup $H_i\subset A_i$ such that
$$
                    N_{i+2l/i} B_{i+2l}=p^l H_i\qquad(l\ge1).              \tag{1}
$$
On the right multiplication by $p^l$ from $A_i$ to $B_i$ uses any lift. The action on $A_i/H_i$ is the unramified quadratic character. Thus if $d_i=[F_i:\mathbf Q_p]$ the local quotient by the norm is
$$
             B_i/N_{i+2l/i} B_{i+2l}
             \simeq C\oplus(\mathbf Z/p^l)^{d_i-1}\oplus\mathbf Z/p^{l+1}.
                                                                            \tag{2}
$$
In particular the one-step loss in the general [uniform height bound](R2119-a-uniform-relative-height-for-divisibility-of-all-local-norms.md) can be removed for every such $i$. The bound $2l$ is sharp at each $i$.

The index in (1) could a priori grow by a factor $p$ every two levels. We prove the index for two levels by formal coordinates, then prove stabilization using the rational torsion term in local duality.

## 1. Normalizations

Put $n=p+1$, $s_i=p^{i-1}$ and $e_i=n s_i$. As in §1 of [the good lower-limit theorem](R2119-a-positive-lower-limit-for-a-single-receiver-in-the-good-supersingular-case.md) the local group is dihedral with cyclic rotations of order $n s_i$ forming inertia and a reflection acting by inversion. Write $I$ for the rotations of order dividing $n$, and $\tau$ for a compatible generator of the principal rotations. The residue field is $k=\mathbf F_{p^2}$. Use integer depth $\operatorname{ord}_i$ at level $i$, and $B_i^j$ for points of depth at least $j$ in a formal coordinate. The step $F_{i+1}/F_i$ has lower break and different exponent
$$
                 b=n(p^i-1)/(p-1),\qquad e_{i+1}-2                         \tag{3}
$$
as in §1 of the rational norm theorem.

The field $F_1$ contains a uniformizer $\varpi$ with $\varpi^n=p$. Indeed on the good twist of $E$ the reduction of the multiplication series starts with $-X^{p^2}$, since the supersingular elliptic curve over $\mathbf F_p$ has Frobenius trace zero. For any nonzero $p$-torsion parameter $z$ the valuation is $1/(p^2-1)$ in absolute normalization, and $z^{p^2-1}/p$ has residue one by the multiplication equation. Hensel lifting gives the unique $n$-th root of $p$ asymptotic to $z^{p-1}$. Scalar action preserves this leading term and therefore fixes the root. Choose a compatible reflection $\iota$ fixing $\varpi$. Use an integral coordinate over $\mathbf Q_p(\varpi)$ of the good formal model of the receiver. Then $\iota$ acts on parameters by ordinary field action. By the rational norm theorem the group $B_i$ is the formal group on the maximal ideal, with torsion exactly $C$.

Through any chosen finite range take uniformizers $\pi_j$ fixed by $\iota$, compatible under ordinary field norm downwards, with $\pi_1/\varpi$ of residue one. Take a uniformizer of the reflection-fixed field at the top, which remains a uniformizer since the reflection acts nontrivially on residues. Take norms down, then rescale at the top by a Teichmüller unit from $\mathbf F_p^\times$ to arrange the bottom residue. In particular $\pi_j^{s_j}/\varpi$ has residue one.

Write $[p](X)=\sum b_k X^k$ for the receiving formal series and put
$$
                V(X)=\sum b_{pk}X^k=f(X^p)+\varpi^2 g(X),
                \qquad f(X)=\sum b_{p^2k}X^k .
$$
By §2 of the rational norm theorem both series $f,g$ are integral, and
$$
                      f'(0)\equiv -1,\qquad g'(0)\equiv -1                 \tag{4}
$$
on residues. For $g$ the sign follows by inserting a nonzero point of $C$ with parameter $\varpi$ times a unit of residue in $\mathbf F_p^\times$. We detail the sign for $f$.

The rank-two Tate lattice has determinant cyclotomic, so its exterior product gives a perfect alternating pairing into the cyclotomic lattice. By Tate, [p-Divisible Groups](https://math.bu.edu/people/jsweinst/AWS/Files/TatePDivisibleGroups.pdf), Theorem 4, the resulting isomorphism to the Cartier dual and its inverse extend over the good-model ring. Alternation extends by flatness at finite levels. Work on the special formal group over $\mathbf F_p$ and write $P(X,Y)$ for this multiplicative pairing at level one, with $X^{p^2}=Y^{p^2}=0$. The coefficient of $X$ is a nonzero primitive function of $Y$, by perfection on dual numbers and bilinearity. Its linear term vanishes by alternation. Its first degree must be a power of $p$ by the binomial coefficients of the lowest homogeneous term in the primitive equation. Thus its first term is $aY^p$, $a\ne0$. By alternation the coefficient of $X^pY$ is $-a$.

Let $F(X)=X^p$ and write $[p]=W\circ F$ on the special group, where $W$ starts with $uX^p$, $u$ the residue of $f'(0)$. Then
$$
                              P(FX,Y)=P(X,WY).
$$
Indeed lift $X=[p]x$, $Y=Fy$ locally for the flat topology, with $x,y$ at level two. This is possible also for the second lift by adjoining a $p$-th root of the parameter. For the level-two pairing $P_2$ we have
$$
          P(FX,Y)=P_2(Fx,Fy)=P_2(x,y)^p=P_2(x,[p]y)=P(X,WY)
$$
by compatibility and definition over $\mathbf F_p$. Comparing $X^pY^p$ gives $a=-au$, proving (4).

## 2. Dividing a two-step norm

Fix $i\ge2$, abbreviate $s=s_i$, $S=ps$ and set
$$
                              D=D_i=\frac{2ps-2}{p-1}.
$$
Let $x$ have depth $j\ge1$ at level $i+2$, and let $z$ be the ordinary field norm of its parameter down one step. This has depth $j$ at level $i+1$. Denote the next ordinary norm by $z_0$. In coordinates put
$$
                    y=N_{i+2/i+1}x,\qquad y_0=f(z_0)\in B_i.
$$
Use the formal sum expansion in §2 of the uniform height bound. At level $i+1$ it gives
$$
             \operatorname{ord}_{i+1}\big(y-V(z)\big)
                        \ge e_{i+1}+\lfloor(j-2)/p\rfloor .                \tag{5}
$$
Indeed the nonfixed monomials of total degree $r$ give traces from depth at least $rj$, with this bound using $rj$ in place of $j$ by (3). The fixed monomial coefficients differ from the corresponding coefficients of $V$ by multiples of $p$.

Also $\operatorname{ord}_{i+1}(z^p-z_0)\ge pj+2S$. For every automorphism $\sigma$ of the lower step, $\sigma z/z-1$ has depth at least $b\ge S$ by (3). Their sum has depth at least $e_{i+1}-p-1$ by the trace of $z$ and (3), which is greater than $2S$. Expand the product to obtain the bound.

It follows that the formal difference $y\ominus y_0$ has depth at least
$$
                  \min(2S+j,\,e_{i+1}+\lfloor(j-2)/p\rfloor).
$$
It lies in the isometric range of the logarithm, of absolute valuation greater than $1/(p-1)$. Put
$$
          T=\operatorname{Tr}_{F_{i+1}/F_i}/p,\qquad
          r(x)=y_0\oplus\log^{-1}\big(T\log(y\ominus y_0)\big).
$$
This makes sense since $T$ sends a depth-$d$ ideal onto the depth-$\lfloor(d-2)/p\rfloor$ ideal by (3), and $2s-1>e_i/(p-1)$. On the deep ball the point norm is the trace in logarithms, hence
$$
                              N_{i+2/i} x=[p]r(x).                         \tag{6}
$$
Thus we obtain a homomorphism $f_i:A_{i+2}\to A_i$ given by the norm divided by $p$ modulo $C$, equivariant for local Galois action. Define $H_i$ to be its image.

## 3. The missing residue line

For $1\le j\le D-1$ let $\alpha\in k^\times$ be the leading residue of $x$ in $\pi_{i+2}$. The leading residue of $z$ is $\alpha^p$ and that of $z_0$ is $\alpha$. Hence $y_0$ has depth $j$ and leading residue $-\alpha$. By (4)–(5) the logarithm of the formal difference has depth $2S+j$ with leading residue $-\alpha^p$. Its normalized trace has depth at least
$$
                   \lfloor(2S+j-2)/p\rfloor
                                =D+\lfloor(j-D)/p\rfloor .
$$
This exceeds $j$ for $j\le D-2$. For $j\ge D$ both contributions to $r(x)$ have depth at least $D$, by the bounds in §2.

At $j=D-1$ the input depth for $T$ is $pD+1$. The map $T$ takes this grade to depth $D-1$ with residue multiplier $+1$. To see this write
$$
          \sigma(\pi_{i+1})/\pi_{i+1}=1+c\pi_{i+1}^b+\cdots
$$
for a generator of the lower step. The nonzero residue $c$ satisfies $c^p=-c$ by conjugation by $\iota$. The operator $\sigma-1$ takes depth $d$ to at least $d+b$ with multiplier $dc$. Since $b\equiv1\bmod p$, its $(p-1)$-st power at $d=pD+1$ has multiplier $(p-1)!c^{p-1}=1$. The final depth is
$$
                        pD+1+(p-1)b=p(D-1)+e_{i+1}.
$$
All other terms in the trace polynomial in $\sigma-1$ have coefficients divisible by $p$, so have higher depth. The normalization of the uniformizers gives the claimed multiplier after division by $p$.

Consequently the grade of $r(x)$ at depth $j$ for $j\le D-1$ is
$$
                   \begin{cases}
                         -\alpha & j<D-1,\\
                         -\alpha-\alpha^p & j=D-1 .
                   \end{cases}                                            \tag{7}
$$
The second image is precisely the positive line for $\iota$.

We check that all depths from $D$ onwards are filled. The first norm from level $i+2$ fills the subgroup $B_{i+1}^{pD+3}$. In fact use input depths $D+1\le j\le pS-2$. The Hasse term $\varpi^2g(z)$ gives arbitrary leading residues at depths $2S+j$, starting at $pD+3$. The $f$ term has greater depth since $(p-1)j>2S$, and (5) is strictly greater than $2S+j$ throughout this range. These output depths end at $e_{i+1}+S-2$. For depth $e_{i+1}+q$, $q\ge S-1$, use input depth $p(q+1)+1$. Its linear trace is onto on this grade by (3), the next input depth raising the trace bound by one. All nonfixed terms of degree at least two have greater depth by the refined estimate in (5). Both terms in $V(z)$ also have greater depth. Successive approximation and compactness prove the assertion. On this deep subgroup the second norm gives exactly $p B_i^D$ by the ideal formula for $T$ and invertibility of logarithms. This proves $[A_i:H_i]\le p$.

A point $w\in B_i^{D-1}$ anti-invariant under $\iota$ with nonzero leading residue cannot have $[p]w=N_{i+2/i}x$. Otherwise project $x$ to the anti-invariants and still have the same equation. Then $r(x)\ominus w$ belongs to $C$. If nonzero it would force $r(x)$ to have depth $s<D-1$ with positive leading residue, impossible by the first line of (7) for an anti-invariant input. With zero difference the second line of (7) is impossible. This proves exact index $p$ and negative reflection sign.

The quotient is a quotient of the grade at $D-1$. For a tame rotation write $\lambda$ for the residue of its ratio on $\pi_i$. The formal descent derivative has residue $\lambda^{-s}$ since a fixed rational generator of $C$ has depth $s$. Thus the action on this grade has multiplier $\lambda^{D-1-s}=1$, using $D=2(1+p+\cdots+p^{i-1})$ modulo $n$. The principal rotations act trivially on an order-$p$ quotient. This proves the character assertion.

## 4. Stabilization by local duality

Write $G_j=\operatorname{Gal}(F_j/\mathbf Q_p)$ and $U_j=\langle\tau\rangle\subset G_j$. Define
$$
               R_j=\big((A_j^I)_{U_j,\mathrm{tors}}\big)^- ,
$$
taking torsion in the coinvariants and then the negative reflection eigenspace. By cyclic cohomology and local duality,
$$
          R_j\simeq H^1(G_j,B_j)
                \simeq\big(B(\mathbf Q_p)/N_{F_j/\mathbf Q_p}B_j\big)^\vee
                \simeq C\oplus\mathbf Z/p^{\lfloor j/2\rfloor-1}
                              \qquad(j\ge2).                              \tag{8}
$$
Here is the justification with the signs. Restrict to $U_j$ and take tame and reflection invariants, since the index is prime to $p$. For the trivial torsion line $C$ both $H^1(U_j,C)$ and $H^2(U_j,C)$ have negative reflection sign, by inversion on the generator and on the defining power relation. Thus we can replace $B_j$ by $A_j$. A cocycle evaluated at $\tau$ identifies $H^1(U_j,A_j^I)$ with the kernel of the norm on coinvariants, which equals the torsion since the lattice is free. Conjugation by $\iota$ introduces a minus sign by evaluation at $\tau^{-1}$. This gives the first isomorphism, compatible with inflation by inclusion of point representatives. The second is inflation-restriction for local Weil–Châtelet groups and Tate duality with the self-dual localization. Completion does not change the specified $p$-part of finite group cohomology, since the discarded prime-to-$p$ part has invertible multiplication by $p$. The last isomorphism follows from the rational norm theorem.

For $j\ge4$ the map on $R$ induced by $f_j$ has cyclic image. Indeed the character dual to the torsion summand of the rational points in (8), using the free complement of the rational norm theorem, inflates from level $j$ to the same summand at $j+2$. On inflated representatives $f_j$ acts by multiplication by $p$, so it kills this summand. Consequently the quotient map
$$
                           \chi_j:A_j\longrightarrow A_j/H_j
$$
is nonzero on $R_j[p]$. To check this, the quotient character factors through tame invariants and principal coinvariants, with negative reflection sign. The kernel there is the image of $f_j$ by right exactness of coinvariants and exactness of prime-to-$p$ projection. Every torsion element in that image comes from torsion, since on rationalized principal coinvariants $f_j$ induces an isomorphism by averaging. But $R_j[p]$ has rank two by (8), and the image on $R$ is cyclic.

Now put $j=i+2$, $H=\operatorname{Gal}(F_j/F_i)$. The image of
$$
                       H^1(H,B_j)\xrightarrow{\operatorname{cor}}
                                      H^1(G_j,B_j)=R_j
$$
contains $R_j[p]$. Indeed under local duality the dual map is restriction of points
$$
                  B(\mathbf Q_p)/N_{F_j/\mathbf Q_p}B_j
                              \longrightarrow B_i/N_{j/i}B_j .
$$
Its kernel is contained in the multiples of $p$ since $N_{j/i}B_j\subset p B_i$ and restriction from the rational points modulo $p$ is injective. The latter follows from the local Kummer map and (5) of [the projective disjointness theorem](R2119-the-original-projective-tower-and-the-whole-maximal-pro-p-extension-of-the-cyclotomic-field.md). Dualizing proves the inclusion.

In particular $\chi_j$ is nonzero on $\ker f_i$. Indeed a cocycle for $H$ takes its generator $\tau^{s_i}$ to a point $z$ of norm zero down to $F_i$. Its corestriction to $U_j$ is represented by $z$ modulo $(\tau-1)$, by using the consecutive powers of $\tau$ as coset representatives. Corestricting further to $G_j$ and restricting to $U_j$ sums the tame and reflection conjugates on cohomology. All the resulting representatives in principal coinvariants still come from points of norm zero down to $F_i$ since $H$ is normal, including the sign from inversion. Thus the preceding nonvanishing on $R_j[p]$ proves the claim.

It follows that $H_{i+2}+\ker f_i=A_{i+2}$ and $f_i(H_{i+2})=H_i$. Iterating proves (1), including the full equality in $B_i$ by (6), and the elementary divisors give (2). Finally the norm from $i+1$ to $i$ contains all sufficiently deep grades as in §3, and it also has nondivisible elements modulo $pA_i$. Indeed inputs of depth one give arbitrary leading residues at depth $p$ by (5) with $S$ replaced by $s$. For $i\ge2$, the image $pB_i$ starts strictly deeper than $p$ by (6) of the rational norm theorem, and $C$ has positive reflection sign. Taking the negative line thus gives a nonzero residue modulo $pA_i$. In fact at least two independent residues survive: use also depth two and the negative line at depth $2p$, with $pB_i$ still deeper and $C$ positive. Hence the one-step norm on $A_{i+1}$ remains nonzero modulo $pA_i$ even on the index-$p$ subgroup $H_{i+1}$. Applying (1) to the upper $2l-2$ steps for $l>1$, or using the single step for $l=1$, proves failure of divisibility by $p^l$ at distance $2l-1$.
