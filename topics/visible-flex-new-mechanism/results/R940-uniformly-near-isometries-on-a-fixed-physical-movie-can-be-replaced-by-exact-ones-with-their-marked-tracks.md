# Uniformly near isometries on a fixed physical movie can be replaced by exact ones with their marked tracks

**Proved.** Let $Y_t$, $0\le t\le1$, be the images of one fixed family of $C^2$ embeddings of a compact connected closed smooth surface, continuous in $C^2$. Take $X=Y_0$ with its induced metric $g$. Suppose there are continuous registrations
$$
                F_{j,t}:X\longrightarrow Y_t,\qquad F_{j,0}={\rm id}
$$
by homeomorphisms, with intrinsic length distortion in both directions at most $1+\epsilon_j$ and $\epsilon_j\to0$. Then there are **exact** intrinsic isometries
$$
               A_{j,t}:X\longrightarrow Y_t,\qquad A_{j,0}={\rm id},
 \qquad \sup_{t,x}|A_{j,t}(x)-F_{j,t}(x)|\longrightarrow0 .            \tag{1}
$$
Each resulting movie is continuous in $C^2$. This does not require a time modulus common to the registrations, a discrete initial isometry group, analyticity, or an infinitesimal rigidity assumption. The positions in (1) use the actual ambient coordinates. The result applies to near isometries in relative Gram norm after identifying each initial registration with $X$. It also applies after the [weak scalar test](R940-weak-scalar-energy-and-total-area-recover-uniform-metrics-even-from-folded-degree-one-maps.md) has supplied near-isometric registrations on the fixed images.

Thus a strict marked test on a sequence of such registrations passes to exact ones up to an arbitrarily small loss. In particular a fixed positive margin suffices. All geometric tests on the unmarked images are unchanged. For a reference instant in the interior of the interval, apply the result on both halves from that instant. A marked test comparing two times then costs at most twice the uniform error in (1).

We prove the assertion in detail to account for both regularity and the continuous choice in the isometry group. The condition that the images are fixed as a function of time throughout the refinement is important.

## 1. Compactness, and regularity with only two ambient derivatives

Use the given family of embeddings to identify the varying targets topologically. Their metrics on the parameter surface vary continuously and have uniform positive lower and upper bounds. If $t_j\to t$, the registrations $F_{j,t_j}$ have uniformly convergent subsequences by equicontinuity. The limit is an intrinsic distance isometry onto $Y_t$, by uniform comparability of the varying distances and surjectivity. In particular each fiber $\mathcal I_t$ of exact distance isometries from $X$ to $Y_t$ is nonempty. The union of these fibers with the time coordinate attached is compact in the uniform topology by the same argument.

These isometries are $C^2$ with continuity of the second derivatives under uniform convergence and convergence of the times. Here is a direct proof. Use uniform tangent graph charts with bounded second derivatives on the compact family. This is possible by the inverse function theorem in the given parametrizations and compactness, including separation of distant parameter points. On each surface two close points at chord distance $s$ have intrinsic distance between $s$ and $s+Cs^3$, by lifting the segment in tangent projection. Any exact distance isometry $A$ preserves such chords to within $Cs^3$.

Fix $p\in X$. In tangent charts at $p,A(p)$ and on a source disk of radius $r$ let $W$ be the pair of target tangent coordinates of $A$, with $W(0)=0$. For all $u,v$ there,
$$
                   \big||W(u)-W(v)|^2-|u-v|^2\big|\le C r^4 .
$$
The height terms in both squared chords are $O(r^4)$. Polarization with $u=r e_1/2,r e_2/2$ shows that the two scaled images have Gram matrix $I+O(r^2)$, so their polar orthogonal factor $O_r$ gives
$$
                         W(v)=O_r v+O(r^3).
$$
Comparing two successive dyadic radii gives $|O_r-O_{r/2}|\le Cr^2$. Summation gives a derivative at the center, and in ambient coordinates the linear approximation has error at most $Cr^2$ including the target height. This estimate holds uniformly at every center, also in fixed $C^2$ coordinates on the source.

The derivatives are Lipschitz. For points in one fixed source chart at separation $r$, compare their two affine approximations on two pairs of sites separated by $r$ along the coordinate axes within distance $3r$. The uniform quadratic remainders give a derivative difference at most $Cr$. In particular uniform convergence of isometries implies convergence in $C^1$ by compactness of the derivatives. In coordinates the weak second derivatives satisfy
$$
 \partial_{ab} A=
    \sum_c\Gamma^c_{ab}(g)\partial_c A+
       {\rm II}_{Y_t}\big(\partial_a A,\partial_b A\big),             \tag{2}
$$
with vector-valued second form. For the tangential part differentiate the metric identities, using the Lipschitz derivatives. The normal part follows by differentiating tangency to the $C^1$ target normal. Both terms on the right are continuous and converge uniformly for converging times and isometries. Continuous weak second derivatives give classical $C^2$ regularity, for instance by local mollification. This proves the asserted compactness in $C^2$.

## 2. A faithful finite orthogonal representation

Write $G=\mathcal I_0$. First, some uniform neighborhood of the identity contains no nontrivial subgroup. Indeed by Section 1 choose a neighborhood on which the ambient differential of $a-{\rm id}$ on the tangent planes of $X$ has norm below $1/4$. If every power of $a$ belongs to this neighborhood and $a(p)\ne p$, then
$$
  a^{k+1}(p)-a^k(p) = a(p)-p +
       (a^k-{\rm id})(a(p))-(a^k-{\rm id})(p) .
$$
The last two terms together have size at most $|a(p)-p|/2$ by the short-chord estimate, shrinking the neighborhood if necessary. Projecting onto $a(p)-p$ gives a strictly positive common advance for every $k$, impossible by boundedness.

On real $L^2(X)$ with its area measure consider the compact self-adjoint integral operator with kernel $d_X(p,q)$, the intrinsic distance. It commutes with $G$, and its nonzero eigenspaces consist of continuous functions. Taken together they separate points. Indeed if two evaluations agree on all these eigenspaces, the difference of the corresponding kernel rows is orthogonal to each of them. It is also orthogonal to the null space, because the image of any null vector is a continuous function vanishing everywhere. By the compact self-adjoint spectral theorem the two rows agree in $L^2$ and hence everywhere, which implies equality of the two points.

Choose $\eta>0$ such that moving every point by less than $\eta$ in ambient norm places an isometry inside the preceding neighborhood. By compactness of the pairs at separation at least $\eta$, finitely many of the eigenspaces already separate all those pairs. The action on their direct sum is faithful, since its kernel is a subgroup in the neighborhood. For a real orthonormal basis written as a column $v(x)$ we thus have
$$
      v(a x)=\rho(a)v(x),\qquad \rho:G\longrightarrow O(d)
$$
with $\rho$ a continuous injection. Its image $H$ is compact and its inverse on $H$ continuous.

We recall why Euclidean nearest projection $\Pi$ to $H$ is single valued and continuous in a fixed neighborhood. Let $\mathfrak h$ consist of the skew matrices $B$ with $\exp(tB)\in H$ for all real $t$. It is a vector space by the product limit $(\exp(tB/k)\exp(tC/k))^k\to\exp(t(B+C))$. Let $V$ be its orthogonal complement among skew matrices. The product map $(B,C)\mapsto\exp B\exp C$ gives local coordinates on $O(d)$ at the identity by its derivative there. If nonzero $C_j\in V$ approached zero with $\exp C_j\in H$, a subsequential unit direction $C$ would have $\exp(tC)\in H$ for every $t$, by using integer powers with exponents asymptotic to $t/|C_j|$. This contradicts $C\perp\mathfrak h$. Thus in these coordinates $H$ is exactly the slice $C=0$ near identity. Translating gives a compact smooth embedded submanifold, which has a uniform tubular neighborhood by the normal inverse function theorem and compactness. Using the Frobenius norm there,
$$
                         \Pi(M\rho(a))=\Pi(M)\rho(a)                 \tag{3}
$$
because right multiplication is orthogonal and preserves $H$.

## 3. Local exact choices, and recovery of the actual near-isometric tracks

Fix $t_0$ and one isometry $A_0:X\to Y_{t_0}$ in this paragraph. Use the original parametrizations to choose homeomorphisms $U_t:Y_t\to X$ varying continuously with $U_{t_0}=A_0^{-1}$. For any $A\in\mathcal I_t$ put
$$
                    M_t(A)=\int_X v(U_t(A(x)))v(x)^T\,dA_x .
$$
At $t_0$ these matrices lie in $H$. By compactness of the isometries in Section 1, for all $t$ sufficiently near $t_0$ and all exact $A$ they lie in the projection neighborhood. Put $a_t(A)=\rho^{-1}\Pi(M_t(A))$. Changing variables by a domain isometry $a$ gives
$$
 M_t(A\circ a)=M_t(A)\rho(a),\qquad
                  a_t(A\circ a)=a_t(A)a .
$$
Consequently $A\circ a_t(A)^{-1}$ is independent of the exact isometry chosen from the fiber. It varies continuously, since for any converging times one can extract a convergent subsequence of the initially arbitrary isometries and all limits give the same corrected choice. By (2) this continuity holds in $C^2$.

Cover the time interval by these neighborhoods and subdivide into finitely many closed subintervals lying in the neighborhoods. Starting at the identity, multiply the local choices on the right by constant isometries of $X$ to agree at each successive joint. Denote this exact movie by $B_t$.

There is a final step because $B_t$ need not follow a given near-isometric registration. On $X$ put $W_{j,t}=B_t^{-1}\circ F_{j,t}$. These maps approach the **set** $G$ uniformly in $t$ in the uniform topology, by the compactness argument of Section 1. For all large $j$ take
$$
 b_{j,t}=\rho^{-1}\Pi\left(\int_X v(W_{j,t}(x))v(x)^T\,dA_x\right).
$$
This is continuous and equals the identity initially. Moreover $b_{j,t}$ is uniformly close to $W_{j,t}$ on $X$ as $j\to\infty$. Otherwise choose a contradicting sequence of times and extract a subsequence along which the maps converge to a single element $a\in G$. The matrices then converge to $\rho(a)$ and the projected choices also converge to $a$. Now take $A_{j,t}=B_t\circ b_{j,t}$, using $B_t$ itself for any omitted finite prefix. This gives (1).

### Scope for the fixed 142-piece sphere

For the [complete 142-piece motion](R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md), the theorem applies directly to the $C^2$ physical images and the intrinsic metric of a chosen reference pose. If arbitrarily accurate registrations on these very images retained a strict material margin, exact continuous registrations would realize it with arbitrarily small loss. For instance a reference at the middle requires comparing the two transported endpoint labels at the designated time and at time zero. This is a conditional reduction. The existing 106 ppm estimate is a single bound, and does not supply the limiting hypothesis.
