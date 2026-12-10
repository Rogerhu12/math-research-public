# R1735 — The full lower-field Kummer line and integral point norms between primitive layers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-lower-field-kummer-line-and-integral-point-norms-between-different-primitive-layers.md)。以下保留全部证明正文。

# The full lower-field Kummer line and integral point norms between different primitive layers

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, and let $B_a/F$ be an actual cyclic split-conductor ring class quotient of order $p^a$, with one fixed lift of its character and compatible fields $B_t$ of order $p^t$, $B_0=F$. The conductor primes are the split, acyclic primes of the original first split moment, with full order $p^a$ on the supporting primes. The statement concerns finite towers that admit such a lift. The tame conductor and the fields may change with $a$. Suppose the residual direction is minimal, with trace order $h-1<p-3$. Use the initial Kummer line and the primitive norm abelian varieties
$$
              A_j=\ker\big(\operatorname{Res}_{B_j/F}E
                       \longrightarrow\operatorname{Res}_{B_{j-1}/F}E\big),
 \quad \mathcal O_j=\mathbf Z_p[\zeta_{p^j}],\quad z=X-1 ,
$$
where $X$ denotes compatible generators. For each $j$, its actual point module is a free $\mathcal O_j$-line, and its finite usual primary group is killed by $z^2$. We use these input conclusions of the minimal split theorem and its finite-layer propagation. The propagation argument is the one in [the primitive layer theorem](../notes/2026-12-10-the-primitive-layers-and-the-cyclic-integral-mordell-weil-lattice-in-deep-ring-class-fields-of-the-original-curve.md): the trace to the first layer forces an actual point, and the true first three uniformizer Selmer groups agree with the first layer. In the split case here the ramified conductor has zero residual cohomology, so this agreement at the conductors follows at once by the filtration by $E[p]$. All the statements below concern the integral transfers between these different primitive components and the full preceding elliptic field.

Write $M_t=E(B_t)^\wedge_p$ and $S_t=\operatorname{Sel}_p(E/B_t)$. For every $0\le t<a$ there is a canonical free rank-one $k[\operatorname{Gal}(B_t/F)]$-submodule $U_t\subset S_t$, where $k=\mathbf F_p$. It is the whole point Kummer image of one higher primitive component through an identification of its small coefficient module with the **complete** lower elliptic permutation module. Any higher primitive layer in this tower gives the same $U_t$. Knowledge of the character through $B_{t+1}$ suffices. One has the exact adjacent norm formula
$$
    N_{B_{t+1}/B_t}M_{t+1}/pM_t
         = U_t\cap (M_t/pM_t)\quad\hbox{inside }S_t.                  \tag{1}
$$
If $T_t$ denotes the image of $U_t$ in the usual $\Sha(E/B_t)[p]$, it is cyclic over $k[z]/z^{p^t}$. Write $c_{t+1}$ for its length, allowing zero. Over a tower containing two successive links,
$$
 \operatorname{cor}T_t=T_{t-1},\qquad
 \operatorname{res}_{B_{t+1}/B_t}T_t=0,\qquad
              0\le c_{t+1}-c_t\le2\quad(t\ge1).                     \tag{2}
$$
The leading scalar at $t=0$ is exactly the elliptic image of the initial minimal Kummer line. This separates the successive losses that have to be accounted for before a prime-power norm can reach the base.

There is also an explicit integral transfer on individual primitive point coordinates. For $1\le j<b\le a$ let $e_j=\varphi(p^j)$. Generators $Q_j,Q_b$ of the two actual primitive lattices may be chosen so that
$$
       Q_j/z_j^{e_j-2}-Q_b/z_b^{e_j-2}\ \in M_b .                    \tag{3}
$$
Here the two fractions are taken first in the rationalized point spaces, and $z_i$ denotes the restriction of $z$ to the indicated field. In particular for adjacent fields
$$
            z_j^2\mathcal O_j Q_j\ \subset\
                        N_{B_{j+1}/B_j}M_{j+1}.                       \tag{4}
$$
The loss of two uniformizers in (4) is independent of $j$. For a direct jump from $B_b$ to $B_j$, the trace of the first summand of (3) is $p^{\,b-j}Q_j/z_j^{e_j-2}$. This has the additional factor $p^{b-j-1}$ compared with (4).

## Identifying the entire lower field in one primitive coefficient module

Put $m=p^t$. The integral multiplicity lattice of $T_p A_b$ inside the cyclic permutation lattice is $(X^{p^{b-1}}-1)\mathbf Z_p[G_b]$, with annihilator $\Phi_{p^b}(X)$. Modulo $p$ it is $z^{p^{b-1}}k[z]/z^{p^b}$. Over $\mathcal O_b$, the kernel of $z^l$ is described by $z^{-l} T_p A_b/T_p A_b$. For $l\le e_b$ its abstract coefficient module is $k[z]/z^l$, carrying the actual cyclic character by $X=1+z$. For $l=m$, this is exactly $k[G_t]$. Its canonical inclusion as an old tuple into the $B_b$-permutation space repeats the $B_t$-tuple along all lifts; modulo $p$ this multiplies by $z^{p^b-p^t}$. The same inclusion from the primitive coefficient lattice is multiplication by this power times the unit $p/z_b^{e_b}$ in the chosen uniformizer model. Thus the two give the same submodule. All identifications are unchanged as subspaces by multiplication by that unit, or by a different choice of generator of a rank-one point module.

Under this identification the $z^m$-Selmer group of $A_b$ is the entire $S_t$, by Shapiro with its usual local conditions. At good unramified primes away from $p$ both conditions are unramified. At primes over $p$ the splitting fields are unramified, so over the unramified splitting ring the good abelian schemes have the stated models with $E[p]$ on each coordinate. The finite flat conditions agree by descent and give the usual local point images by Lang and smooth lifting. At the split ramified conductor primes the residual inertia and Frobenius conditions are acyclic: Frobenius acts by $-1$ on the original $E[p]$, and this condition remains acyclic on successive extensions with these factors. The same vanishing after exclusion of the fixed small primes holds at the fixed bad places. These arguments apply also to the slightly larger primitive modules of lengths $m+1,m+2$. The study primes satisfy $m+2\le e_b$ for every $b>t$.

The image of $\operatorname{Sel}_{z^{m+2}}(A_b/F)$ in $\operatorname{Sel}_{z^m}(A_b/F)$ under multiplication by $z^2$ is *exactly* the $z^m$-point Kummer image. Indeed the finite quotient is killed by $z^2$ and each point class lifts using its original point at the longer length. The point line is free over $k[z]/z^m$, since the primitive group is free of rank one and there is no rational $p$-torsion. The character action on the two coefficient modules up to $m+2$ only depends on its quotient modulo $p^{t+1}$, as $(1+z)^{p^{t+1}}=1$ there. Their usual local conditions were just identified. The abstract free line is therefore common to every higher primitive layer. Its image in $S_t$ is the desired $U_t$, since the possible changes of multiplicity coordinates are units of $k[z]/z^m$. The line at $t=0$ is the specified initial point line.

## Comparison with genuine adjacently transferred points

Take $b=t+1$. Over $B_b$ the primitive trace kernel has relative generator difference $u=X^{p^t}-1$, which on its primitive coefficient lattice is a unit times $z_b^{p^t}$. It follows from the preceding identifications that a class of $U_t$ is represented by the $u$-Kummer of a primitive point $Q_b$ (possibly a multiple of a generator). Over $B_b$ its image in elliptic $p$-Kummer cohomology, by evaluation on the identity coordinate of the common tuple, is the Kummer of $(p/u)Q_b$; a fixed unit in multiplicity space can equally be applied to the chosen point. If the initial class is the Kummer of $P\in M_t$, the equality in elliptic $p$-cohomology over $B_b$ gives
$$
                         P/p-Q_b/u\in M_b .
$$
This point has norm exactly $P$ in $B_t$. Conversely for an integral $Q\in M_b$, $uQ$ belongs to the actual relative primitive lattice. Its $u$-Kummer in the relative norm kernel is, up to the fixed sign of the diagonal identification, the lower elliptic Kummer of $NQ$. For instance subtract a diagonal $p$-division of $NQ$ from the tuple for $Q$ to obtain a preimage with zero norm. Shapiro over $F$ gives the same square. This proves (1); the adjacent trace always includes $p M_t$.

For consecutive $t$ choose one common higher primitive layer to compute $U_t$ and $U_{t-1}$. In their cyclic permutation modules corestriction is the quotient $k[z]/z^{p^t}\to k[z]/z^{p^{t-1}}$, and restriction is multiplication by the relative trace polynomial $z^{p^t-p^{t-1}}$. These are the same quotient and multiplication in the uniformizer Kummer modules of that one primitive point. Corestriction consequently maps the full $U_t$ onto $U_{t-1}$. Moreover restriction of $U_t$ to $B_{t+1}$ consists entirely of *elliptic point classes* by the split-coordinate realization just used, whether or not its classes were points in $B_t$. Thus the first two assertions of (2) hold on the actual elliptic primary groups.

The full kernel of elliptic corestriction on usual primary groups from $B_t$ to $B_{t-1}$ is covered by $\Sha(A_t/F)[p^\infty]$. In the norm exact sequence every local obstruction to lifting lies in the lower local point group modulo the norm. At the ramified split conductor the entire local $p$-completion is zero by residual acyclicity. At good unramified places the norm is onto by finite-field norm and the formal trace, and the fixed bad places are split or $p$-acyclic. Hence there is a usual primary lift, as asserted. Since the primitive primary group is killed by $z^2$, the kernel of $T_t\to T_{t-1}$ is killed by $z^2$. A cyclic $k[z]$-module admits such a kernel only if its length drops by at most two on passage to that quotient. This proves (2).

Finally compare just the primitive components at levels $j<b$. Their coefficient models agree up to $e_j$, since the character at $b$ reduces to the character at $j$ modulo $p^j$, and $z^{p^j}$ vanishes in the truncation. Put $l=e_j-2$. The images from length $l+2$ identify the actual point Kummer lines at length $l$; choose integral generators with matching classes. On inclusion in the full $B_b$-tuple the factor on the $j$-side from repetition is $z^{p^b-p^j}$, which sends its $z^{p^j-l}$-slot to the same $z^{p^b-l}$-slot as the $b$-component. Units from $p/z_i^{e_i}$ are again absorbed by choosing generators. Evaluation on the common identity coordinate proves equality of elliptic Kummers of $(p/z_j^l)Q_j$ and $(p/z_b^l)Q_b$. Their difference is divisible by $p$ in $M_b$, giving (3). Its trace in the adjacent case is $pQ_j/z_j^{e_j-2}$, of order two in the $j$-th uniformizer. Trace commutes with all coefficient endomorphisms, so it contains the full ideal in (4). This calculation retains the whole lower permutation lattice, and does not assert that the primitive norm images from independent auxiliary directions coincide.
