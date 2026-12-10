# All principal characters of the original theta pair in one fixed tame CM space

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $p$ be a sufficiently large good inert prime. Write $\mathcal H=H^0(E_1,\mathcal O(90[O]))$. Fix two old sections $R,S\in\mathcal H$ over a number field containing their rigidified values. The original tests are $C,B$, where $C$ is the section for the arithmetic curve $E_{225}$ and $B$ is its unit frame. We use the signed pullback action $\rho$ of the old quaternion group $S_0$ at level $180$. For each rational unit residue $c$ define
$$
 w_c(Q)=D\,\operatorname{ev}_{(O,O)}
        \rho((Q/c)^{-1})(R\otimes S)
           \quad (Q/c\bmod180\in S_0).
$$
Extend this by zero on other residue classes. Choose a fixed integer $D>0$ clearing the finite old table; it may be shared between a fixed finite list of tests. In particular $w_c(Q)=0$ unless $NQ=c^2\bmod180$, for the quaternion norm $NQ=N_K\alpha+N_K\beta$. All tests and computations use the old line with its fixed rigidification.

We lift the entire marked group-ring row to fixed tame weight two. This gives all its principal character values, its constant and its first derivative, in the same 108 binary coordinates. In this argument the $p$-adic weight of the modular forms stays two throughout the principal-character family.

## All wild weights and the exact imprimitive correction

Choose the Teichmüller base point of norm $-1$ and $g_p=(1+p\delta)/(1-p\delta)$. For a primitive $p$-adic kernel of level $p^L$ write $j_L$ for its index in $\mathbf Z/p^{L-1}$ after division by the Teichmüller factors. In particular $j_1=0$. Take any function $f$ on these indices, with values in a finite free coefficient algebra. Set
$$
\begin{split}
 M^f_{L,c}(n)&=\sum_{\substack{NQ=p^L n\\Q\ {\rm primitive\ at}\ p}}
                                       w_c(Q) f(j_L(Q)),\\
 E^f_{L,c}(n)&=\frac1{12}\sum_{NA=n}
           \sum_{\substack{NQ_0=p^L\\Q_0\ {\rm primitive\ at}\ p}}
                                       w_c(AQ_0) f(j_L(Q_0)).
\end{split}                                                        \tag{1}
$$
Both constant coefficients vanish by the old norm condition. For $L\ge2$ define $\operatorname{Tr}f$ by summing over the $p$ lifts of each wild index at level $L-1$. With $V$ denoting $q\mapsto q^p$,
$$
                  M^f_{L,c}=E^f_{L,c}
                         -V E^{\operatorname{Tr}f}_{L-1,c/p}.       \tag{2}
$$

Indeed every primitive right kernel has twelve norm-$p^L$ integral representatives. An imprimitive product $AQ_0=pQ'$ contributes if its right kernel reduces at level $p^{L-1}$ to a line killed by $Q'$. Conversely, for every such line and every lift of it, $AQ_0=pQ'$ is possible: the required left matrix $pQ'Q_0^\dagger/p^L$ is integral, since both columns of $Q_0^\dagger$ belong to that kernel. The norm forces $p\mid n$ whenever this happens. Each line at the lower level has precisely $p$ lifts, all sharing its tame coordinate; their wild labels sum with weight $\operatorname{Tr}f$. The several left factorizations of $Q'$ are all included in $E_{L-1}$, even if $Q'$ has both coordinates divisible by an arbitrarily large power of $p$. Thus counting these products gives exactly the second term in (2), since $w_c(pQ')=w_{c/p}(Q')$. This also covers $L=2$ and retains the tame multiplicity $p+1$ over the one wild label at level one. The primitive product has exactly its own right kernel and supplies the first line of (1).

The full inert spherical calculation in [the characteristic-zero CM descent](2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md) tests the whole functional $\operatorname{ev}_{(O,O)}$ on the tensor section space. At an inert auxiliary prime it changes only the left factor $A$ in (1); every $Q_0$ and its value $f(j_L(Q_0))$ stay fixed. The same Sturm argument, square-valuation argument and CM self-twist criterion there therefore apply to every coordinate of $E^f_L$, including the study-prime Hecke relation. These forms belong to the fixed space of $K$-CM weight-two systems in $M_2(\Gamma_1(3\cdot180^2))$, with fixed old multiplicities and index permutations $(\sigma_u H)_c=H_{uc}$. They satisfy $\sigma_p U_p^2 E^f_L=-pE^f_L$. For odd $L$, all allowed indices have $\chi_K(n)=-1$ and $(n,30)=1$. All CM systems vanish there and every nonidentity tame degeneracy has zero coefficients there. Consequently,
$$
              E^f_{2h-1}=0,\qquad M^f_{2h}=E^f_{2h}
                        \qquad(h\ge1).                             \tag{3}
$$
This argument uses no restriction on the parities or orders of the chosen character weights.

## Signed division of the entire modular form

Use $f_L(j)=\tau^j$ where $\tau$ has order $p^{L-1}$ and put
$$
          H_{h,c}=(-1)^hM^{f_{2h}}_{2h,p^hc}.
$$
In the natural projection to level $p^{2h-1}$ one has $H_{h+1}=pH_h$. Indeed, after that projection the weights at level $2h+2$ are the pullbacks of the weights at level $2h$. Extraction of their Fourier coefficients from the primitive sums gives $\sigma_p U_p^2$ of the preceding unsigned form with shifted index. Equation (3) and the study-prime Hecke relation then give the assertion, including the sign.

For a character of order $p^{2i}$ with $1\le i<h$ the whole $H_h$ specializes to zero. At depth $L=2i+1$ its weight is primitive and $\operatorname{Tr}f=0$; both (2) and (3) give $M^f_{2i+1}=0$. At every greater depth the form for the pulled-back character follows by extracting further $p$-divisible Fourier indices of this zero primitive sum. We may therefore divide integrally at all Fourier indices by
$$
 P_h(Y)=\prod_{i=1}^{h-1}\Phi_{p^{2i}}(1+Y),\qquad Y=\tau-1.
$$
Representatives change by multiples of $P_h\Psi_h$ with $\Psi_h=Y\prod_{i=1}^h\Phi_{p^{2i-1}}(1+Y)$. Monic division gives a unique quotient modulo $\Psi_h$. Since projection sends $P_{h+1}$ to $p P_h$ modulo $P_h\Psi_h$, the quotients form a compatible system. The $\Psi_h$ tend to zero in the maximal-ideal topology. Closedness of their principal ideals shows that the limit $\mathscr L_p^{R,S}(Y)$ is an integral power series of fixed tame CM forms. For precision about its coefficient lattice, division by the monic polynomial is a finite integral linear combination of the modular forms in the individual group coordinates of $H_h$. Each of these belongs to the fixed lattice of forms integral in their complete expansions. This lattice, a finite module over the valuation ring, is complete. A finite extension of the coefficient field accommodates the chosen old tests.

Use $\mathcal N=\ker(N:(\mathcal O_K/180)^\times\to(\mathbf Z/180)^\times)$. There is an integral array $\mathscr D_p^{R,S}(a;Y)$ supported on $\mathcal N$ with
$$
 (\mathscr L_p^{R,S})_c(q;Y)=\frac{\chi_K(c)}6
   \sum_{(\alpha,30)=1}\alpha\,
       \mathscr D_p^{R,S}(\alpha/c;Y)q^{N_K\alpha},
 \qquad \mathscr D_p^{R,S}(ea;Y)=e^{-1}\mathscr D_p^{R,S}(a;Y)
                                  \quad(e\in\mu_6).                \tag{4}
$$
Indeed this holds for every finite group coefficient by the binary expansion in the CM descent. To recover each of the 108 coordinates modulo $\mu_6$, use the two fixed degree-one prime generators $\lambda_i\equiv a\bmod180$ there. The determinant of the rows $(\lambda_i,\bar\lambda_i)$ is a fixed nonzero algebraic number. Excluding its finitely many prime divisors for the finite list of coordinates makes all inverse maps integral. Thus extraction commutes with the full signed division. This also proves uniqueness in (4).

For $c=1$ the $q^1$ coefficient of (4) is $\mathscr D_p^{R,S}(1;Y)$. At finite even depth the twelve norm-$p^{2h}$ representatives per marked kernel and the exact graph sign give
$$
            [q^1]H_{h,1}=12D\, b_h^{R,S},\qquad
            \mathscr D_p^{R,S}(1;Y)=12D\,a^{R,S}(Y),               \tag{5}
$$
where $b_h,a$ are the actual rows and signed quotients of [the all-depth graph evaluation](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). In particular $a^{B,B}(0)=p+1$, and
$$
 a^{C,B}(Y)=F((1+Y)^{-1}-1)\,a^{B,B}(Y),\qquad
 a^{C,C}(Y)=F(Y)F((1+Y)^{-1}-1)\,a^{B,B}(Y).                      \tag{6}
$$
These are identities at the marked coordinate $a=1$ and include the original first derivative. With a new reference section the corresponding signed rows in (5) change according to their actual components on the primitive eigenlines. Equations (4)–(6) do not require identifying the unit frame with the Yang toric vector of any particular rank-zero curve.
