# Sharp relative norms and every invariant Selmer height in the noncyclic projective tower

Let $(E,p)$ be a sufficiently large actual non-CM exceptional pair with noncyclic second local projective level as in [the full ramification filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md). Write $F_i$ for the original compatible projective completions at $p$. Use **any** admissible receiver $t$, the actual completed localized points $B(F)$, rational torsion line $C$, and free complement $B^2$ in $B(\mathbf Q_p)$ from §4 of [the rational norm theorem](R2119-the-exact-norm-ideal-of-the-receiving-formal-group-along-the-good-projective-tower.md). The rational point group and this complement depend on the receiver alone.

**Theorem.** The exact rational images are
$$
                  N_{F_m/\mathbf Q_p} B(F_m)=p^{m-2} B^2
                                                  \qquad(m\ge2).            \tag{1}
$$
At each $i\ge1$, the least $d$ such that the relative norm from $F_{i+d}$ lands in $p^l B(F_i)$ is $l+1$ for every $l\ge1$. There is a precise description of the image at all distances below.

Consequently for every $t$ with infinite-order projective Frobenius, the full conclusions (1)–(2) and the assertion on $\mathscr L$ of [the exact invariant theorem](R2119-every-selmer-height-at-each-sufficiently-high-good-projective-level.md) hold in this noncyclic case with
$$
                                  a(m)=m-2
$$
in place of $\lfloor m/2\rfloor-1$. In particular the rational divisible line of order $p^l$ first meets the full local Kummer condition on that whole subgroup at $m=l+2$. This follows from (1) since the only use of the good-twist hypothesis in the exact invariant proof is the rational norm image at $p$.

## 1. The image at arbitrary distance

Make the fixed prime-to-$p$ Galois enlargement $L_i/F_i$ of §4 of [the uniform bound](R2119-a-uniform-relative-height-for-divisibility-of-all-local-norms.md). Write
$$
       n=p+1,\quad s_i=p^{3(i-1)},\quad e_i=ns_i,\quad
       j\in\{n/3-1,n/2-1,2n/3-1\},\quad J=j+(n-j)p^2,
$$
where $j$ is the transverse jump. Set
$$
                  c_1=j,\qquad c_{i+1}=p^3 c_i+J,\qquad
                  \delta=p^3-1-J>0.
$$
The first relative lower break out of $L_i$ is $c_i$ and the relative different exponent upstairs is $e_{i+1}+\delta$ by the cited calculation. We have $j s_i\le c_i<(j+1)s_i$. Write $B_i=B(L_i)$ and use superscripts $B_i^a$ for formal parameter depth at least $a$ in integer normalization over $L_i$. These are all formal points, with torsion precisely $C$ as in §1 of the rational norm theorem. Let $k$ be the common residue field.

For $i,d\ge1$ abbreviate $s=s_i$, $h=i+d-1$, $b=p^{3d-1}$, $q=p^{d+1}$. Define
$$
 \begin{split}
      T_{i,d}(a)&=2s+c_i+1+\left\lfloor\frac{a-c_h-1}{b}\right\rfloor,\\
      A&=\left\lfloor\frac{b c_i-c_h}{bq-1}\right\rfloor,\qquad
      R=T_{i,d}(A+1),\\
      P(a)&=\min(pq a,\ 2s+q a).
 \end{split}                                                               \tag{2}
$$
In particular $A\ge0$ and $A=0$ at $i=1$ for every $d$.

The norm has a unique division
$$
                N_{L_{i+d}/L_i}=p^{d-1}\Phi_{i,d},\qquad
                \Phi_{i,d}:B_{i+d}\longrightarrow pB_i+B_i^{3s}.           \tag{3}
$$
The image of $\Phi_{i,d}$ contains $B_i^R$. Below $R$ its only nonzero grades are the full copies of $k$ in depths $P(a)$ for $1\le a\le A$. To specify the subgroup itself modulo $B_i^R$, take the images of points with parameters $\beta\pi^a$ for those $a$, a uniformizer $\pi$ of $L_{i+d}$ and lifts $\beta$ of a basis of $k$ over $\mathbf F_p$. In particular, writing $f=[k:\mathbf F_p]$,
$$
             [B_i:N_{L_{i+d}/L_i}B_{i+d}]
              =p^{(d-1)[L_i:\mathbf Q_p]+f(R-1-A)}.                        \tag{4}
$$
The image on the original fields is obtained by prime-to-$p$ invariants, with the grade rule in §6.

## 2. Splitting one layer at the last ramification group

In the step out of $L_i$ put $K=L_i$, $L=L_{i+1}$, and $M=L^{\rm axis}$, the fixed field of the last order-$p$ ramification group. Write $c=c_i$. Thus $M/K$ is elementary abelian of degree $p^2$ with single break $c$ and $L/M$ is cyclic of degree $p$ with break
$$
                              u=c+(n-j)p^2s.
$$
In particular $e(M)=nS$, $S=p^2s$. In all these fields use a coordinate over the good-model field $\mathbf Q_p(\varpi)$, $\varpi^n=p$. As in §2 of the uniform bound take
$$
             [p](X)=\sum b_k X^k,\quad
             V(X)=\sum b_{pk}X^k=f_0(X^p)+\varpi^2 g(X),\quad
             f_0(X)=\sum b_{p^2k}X^k ,
$$
where $f_0,g$ are integral with unit linear terms. Write $\mathcal N$ for formal norms and $\nu$ for ordinary field norms in this calculation.

Let $x$ have depth $a$ in $L$ and set $z=\nu_{L/M} x$ on parameters, of depth $a$ in $M$. Write
$$
                        \mathcal N_{L/M}x=f_0(z^p)\oplus e .
$$
The formal error $e$ has depth at least $\min(2S+a,\,nS/5)$ in $M$, with depth exactly $2S+a$ for $1\le a\le D$, where
$$
                          D=\lfloor 2S/(p-1)\rfloor .
$$
In that range its map on the leading residue at $a$ is bijective. Indeed the norm differs from $V(z)$ in ordinary depth at least
$$
                  \min\left(nS+a,\
                     \left\lfloor\frac{(p-1)(u+1)+a}{p}\right\rfloor\right)
                                                                            \tag{5}
$$
by the monomial orbit argument of (7) of the uniform bound. The first term allows for fixed coefficients modulo $p$ and the second bounds all nonfixed traces, with $ra$ replacing $a$ there for total degree $r$. The displayed minimum exceeds $nS/5$ by the range of $j$. Thus the leading error is $\varpi^2 g(z)$, whose residue map is bijective since the ordinary norm takes a leading coefficient to a unit times its $p$-th power. Formal subtraction preserves the leading error.

This first norm also fills all points of $M$ of depth at least $2S+D+1$. To see this set $a_0=u-\lfloor 2pS/(p-1)\rfloor$. For $D+1\le a\le a_0-1$ the Hasse term in $V(z)$ gives all residues in depths $2S+a$, since $pa>2S+a$ and (5) is strictly greater than $2S+a$. Here $2pS$ has remainder two modulo $p-1$. The next output depth $2S+a_0$ and every subsequent one $2S+a_0+r$ for $r\ge0$ are filled by the linear trace at input depth $a_0+2+pr$. Indeed the trace ideal formula in (5) at that input gives exactly this output depth, increasing by one at the next input. Higher-degree nonfixed terms have greater depth by (5), as do both parts of $V(z)$ and the error from fixed coefficients. Successive approximation proves the assertion.

## 3. A stronger congruence on the lower part of the step

The second norm on the main term has the congruence
$$
     \mathcal N_{M/K}\big(f_0(z^p)\big)\equiv
           [p]Y_i(x)\pmod{p},\qquad
           Y_i(x)=f_0\big(\nu_{M/K}(f_0(z^p))\big)                         \tag{6}
$$
in the ordinary coordinate. The depth of $Y_i(x)$ is exactly $pa$ in $K$, and the map on leading residues is bijective. The congruence here uses the ideal generated by $p$, of depth $e_i$.

Indeed the fixed monomials in the formal sum of $p^2$ conjugates give the right-hand side modulo $p$ by (6)–(7) of the uniform bound: the coefficient-extraction series for $[p^2]$ is $V\circ V^{(p)}=[p]\circ f_0$ modulo $p$, with the superscript powering coefficients only. For a nonfixed orbit let $M'/K$ be the nontrivial subextension fixed by the stabilizer of the monomial. Its value before trace is a sum modulo $p$ of coefficients in $K$ times $p$-th powers of integers of $M'$. In detail expand the factors $f_0((\sigma z)^p)$, grouping expansion terms under the stabilizer. Inside each orbit the coefficient is constant and the sum of $p$-th powers equals the $p$-th power of the sum modulo $p$. The sum before powering is stabilizer-fixed. All expansions converge. By the single break $c$ every nontrivial subextension has trace of integers of absolute valuation at least $1/5$, using its degree-$p$ subfield and the inverse different as in §4 of the uniform bound. Thus the trace of each such $p$-th power vanishes modulo $p$, as required.

Put $H_i=3s_i+c_i<e_i$ and abbreviate $T_{i,1}(a)$ by $T(a)$. From (6) and §2 we have a formal equality
$$
              \mathcal N_{L/K}x=[p]Y_i(x)\oplus E_i(x),\qquad
              \operatorname{ord}_i E_i(x)\ge\min(H_i,T(a)).                \tag{7}
$$
Indeed the error $e$ is in the logarithm range. Its log norm has the ordinary trace bound
$$
           \left\lfloor\frac{(p^2-1)(c+1)+2S+a}{p^2}\right\rfloor=T(a)
$$
when the $2S+a$ bound applies, and otherwise its depth is at least $H_i$ by using $nS/5$ instead. The error from (6) is deeper than $H_i$. Moreover for $a\le D$ the logarithm of $e$ runs through the full leading grade of depth $2S+a$. In particular if $T(a)<H_i$ and $T(a+1)>T(a)$, the log trace gives all leading residues at $T(a)$ by the inverse different. We will use this argument also for traces through several more levels.

## 4. Iteration and unique division

On each step the norm of points in the logarithm range, divided by $p$ in logarithms, sends an ideal of depth $r$ to the ideal of depth
$$
                                  \left\lfloor\frac{r+\delta}{p^3}\right\rfloor
                                                                            \tag{8}
$$
by the full different. We use this only on deep errors where the normalized trace stays in the isometric range. In particular (8) takes $H_{i+1}$ to $H_i$ and takes $T_{i+1,d-1}(a)$ to $T_{i,d}(a)$ by (2). All these latter depths are at least $3s_i$ for large $p$, since $c_i\ge(n/3-1)s_i$ and $c_h/b\le(j+1)s_i/p^2$.

Start with depth $a$ at level $i+d$ and use (7) repeatedly on its main term. After each step the next main input $Y$ has depth multiplied by $p$. Consequently we obtain (3) with
$$
                  \Phi_{i,d}(x)=[p]Y\oplus E,\qquad
                       \operatorname{ord}_i Y=p^d a,                     \tag{9}
$$
and a bijective map to the leading residue of $Y$. The error $E$ is the sum of the errors at the successive steps propagated by (8). More explicitly the error made in the step down to $L_{i+k-1}$, $1\le k\le d$, occurs with a factor $p^{d-k}$ in the original norm. Its remaining $k-1$ norms supply the further factors $p^{k-1}$ by (8). Thus the bound on that contribution after division is
$$
                              \min(H_i,T_{i,k}(p^{d-k}a)).
$$
The minimum over $k$ is attained for $k=d$. Indeed the difference between the real arguments inside the floors at $k<d$ and $d$, multiplied by $b$, is
$$
                (p^{4(d-k)}-1)a
                 -\left(1-\frac{J}{p^3-1}\right)(p^{3(d-k)}-1)>1 .
$$
If $T_{i,d}(a+1)>T_{i,d}(a)$, the floor at $d$ is taken exactly $1/b$ below the next integer, so every earlier $k$ gives a strictly larger value.

For clarity, set $D_h=\lfloor 2p^2s_h/(p-1)\rfloor$ at the uppermost step. When $a\le D_h$, $T_{i,d}(a)<H_i$ and the indicated jump occurs, the top error gives all leading residues in depth $T_{i,d}(a)$ after propagation. To see this, take the ordinary trace from the intermediate field $M$ at the uppermost step all the way down to $L_i$, divided by $p^{d-1}$ on logarithms. The ideal of depth $2p^2s_h+a$ maps onto the ideal of depth $T_{i,d}(a)$ by §3 and (8); the next ideal maps strictly deeper. Hence the map on residues is onto. The error from (6) remains at least $H_i$ and no other step contributes here.

To prove uniqueness in (3), the subgroup $pB_i+B_i^{3s}$ has trivial intersection with $C$. Otherwise some $[p]y$ agrees with a nonzero $P\in C$ up to a formal error of depth at least $3s$. A $p$-division of this error can be taken with depth strictly greater than $2s/(p(p-1))$, measuring algebraic elements in the same normalization. This follows from the Newton polygon of the series $[p]$ translated by the error: the vertex at degree $p$ and depth $2s$ is below the segment from the constant term to degree $p^2$. The linear term has depth $ns$, and all other coefficients before degree $p^2$ have the bounds in §2 of the rational norm theorem. The same polygon without a constant term shows that the only $p$-torsion points of depth greater than $2s/(p(p-1))$ belong to $C$.

Subtracting the division of the error from $y$ therefore gives a lift of $P$ to order $p^2$ whose Galois differences over $L_i$ lie in $C$. This contradicts the nonzero lower-left cocycle of §3 of [the projective disjointness theorem](R2119-the-original-projective-tower-and-the-whole-maximal-pro-p-extension-of-the-cyclotomic-field.md): the lift modulo $C$ would split the extension of $C$ by $B[p]/C\simeq\mu_p$ in the preimage of $C$ at height two. Here $B[p]$ denotes geometric torsion of the selected factor. The cocycle remains nonzero over $F_i$ by the lower principal matrix there and then over $L_i$ by prime-to-$p$ restriction. This proves uniqueness, hence additivity and Galois equivariance of the divided map. Its target is torsion-free.

## 5. Exact grades

The crossing in (2) has no tie of the form
$$
                              b c_i-c_h=(bq-1)a .                          \tag{10}
$$
Here are arithmetic details. Reduce modulo $p^2+1$, a divisor of $bq-1=p^{4d}-1$, and write $6j=k(p+1)-6$ with $k=2,3,4$. Then $6c_{r+1}\equiv-p(6c_r)+12j-6n$ and this recurrence has period four. Also $b\equiv-(-p)^{d-1}$. Reducing $6(b c_i-c_h)$ to a linear expression in $p$ by $p^2=-1$, its coefficient of $p$ for $i,d=1,2,3,4$ modulo four is
$$
            \begin{pmatrix}
             -2k&-6&2k-12&-6\\
             -2k&4k-30&2k-12&18-4k\\
             2k-24&4k-30&12-2k&18-4k\\
             2k-24&-6&12-2k&-6
            \end{pmatrix}.
$$
None vanishes for the three values of $k$. The constants are bounded independently of $p$, excluding (10).

For $a\le A$ we thus have $T_{i,d}(a)>2s+q a$. Also $qA<c_i$, since $c_h\ge c_i$ and $q>1$. In (9) the multiplication series gives exactly the grade $P(a)$ with bijective leading residue map. The linear term is deeper, and the other two possible leading degrees $p,p^2$ cannot tie since $p-1$ does not divide $2s$. These grades are strictly increasing and below $R$.

For $a>A$ we have $T_{i,d}(a)\le2s+qa$, with strict inequality if $T_{i,d}(a+1)>T_{i,d}(a)$ by (10). Also $q a>c_i-c_h/b$ and hence $p q a>H_i$ for large $p$. Thus the output has depth at least $R$, and at every jump up to $D_h$ with $T_{i,d}(a)<H_i$ the top error supplies every leading residue as in §4. Finally the first cyclic norm in §2 fills the ball of depth $2p^2s_h+D_h+1$ in the uppermost intermediate field. Tracing its logarithm all the way down, with division by $p^{d-1}$, supplies the entire ball of depth $T_{i,d}(D_h+1)$ in the divided image. Here
$$
                   A<D_h,\qquad T_{i,d}(D_h+1)\le H_i
$$
by $qA<c_i$ and $D_h/b\le2s/(p-1)$. Uniqueness in (3) applies to this ball. As $T_{i,d}$ increases in unit increments, this proves the assertion on all deep grades and by successive approximation the generator description. Counting grades and using the free rank of $B_i$ gives (4).

## 6. Descent and sharpness

Set $\Gamma=\operatorname{Gal}(L_i/F_i)$, of order prime to $p$, identified with the corresponding group at level $i+d$ by disjointness. Restriction and averaging give exactly the $\Gamma$-invariants of the image, including for (3). Over the original fields each grade of depth $r$ contributes dimension $[\kappa(F_i):\mathbf F_p]$ if
$$
                              r\equiv s_i\bmod e(L_i/F_i)
$$
and zero otherwise. Indeed the inertia multiplier is the uniformizer character to the power $r-s_i$, by the rational generator of $C$ of depth $s_i$. After inertia the semilinear residue line descends by finite-field Hilbert 90. Taking these invariants on each grade is exact.

For $i=1$ we have $A=0$ and $R=j+2$. The divided image over $L_1$ is the full ball of that depth. Taking invariants under the entire prime-to-$p$ group over $\mathbf Q_p$ gives precisely $B^2$: its rational points have depth at least two, hence at least $n+1$ by tame inertia, and $2<j+2\le n+1$. Taking the norm down through this extension gives the same image as from the original projective field, by the unit enlargement degrees. This proves (1).

For $i=1$ use (1) to see failure of divisibility by $p^d$ for the norm at distance $d$. For $i\ge2$ we have $R\le2s+c_i+1$, well below $e_i$. Choose a depth $r$ between $R$ and $e_i-1$ with the required tame congruence and prime to $p$. This is possible since $e(L_i/F_i)$ divides $n$ and the interval has length $\gg p s$ with $s\ge p^3$. A point of the chosen depth in the original divided image cannot belong to $pB_i$: below depth $e_i$ multiplication by $p$ has only the two possible leading depths $p^2 a,2s+pa$, both divisible by $p$, with ties impossible as in §5. The linear term would only intervene at greater depth. The subgroup in (3) has no torsion, so multiplication by $p^{d-1}$ on this point cannot land in $p^d B_i$. This proves sharpness.

There is also a simple stable form. Put $R_\infty=2s+c_i-\lfloor c_i/p^2\rfloor$. We have
$$
         \operatorname{im}\Phi_{i,d}+pB_i=B_i^{R_\infty}+pB_i
                                                              \quad(d\ge1),
         \qquad
         \operatorname{im}\Phi_{i,d}=B_i^{R_\infty}
                                              \quad(d\ge\max(1,3i-3)).
$$
Indeed $T_{i,d}(1)=R_\infty$ by $c_i\equiv j\bmod p^2$ and
$$
            \frac{c_h}{b}
                =\frac{1}{p^2}\left(c_i+
                       \frac{J}{p^3-1}(1-p^{-3(d-1)})\right).
$$
After adding $pB_i$ we can subtract the main term in (9). The argument with the leading errors at jumps in §4 now fills the entire range starting at $T_{i,d}(1)$ and ending at the deep ball in §5. This proves the first equality. At the indicated distances $q\ge p s$ and $A=0$, giving the second equality.
