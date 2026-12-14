# The untraced rank-zero product closes in the original dilations and its full ideal matrix is diagonalized by Möbius differences at a fixed rational point

Retain $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, the original pole character $\chi$, the two actual rank-zero sources $A=G_{5625}^{[90]},B=G_{32400}^{[90]}$ and the nonzero scalar $C$ of the [two-source projection](2026-12-14-two-rank-zero-cm-functions-project-exactly-to-the-original-rank-two-source-with-a-nonzero-jacobi-factor-and-a-quadratic-height-trace-determinant.md). Use its $z-T_t$ convention. Write $\eta_1,\eta_2$ for the pole weights of $A,B$ and $\rho=\eta_1\eta_2/\chi$ for the weight of the rank-zero curve $E_{810000}$. For an ideal $\mathfrak e$ coprime to $f$ let $\nu(\mathfrak e)$ be the arithmetic CM Hecke character of that last curve. If $\epsilon$ generates $\mathfrak e$ then $\nu(\mathfrak e)=\epsilon/\rho(\epsilon)$. Define the multiplicative function
$$
          L(\mathfrak e)=\frac{(\mu*\nu)(\mathfrak e)}
                                  {\varphi_K(\mathfrak e)},\qquad L(1)=1,
\tag{1}
$$
where $*$ is ideal divisor convolution. For a generator $d$ of an ideal $\mathfrak d$ coprime to $f$ put
$$
                  V_{\mathfrak d}(Z)=d\,\chi(d)^{-1}G_\chi^{[f]}([d]Z).
\tag{2}
$$
This is independent of the generator since $G_\chi$ is invariant under the sixth roots and $\chi(e)=e$ on them.

For ideals $\mathfrak a=(a),\mathfrak b=(b)$ coprime to $f$, form the pointwise product $A([a]Z)B([b]Z)$ without taking the complete joint isogeny trace. At level $f\operatorname{lcm}(\mathfrak a,\mathfrak b)$ take its simple-pole part and project onto the original old multiplicative character $\chi$ trivial at all other prime factors. Call the resulting actual elliptic function $P_{\mathfrak a,\mathfrak b}$. These operators can be formed with CM isogeny traces as below. Then
$$
 \begin{split}
 P_{\mathfrak a,\mathfrak b}
   &= C\,\frac{\chi(a)}{\eta_2(a)}
            \frac{\eta_2(b)}{b}
     \sum_{\mathfrak d\mid\mathfrak b} V_{\mathfrak d}
     \sum_{\mathfrak d\mid\mathfrak k\mid\mathfrak b}
        \mu(\mathfrak k/\mathfrak d)
        L\!\left(\mathfrak k/(\mathfrak a,\mathfrak k)\right).
                                                                    \tag{3}
 \end{split}
$$
In particular the *untraced* products belong exactly to the dilation module of the original function. If $\mathfrak b\mid\mathfrak a$ the sum is $V_{\mathfrak b}$. The scalar factors in (3) then give the original function evaluated at $[b]Z$ up to a nonzero old unit and $C$.

## Computing the full residue table

Split the torsion label of a pole as $T_t+U$, with $T_t$ primitive of old type $f$ and $U$ of exact new annihilator $\mathfrak k$. This is the direct sum of torsion groups of relatively prime orders in the sense of $\mathcal O$-ideals. Both $A$ and $B$ have poles only on primitive old labels. Hence the product can have a pole only if $\mathfrak k\mid\mathfrak a$ or $\mathfrak k\mid\mathfrak b$. On every such stratum the finite projection averages over the primitive $U$ and over the old units with weight $\bar\chi(t)$. The subgroup of units of the full modulus projects onto the units on that stratum by the Chinese remainder theorem and lifting through prime powers. To implement the simple-pole projection choose a nonreal multiplier equal to one modulo the entire modulus, and separate the constant, simple and double poles by its three eigenvalues as in the preceding result. The finite unit actions on the simple poles are the normalized isogeny traces. This also removes the constant part.

The fixed Jacobi calculation gives two *separate* identities. If $h_A(t),h_B(t)$ denote the finite Laurent parts at the pole $T_t$, then
$$
  |U_f|^{-1}\sum_t\bar\chi(t)\eta_2(t)h_A(t)=C,\qquad
  |U_f|^{-1}\sum_t\bar\chi(t)\eta_1(t)h_B(t)=0.                     \tag{4}
$$
The nonzero term is the one with the internal $\eta_1(x)$ in the Jacobi sum. This direction matters before tracing.

Suppose first $\mathfrak k\mid\mathfrak b$. The residue of the $B$-factor there is $\eta_2(bt)/b$. The variable $[a]U$ runs uniformly over the generators of exact annihilator $\mathfrak e=\mathfrak k/(\mathfrak a,\mathfrak k)$. Its contribution in the other factor is the average of $A(T_{at}+V)$ over those generators, taking the finite part when $\mathfrak e=1$. For a divisor $\mathfrak h=(h)$ of $\mathfrak e$, summing over the full kernel $E[\mathfrak h]$ gives the finite part of $h\eta_1(h)^{-1}A([h]Z)$ at $Z=T_{at}$, using the normalized distribution for the old source. Thus its finite part equals $h\eta_1(h)^{-1}h_A(hat)$. This calculation follows by translating the variable off the old point before taking the constant Laurent coefficient, so it also handles the unique coincident simple pole.

After projecting in $t$, the change $t'=hat$ and (4) multiply this by $\chi(ha)\eta_2(ha)^{-1}\eta_2(b)C/b$. The factor depending on $h$ is precisely $h/\rho(h)=\nu(\mathfrak h)$. Inclusion and exclusion over $\mathfrak h\mid\mathfrak e$, divided by $\varphi_K(\mathfrak e)$, now give (1). Interchanging the two factors in the same calculation contributes zero by the other equality of (4), at every stratum on which the $A$-factor is singular. Thus the reduced old residue coefficient at a new stratum is exactly
$$
      C\,\frac{\chi(a)}{\eta_2(a)}\frac{\eta_2(b)}b\,
        {\bf1}_{\mathfrak k\mid\mathfrak b}
        L\!\left(\mathfrak k/(\mathfrak a,\mathfrak k)\right).
                                                                    \tag{5}
$$
The residues of $V_{\mathfrak d}$ on that same stratum are $\chi(t){\bf1}_{\mathfrak k\mid\mathfrak d}$. Möbius inversion gives (3). All functions belong to the simple-pole summand selected by the trace, so equality of principal parts gives equality there, including the normalization.

## All linear functionals and a fixed arithmetic minor

Let $I$ be a finite divisor-closed set of such ideals. For any linear functional $h$ on the fixed dilation functions, put $x_{\mathfrak d}=h(V_{\mathfrak d})$ and $y=\mu*x$. Remove the explicit nonzero row and column factors and $C$ in (3). The matrix of the remaining evaluations, with row $\mathfrak a$ and column $\mathfrak b$ in $I$, satisfies
$$
     M=R\,\operatorname{diag}(y_{\mathfrak k})\,E,\qquad
     R_{\mathfrak a,\mathfrak k}=L(\mathfrak k/(\mathfrak a,\mathfrak k)),
        \quad E_{\mathfrak k,\mathfrak b}
                     ={\bf1}_{\mathfrak k\mid\mathfrak b}.           \tag{6}
$$
Order the indices compatibly with divisibility. The matrix $E$ is unitriangular. Apply divisor Möbius differences in the rows of $R$. The resulting entry vanishes unless $\mathfrak a\mid\mathfrak k$: at a prime locally with exponents $i>j$, its difference is $L(1)-L(1)=0$. At a diagonal index $\mathfrak a$ the entry is $\prod_{\mathfrak l\mid\mathfrak a}(1-L(\mathfrak l))$. All these factors are nonzero, as
$$
     1-L(\mathfrak l)=\frac{N\mathfrak l-\nu(\mathfrak l)}{N\mathfrak l-1},
              \qquad |\nu(\mathfrak l)|=\sqrt{N\mathfrak l}.          \tag{7}
$$
Consequently the rank in characteristic zero is exactly the number of nonzero $y_{\mathfrak k}$. The determinant when none vanishes is the product of all the displayed diagonal factors and all the $y_{\mathfrak k}$.

Now take $h$ to be evaluation at a fixed actual rational nontorsion point $P$, and $I=I_m$ the ideals of norm at most $m$ coprime to $f$. These normalized entries belong to $K$. Indeed the target $G_\chi$ belongs to $K(E)$ in the algebraic differential normalization: its residues are fixed with their support by the CM action, and its zero constant at the origin follows from the original central zero. Alternatively one may use the fixed algebraic field of the old functions and restrict scalars there. The rational reading below uses the first normalization.

For every sufficiently large $N\mathfrak k$, the scalar $y_{\mathfrak k}$ is nonzero at $P$. Apply [Marco Streng, *Divisibility sequences for elliptic curves with complex multiplication*, Theorem 3.21](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-s.pdf) to the point and ideal $(f)\mathfrak k$. There is a primitive denominator place where $\bar P$ has exactly this CM annihilator. All fixed bad characteristics can be discarded when the norm is large, since the reduction of the fixed rational point there has bounded order (pass to a fixed field of potential good reduction if necessary). At a good remaining place with rational residue characteristic $l$, the rational point has order prime to $l$: for our curve the rational three-torsion and Hasse's bound exclude $\#E(\mathbf F_l)=l$ at large $l$, and $\#E(\mathbf F_l)<2l$. In particular $l\nmid fN\mathfrak k$. Only the top divisor $\mathfrak d=\mathfrak k$ in $y_{\mathfrak k}=\sum_{\mathfrak d\mid\mathfrak k}\mu(\mathfrak k/\mathfrak d)V_{\mathfrak d}(P)$ has $[d]\bar P$ of exact old type $(f)$. At this place its simple-pole residue is an old unit and its coefficient $d/\chi(d)$ is a unit. All the other terms are regular, so $y_{\mathfrak k}$ has a genuine denominator there. This uses existence of primitive places, with no assumption that their multiplicity is one and no higher ABC input.

Write $S$ for the indices in $I_m$ with $y_{\mathfrak k}\ne0$, so $|S|=|I_m|-O_P(1)\gg m$. Select columns $S$, on which $E_{S,S}$ is unitriangular. Select any $|S|$ rows $T$ with $\det R_{T,S}\ne0$, possible by invertibility. Formula (6) gives the fixed nonzero minor $\det R_{T,S}\prod_{\mathfrak k\in S}y_{\mathfrak k}$. Its logarithmic height is $O_{P,E}(m^2)$, for the following separate reasons.

* Each column $\mathfrak k$ of $R$ has integral denominators dividing $\varphi_K(\mathfrak k)$. All its archimedean entries have absolute value at most one: at prime powers the first ratio is $|\nu(\mathfrak l)-1|/(N\mathfrak l-1)$ and the successive ratios are $1/\sqrt{N\mathfrak l}$. For the ideals coprime to $90$ here $N\mathfrak l\ge7$, so the first is at most one. Hadamard's estimate and the denominators give logarithmic height $O(m\log(2m))$ for the selected determinant of $R$.
* The fixed-map height inequality on $E$, $\widehat h([d]P)=N\mathfrak d\,\widehat h(P)$, and the scalar in (2) give $h(V_{\mathfrak d}(P))=O_{P,E}(N\mathfrak d)$. The height of a sum is bounded by the sum of its term heights and a logarithm of its length. The total contribution of the $y_{\mathfrak k}$ is $O(m^2)$ since there are $O(m/N\mathfrak d)$ ideal multiples of each $\mathfrak d$ up to norm $m$, and $O(m)$ ideals in all.

The ideal counts follow from counting elements in the Eisenstein lattice up to units, including fixed congruence conditions for coprimality. Replacing the selected $K$-minor by its multiplication blocks in an integral basis of $K$ gives a matrix over $\mathbf Q$ of twice the size and nonzero determinant of logarithmic height $O_{P,E}(m^2)$. These are the same arithmetic entries for all study primes at a fixed size.

## Reduction of the fixed matrix and the original angular condition

For $m+2\sqrt m+1<p$ and large study $p$, every denominator $\varphi_K(\mathfrak k)$ and every factor (7) is a unit at all places over $p$. Indeed $N\mathfrak l=\nu(\mathfrak l)\overline{\nu(\mathfrak l)}$ and the positive rational norm of $\overline{\nu(\mathfrak l)}-1$ is at most $(\sqrt{N\mathfrak l}+1)^2<p$. All the new unit-group averages have order prime to $p$, even with a common modulus formed by the least common multiple of the ideals in $I_m$. The preliminary pole-order projector can be formed integrally at $p$: at split $p$ choose its multiplier to be one modulo the old and new conductor and to have its two $p$-residues $2,3$ by the Chinese remainder theorem. At inert $p$ one can take a nonrational nonzero residue. Its three eigenvalue differences are then units at the retained primes. Outside a fixed old set the scalar $C$ and all row and column factors are units as well. If $P$ meets none of the poles after these dilations, (6) therefore gives the exact rank after reduction as the number of nonzero $y_{\mathfrak k}\bmod\mathfrak p$. A sufficient condition, independent of $m$, is $E(\mathbf F_p)[2]=0$, since $f$ contains two. Such ordinary split $p$ have positive density by the nontrivial cubic $2$-division extension over $K$ ($225$ is not a cube in $K$).

At every sufficiently large ordinary $p$, all rational point markings reduce into $E(\mathbf F_p)$, killed by $\pi-1$ for the arithmetic CM Frobenius $\pi$. Also
$$
                         p\nmid |(\mathcal O/(\pi-1))^\times|.          \tag{8}
$$
In fact $N(\pi-1)=\#E(\mathbf F_p)<2p$ and is prime to $p$. A residue factor $N\mathfrak l-1$ divisible by $p$ would require $N\mathfrak l=p+1$. This even integer is neither a rational prime nor a prime square for odd $p>3$, since $p=l^2-1$ is then composite. This proves (8). The [original $H_q$ comparison](2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md) uses the nontrivial order-$p$ angular quotient at an auxiliary prime $q\equiv1\bmod p$. The multiplicative action on the reductions of the fixed rational point grid has no such quotient by (8). In addition a full $E[q]$ grid has $q^2>\#E(\mathbf F_p)$ points. Thus direct relabeling of the two grids cannot transfer the vanishing of the original $c_p$ to a large rank defect of the fixed matrix. A comparison beyond pointwise relabeling would be needed for that implication.
