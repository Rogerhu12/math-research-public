# An explicit logarithmic layer and at most nineteen original combinations for every depth

Use [the exact local span theorem](R2119-the-exact-local-span-of-one-high-layer-including-ramified-directions-and-anomalous-residue.md) for $r=17,19$ and a sufficiently large original exceptional prime $p$. Its equality, including the anomalous residue assertion, holds at every $u$ with
$$
 m=u-1\ge m_0=\left\lceil 4\log_r p+
                   2\log_r(2+\log_r p)+8\right\rceil .              \tag{1}
$$
In particular the undivided marks at each such layer are primitive, since their simultaneous local span contains the full unramified part. Thus we may take $b=u_0=m_0+1$ in [the simultaneous compression theorem](R2119-a-small-subset-of-one-original-layer-gives-a-base-of-controlled-degree-and-full-depth-on-every-remaining-direction.md), where
$$
 D_b\ll_r p^{12}(\log p)^6,\qquad
 d_b=(r^2-1)r^{b-2}\asymp_r p^4(\log p)^2 .
$$
At most **nineteen** integer combinations of the original points suffice there, or at most **nine** when the fixed target is supersingular at $p$ by [the local inertia theorem](R2119-exact-local-inertia-and-fewer-global-division-inputs-at-a-supersingular-fixed-target.md). Both conclusions are uniform for all $n$. Already at $u=b$, $a=1$, this gives an ordinary class group quotient after removal of the primes above $p$ and all true poles, with $\gg_r p^4(\log p)^2$ cyclic factors of order $p^n$ over a field of degree $O_r(p^{12+42n}(\log p)^6)$. For a supersingular target replace $42n$ by $22n$. Here we used $\log_p D_b<13$ for large $p$.

## 1. Extra frames and their Hecke graph

Take $k=\mathbf F_{p^2}$ and the initial supersingular special curve $C_*$ over $k$ with Frobenius $-p$. Write $B=\operatorname{End}^0(C_*)$ and $\mathcal O=\operatorname{End}(C_*)$. Take $U\subset\widehat{\mathcal O}^\times$ maximal except at $\ell=3,p$ where
$$
             U_\ell=\mathbf Z_\ell^\times(1+\ell\mathcal O_\ell).
$$
Use the finite graph on $B^\times\backslash\widehat B^\times/U$ with unnormalized $r$-th Hecke adjacency, using the $r+1$ right cosets of $\operatorname{diag}(r,1)$ in its local double coset. Central ideles act trivially since rational scalars and finite central units are absorbed. Thus the reverse correspondence is the same.

By [Deuring's ideal correspondence in Voight, *Quaternion Algebras*, Chapter 42](https://jvoight.github.io/quat-book.pdf), after forgetting the two frames a vertex is a geometric supersingular curve $C$ taken in its scalar-Frobenius model. The right ideal lattice $\operatorname{Hom}(C_*,C)$ after rational identification is locally free of rank one over $\mathcal O$. Retaining local generators at three and $p$ modulo the indicated right units gives the displayed double cosets: local generators of a right ideal are its adelic representatives, and left equivalence changes the identification. These generators identify the corresponding Tate or Dieudonné modules since an $r$-power isogeny identifies them locally at $3,p$. Existence of such an isogeny of either parity follows by the norm and approximation argument of §3 of the exact span theorem. Postcomposition by an $r$-isogeny transports both generators. Indeed the $r$-neighbors are index-$r$ neighbors on the rank-two Tate lattice up to homothety, corresponding to the $r+1$ kernels there, with every other local lattice unchanged.

The projective three-frame kills all stabilizers modulo signs, so the vertex weights are constant and adjacency is symmetric. There are $24$ three-frames before dividing by special automorphisms. The local quaternion order modulo $p$ has $(p^2-1)p^2$ units, giving $p^2(p+1)$ choices of the other frame. By the supersingular mass formula the number of vertices is
$$
                  N=24\frac{p-1}{12}p^2(p+1)=2p^2(p^2-1).
$$
The frame at $p$ determines the transport of the Hodge line $(X,1)$ over $R=W(k)[[w]]/(p^2,pw,w^3)$ in §2 of the exact span theorem. Indeed $X$ lies in the maximal ideal, $pX=0$, and the transform
$$
                  (aX+p b^\sigma)/(bX+a^\sigma)
$$
only depends on $a,b$ modulo $p$ and is unchanged by scalar units. Consequently the frame records both required jets. Start with identity frames at $C_*$. Any counted path lifts successively to the universal deformation disc by unique lifting of prime-to-$p$ lines, and the recorded transform gives its endpoint deformation over $R$.

Every eigenvalue other than $\pm(r+1)$ has absolute value at most $2\sqrt r$. Indeed use the global [Jacquet–Langlands correspondence, *Automorphic Forms on GL(2)*, Quaternion Algebras](https://link.springer.com/book/10.1007/BFb0058988) and the weight-two Ramanujan bound. The double coset functions are trivial at the compact archimedean factor modulo center with trivial central character. One-dimensional constituents are norm characters of order at most two by that central character, giving $\pm(r+1)$. Every other constituent transfers to a cuspidal representation on $\mathrm{GL}_2$ of weight two, unchanged at the split place $r$. There $U_r$ is maximal so the operator is spherical, the unnormalized sum over $r+1$ cosets with eigenvalue $\sqrt r$ times the sum of the unitary Satake parameters, the ordinary weight-two $a_r$. This is bounded by $2\sqrt r$ by Eichler–Shimura and Weil, also a case of Deligne's bound. The conditions at three and $p$ merely select local vectors. In particular we use transfer of representations and need no Eichler-order restriction on $U_p$. The bound passes to every component.

## 2. Access to endpoints

In the initial component of size $N'\le N$, call a vertex eligible for length $m$ if in the correct parity when bipartite, with all eligible otherwise. The adjacency matrices $P_j$ counting walks without immediate reversal satisfy
$$
        P_0=1,\quad P_1=A,\quad P_2=A^2-(r+1),\quad
               P_j=AP_{j-1}-rP_{j-2}\quad(j\ge3),
$$
where $A$ here denotes adjacency, and constants denote multiples of the identity. These follow by removing immediate reversals, including for multiple edges. At eigenvalue $2\sqrt r\cos\theta$ the $P_m$ eigenvalue is $r^{m/2}(U_m(\cos\theta)-r^{-1}U_{m-2}(\cos\theta))$ by the second-kind Chebyshev recurrence. Thus the row from the initial vertex at $m\ge2$ equals $c(r+1)r^{m-1}/N'$ on eligible vertices, zero elsewhere, up to an error vector of Euclidean norm at most $2(m+1)r^{m/2}$. Here $c=2$ if bipartite and $1$ otherwise, by the constant and possible parity eigenvectors of the connected regular graph.

At each eligible endpoint prescribe any two forbidden final reverse lines. Usable arrivals are bounded below by the entry at length $m$ minus the entries at length $m-1$ on the two corresponding neighbors. Each neighbor-selection map repeats an index at most $r+1$ times. The resulting error vector therefore has Euclidean norm at most
$$
         2(m+1)r^{m/2}(1+2\sqrt{(r+1)/r})<7(m+1)r^{m/2}.
$$
The main term is $(1-2/r)c(r+1)r^{m-1}/N'\ge0.9r^m/N'$. The number of eligible vertices failing this arrival requirement is at most
$$
           61(m+1)^2(N')^2/r^m\le244(m+1)^2p^8/r^m<p^4/1000 .      \tag{2}
$$
Indeed at the least $m$, writing $x=\log_r p$, one has $m+1\le7(x+2)$ and $r^m\ge r^8p^4(x+2)^2$, and the bound decreases thereafter.

## 3. Recovering the jets and the residue

At every special geometric curve there is an eligible frame: reach it by a walk of the desired parity as in the exact span theorem. Vary the reached frame by all norm-one local units at $p$ fixing the three-frame. These changes are reachable by even walks by norm-one strong approximation with identity imposed modulo three, as in [the high-layer calculation, §3](R2119-no-division-loss-at-any-sufficiently-high-auxiliary-level-on-the-same-fixed-elliptic-target.md). There are $(p+1)p^2/2$ distinct resulting vertices. Indeed $a\bmod p$ runs over the norm-one group of $k^\times$ and $b\bmod p$ is arbitrary, with simultaneous signs identified. No additional automorphism fixes the projective three-frame.

There are at least $(p-1)/12$ geometric curves. In each chosen orbit prescribe as forbidden reverse lines a pair whose difference has unit derivative, fixed throughout that orbit. By (2) some orbit has more than half its frames accessible. The reference Hodge linear coefficient is nonzero since transport is prime to $p$. On the orbit the output linear coefficient is multiplied by $a^2$. More than half the frames give at least three distinct such multipliers for large $p$. They span $k$ over $\mathbf F_p$ since a line contains at most two elements of norm one.

For one $a$ up to sign more than $p$ distinct $b$ are available. Relative to one of them the transforms have diagonal one modulo $p$ and distinct lower entries modulo $p$ after choosing signs. Their lower-entry differences span $k$ over $\mathbf F_p$. By §2 of the exact span proof this gives both the full quadratic-coefficient variation and the full unramified formal constant variation, the multipliers being nonzero scalars times those differences and their Frobenius respectively. In using these constant variations apply the inertia average, and for the nonconstant variations remove that average, as there. This proves the required span on the formal part at this single length.

If the residue group has $p$-torsion, at least
$$
                   (p-1)/12-(p+2)/(r+1)\ge p/50
$$
geometric sources admit an outgoing difference nonzero modulo $pA(k)$, for large $p$. Indeed at any remaining source all values are in $pA(k)$ by the fiber sum. There are at least $(r+1)(p-1)/12$ distinct supersingular values, $|pA(k)|=p+2$, and each successful source contributes at most $r+1$ other values. Prescribe a successful pair as the two forbidden reverse lines on each such orbit. Apply (2) anew. There are at least $(p/50)(p+1)p^2/2$ eligible vertices in those orbits, so some usable arrival gives the residual generator. Inertia averaging preserves its class. Thus the full local span is attained at every stated length.
