# Any one sufficiently high sibling layer supplies the entire local input for all the other high layers

Use [the infinite tower](R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target.md) for one fixed $r=17$ or $19$, a sufficiently large actual exceptional prime $p$ of $E$, and $A=X_0(r)$. Use the actual points $y_H$ and the **undivided** centered points $B_H$ at the cyclic subgroups of order $r^j$. Fix a place above $p$. The local field
$$
                   K=\mathbf Q_{p^2}(p^{1/12})
$$
contains the projective tower locally as in [the finite layer selection](R2119-only-finitely-many-original-sibling-layers-are-needed-to-split-any-prescribed-finite-set-in-the-entire-remaining-class-tower.md). In the $p$-adic completion $\mathcal A$ of $A(K)$ set
$$
     N=\sum_{j\ge1}\sum_{H\in\mathcal H_j}\mathbf Z_p y_H,\qquad
     N_j=\sum_{H\in\mathcal H_j}\mathbf Z_p B_H.
$$

**Theorem.** There exists $j_0$ such that
$$
                          N_j=N\qquad(j\ge j_0).                   \tag{1}
$$
In particular one may use **any single** $b\ge j_0$ and take
$$
          W=L_u(E[a],A[p^n],p^{-n}B_H:H\in\mathcal H_b),
             \qquad u\ge b,\ n,a\ge1 .
$$
Enlarging $j_0$ if necessary, there are simultaneous equivariant quotients
$$
    \mathrm{Cl}(W)/\langle[\mathfrak q]:\mathfrak q\mid
                                  p\operatorname{den}J\rangle
           \ \twoheadrightarrow\
          \bigoplus_{\substack{j_0\le j\le u\\j\ne b}}
                 A[p^n]\otimes_{\mathbf Z_p}\Gamma_j^\vee .         \tag{2}
$$
The choice of $b$ does not depend on $u,n,a$. No other division inputs are used. In particular the number of independent cyclic factors of order $p^n$ on this quotient, for $u\ge b$, is $2((r+1)r^{u-1}-(r+1)r^{j_0-2}-d_b)$ with $j_0\ge2$ and $d_b=(r^2-1)r^{b-2}$. The proof of (1) permits $j_0$ to depend on the local marked curve. It uses congruences at one finite precision chosen inside its actual local module.

## 1. Passing to a sufficiently accurate finite graph

The module $\mathcal A$ is finitely generated over $\mathbf Z_p$. Its submodule $N$ is closed and $pN$ is open in $N$ for the induced topology, for example by elementary divisors. Consequently one can choose a finite precision $d$ such that the image of the formal subgroup of depth at least $d$ in the maximal-ideal normalization meets $N$ only in $pN$. Indeed these images form a neighborhood basis of zero by the formal logarithm. We require the intersection condition, as $N$ need not be saturated in $\mathcal A$.

Repeat the directed graph construction of [the high-level primitivity theorem, §2](R2119-no-division-loss-at-any-sufficiently-high-auxiliary-level-on-the-same-fixed-elliptic-target.md), now over $\mathcal O_K/\mathfrak m^d$. This section of the construction only uses the uniqueness of lifting prime-to-$p$ subgroup schemes, the scalar special Frobenius, and the projective three-marking. There is no divided-power requirement on the precision. Take the component containing the original vertex. Every directed edge $e$ gives a point of $X_0(r)$ over the truncated ring. Furthermore every edge occurs at the end of a nonbacktracking path from the original vertex, by strong connectivity of the edge transition graph. Thus it is represented by some actual $y_H$.

Label $e$ by the class $v(e)$ of that $y_H$ in $N/pN$. Two representatives have the same reduction over the truncated ring, hence the same class by the choice of $d$. Two identities hold:
$$
       v(\bar e)=\varepsilon v(e)\quad(\varepsilon\in\{1,-1\}),
                 \qquad \sum_{e\ {\rm out\ of}\ x}v(e)=0 .        \tag{3}
$$
Here $\bar e$ is the reverse edge. Indeed the Atkin–Lehner involution of $X_0(r)$ is a translation by a rational cusp followed by an origin-preserving involutive group automorphism, hence by $+1$ or $-1$. The translating cusp is fixed torsion of order prime to $p$. For the sum, take an actual lift of the source reached along a path. The sum of all the $r+1$ line points is a fixed torsion point by the fiber of the $j$-map and Manin–Drinfeld. This holds also at the initial vertex. Both arguments may be read in $\mathcal A$ and then modulo $pN$: an edge returning immediately to the preceding vertex still gives a point in $N$ in the completion by the involution identity. Its equality with the label of any nonbacktracking realization follows again by the precision choice.

## 2. A single length recovers every label

For all large $j$, the vertices accessible at length $j-1$ by nonbacktracking paths include every vertex in the appropriate parity class, **with every prescribed incoming edge**. If the period is one all vertices occur. This follows from the period theorem on the finite directed edge graph proved in the cited §2. Take a common threshold over its finitely many states.

At such a vertex take any two different outgoing edges $e,f$. Prescribe an incoming edge reversing to neither of them. The two outgoing choices now give siblings on actual paths of length $j$, so
$$
            r\big(v(e)-v(f)\big)\in (N_j+pN)/pN
$$
by the definition of the centered points. As $p\nmid r(r+1)$, the sum identity of (3) gives **each** outgoing label in this same space. In the period-two case every edge from the other parity is the reverse of one already obtained, so the first identity of (3) supplies all its labels too. Thus $N_j+pN=N$ since the edge labels span. Nakayama proves (1).

## 3. Global consequence of the local equality

Choose $j_0$ large enough for (1) and for the absence of all division losses in the high-level primitivity theorem. For any $u\ge b$ all the points in (2) are locally spanned in the completed group by those on level $b$. This holds in the completion of $L_u$ itself by trace, since its local field is a subfield of $K$ of index prime to $p$. It holds at all places over $p$ by the permutation law of the entire selected layer. Hence all required divisions of depth $n$ split locally after adjoining the indicated level-$b$ divisions and torsion. At the true poles the undivided points are already locally divisible to every depth by their prime-to-$p$ cuspidal reductions. All other finite places give unramified division as in §4 of the infinite tower theorem.

Over $L_u(E[a],A[p^n])$ the full product of primitive translations at all the high layers survives by §3 of that theorem. They are the actual undivided translations by high-level primitivity. Adjoining the level-$b$ divisions removes precisely that independent summand among the tested layers. Ordinary reciprocity proves (2) with the asserted rank by summing the sibling ranks. For fixed $b$ the maps commute with ideal norm and with projection and torsion reduction as in the infinite tower theorem.
