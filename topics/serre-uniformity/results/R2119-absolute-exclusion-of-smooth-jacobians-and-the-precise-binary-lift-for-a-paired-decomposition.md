# Absolute exclusion of smooth Jacobians and the precise binary lift for a paired decomposition

**Proved.** Use [the rational fourfold construction](R2119-the-exact-rational-principal-spectrum-on-a-fourfold-with-no-geometric-jacobians.md). The smooth-Jacobian exclusion holds over the algebraic closure **without** any rational binary hypothesis, including at every good specialization of odd characteristic where the stated polarized automorphism and alternating condition specialize. In particular it holds at every odd $q\ne p$ of good reduction of $E$. Moreover:

* Every geometric decomposition of the fourfold into indecomposable principally polarized factors is paired by the order-four automorphism. In particular the polarized fourfold, when decomposable, is a polarized square.
* There is a specific norm-minus-one graph surface $B$ and a specific involution $\varphi$ on $B[2]$ for which the fourfold is the double gluing $(B\times B)/\Gamma_\varphi$. When $B$ is indecomposable, the fourfold decomposes **if and only if** $\varphi$ lifts to a polarized involution of $B$.
* For general $B$ the exact criterion allows an orthogonal summand on which $\varphi$ exchanges two factors. More precisely one must have a polarized decomposition $B=B_+\times B_-\times B_0$, with zero factors allowed, such that $\varphi$ interchanges $B_+[2],B_-[2]$ and preserves $B_0[2]$, and on $B_0[2]$ lifts to a polarized involution of $B_0$.

Here involutions may have square one without being required to be nonidentity. The specific $\varphi$ on the whole surface is nonidentity. The statements are geometric; all polarized products and automorphisms in the proof can be taken over an algebraically closed field.

## 1. The alternating obstruction

Use multiplicative Weil pairings. For the automorphism $\iota$ induced by the two simultaneous quarter turns,
$$
                \iota^2=-1,\qquad e_2(v,\iota v)=1
                                  \quad(v\in D_X[2]).              \tag{1}
$$
Indeed the quotient is odd and its polarization pulls back to $pI_4$. On the product binary module each quarter turn interchanges two entries, whose two pairing contributions are inverses. This is preserved under good reduction away from two.

Over any algebraically closed field of characteristic different from two, a Jacobian of a smooth curve of genus at least two cannot have (1). By the strong Torelli argument in §3 of the cited construction, the curve would be hyperelliptic, and the induced involution on its hyperelliptic line would fix exactly two branch points. Let $P$ be a fixed Weierstrass point and $Q$ a nonfixed one. In the even-subset description of binary torsion the class $v=[Q-P]$ has subset $\{P,Q\}$ and $\iota v$ has subset $\{P,\iota Q\}$, writing the curve action for either lift. The pairing is $(-1)$ to the size of the intersection, giving $-1$.

For completeness this pairing calculation follows from the functions $(x-x_i)/(x-x_j)$ on the hyperelliptic line lifted to the curve, taking infinity outside the branch set. They have divisor twice the difference of the corresponding ramification points. The Weil formula on disjoint pairs gives one by cancellation of cross ratios. The pairs generate the full binary group: even subsets modulo complement give the classes by subtracting half their cardinality times a fibre, with the total set principal after that subtraction by the hyperelliptic equation. For a proper subset of size $2m\le g+1$ the functions with poles bounded by $m$ times the fibre at infinity are polynomials in $x$ of degree at most $m$ since $m<g+1$. No such polynomial has simple zeros at those distinct ramification points. This proves injectivity and hence generation by counting. By bilinearity and the disjoint-pair calculation the pairing of a fixed pair with all pairs sharing one of its elements has a common value, necessarily $-1$ by nondegeneracy. This proves the formula used above.

An elliptic factor cannot itself have (1): a nonzero binary vector has its own span as orthogonal complement, forcing $\iota$ to fix all binary torsion. Yet $(1-\iota)^\dagger(1-\iota)=2$ gives degree two for $1-\iota$ on that factor.

## 2. Paired decompositions

Recall why polarized automorphisms permute the indecomposable factors. Symmetric integral idempotents on a principally polarized variety commute. In fact for two such projections $P,Q$ consider $PQP$. In a faithful real representation with Rosati as adjoint (for example the left regular representation of the real endomorphism algebra with its positive trace pairing), its eigenvalues belong to $[0,1]$. They are algebraic integers with all conjugates in that interval by the integral endomorphism lattice. Every nonzero one must be one by taking its norm. Thus $PQP$ is idempotent, whence $PQ(1-P)QP=0$ and $(1-P)QP=0$. Taking adjoints gives commutation. The primitive projections consequently form the unique collection of indecomposable polarized factors, since any two decompositions have their common refinement by products of projections. An integral symmetric projector gives a product by its image and the image of its complement.

The permutation of these factors by $\iota$ has order at most two. On any fixed factor both parts of (1) persist. A fixed elliptic factor is impossible, and so is a fixed indecomposable surface since an indecomposable principally polarized abelian surface is a smooth genus-two Jacobian. One can see the latter by the irreducible theta divisor of arithmetic genus two: a normalization of genus at most one would map to a point or an elliptic translate, contradicting ampleness. Its Jacobian mapping to the surface identifies the principal polarizations by the theta divisor. A fixed threefold in a decomposable fourfold would leave a fixed elliptic curve. Hence every factor belongs to a two-element orbit. Taking one member per orbit gives a symmetric integral projector $e$ such that
$$
                       \iota e\iota^{-1}=1-e .                       \tag{2}
$$
Conversely such a projector gives a paired decomposition. This proves the square assertion.

## 3. Recovering the surface and its binary marking

Work in characteristic different from $2,p$ with the graph coordinates of the cited proof. This includes characteristic zero. Write
$$
 J_0=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 D_0=\operatorname{diag}(1,-1),\quad
 X=\begin{pmatrix}a&-b\\b&a\end{pmatrix},\quad a^2+b^2=d^{-1}.
$$
As before $\eta^2=d$ and $\eta^p=-\eta$ in the finite Cartan algebra. The equation $\eta X x=D_0 x$ for $x\in E[p]^2$ cuts out the graph of
$$
                    \alpha=(a-\eta^{-1})/b,\qquad N\alpha=-1 .
$$
Indeed the first row gives this slope and substitution in the second uses the norm equation. Let $B=E^2/\Gamma_\alpha$ with the principal polarization pulling back to $pI_2$. In the binary identification by its odd quotient, take $\varphi$ to be $J_0$ on $E^2[2]$. This is a symplectic involution, with $e_2(x,\varphi x)=1$ for all $x$.

The integral matrix
$$
                 L(x,y)=(x+J_0y,\ D_0(x-J_0y))
$$
has $L^t L=2I_4$. It carries the two surface graphs into the fourfold graph since $X$ commutes with $J_0$ and $D_0$ anticommutes. It induces $h:B^2\to D_X$ with $h^*\lambda_X=2I$ relative to the product polarization. Its kernel is $\Gamma_\varphi$: modulo two the equations are $x=J_0y$, and the order is right by the degree. Under this presentation $\iota$ acts by $(x,y)\mapsto(-y,x)$, by direct substitution in $L$.

## 4. All permissible binary lifts

If a decomposition exists take (2). In the coordinates of $h$ the endomorphism $T=2e-1$ has integral entries in $\operatorname{End}(B)$, since $2h^{-1}$ is integral. It is symmetric, squares to one and anticommutes with the quarter turn. Thus
$$
                T=\begin{pmatrix}u&v\\v&-u\end{pmatrix},
          \qquad u^\dagger=u,\quad v^\dagger=v,\quad
                       uv=vu,\quad u^2+v^2=1 .
$$
In the same positive real representation as above the integral symmetric elements $u^2,v^2$ have spectrum in $[0,1]$. They are complementary idempotents. On $B_1=u^2 B$ we have $u^2=1,v=0$, and on $B_0=v^2 B$ we have $u=0,v^2=1$.

The relation $h(1+T)=2e h$ shows that $1+T$ maps $B^2[2]$ into $\Gamma_\varphi$. Applied to $(x,0)$ this says $v x=\varphi(1+u)x$ on $B[2]$. Hence $\varphi|_{B_0[2]}=v$, and on $B_1[2]$ we have $1+u=0$. Thus $(1\pm u)/2$ are integral symmetric complementary projections on $B_1$, since divisibility of a homomorphism by two is equivalent to killing the full binary kernel. Write their images as $B_+,B_-$. The symplectic map $\varphi$ preserves $B_1[2]$ by orthogonality. On $B_1^2$ the projector $e$ in the source coordinates is now integral: it selects $B_+$ in the first copy and $B_-$ in the second. It must preserve the gluing graph there by $e h=h(h^{-1}eh)$. This says $\varphi$ interchanges the two indicated binary summands.

Conversely on $B_1^2$ exactly these coordinate projections preserve the graph if the binary summands are interchanged, and so they descend to complementary symmetric projectors exchanged by $\iota$. On $B_0$ the lifted involution $v$ gives the map $(x,y)\mapsto(x+vy,y-vx)$ with kernel the graph on the binary subgroup and pullback twice the product polarization. The quotient is therefore a polarized square on that part as well. This proves the full criterion. If $B$ is indecomposable of dimension two the exchanged nonzero summands cannot occur, leaving precisely the stated test for lifting $\varphi$.
