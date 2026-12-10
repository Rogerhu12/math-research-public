# Descent of all first-layer Weil graphs to the fixed old theta lattice and their marked depth-two kernels

Let $p$ be an admitted good inert prime in $K=\mathbf Q(\delta)$, $\delta^2=-3$. Set $d=90$, $\Lambda=\mathcal O_K$, $E=E_1=\mathbf C/\Lambda$ in period units, $L=\mathcal O(d[O])$ with its even rigidification, and $H=H^0(E,L)$. We use the original first section $C$ and either the reference $B$ or a fixed test $S\in H$ of [the compensated graph computation](2026-12-10-the-fixed-old-value-of-a-compensated-isogeny-graph-in-the-full-first-primitive-test.md). That computation evaluates one compensating rotation at fixed old points. Here every rotation, at every one of the $p+1$ graphs, is recovered by an operator on the same $8100$-dimensional space $H\otimes H$. We give the actual linear operator with its phase and identify its associated kernel modulo $p^2$.

For $m\ne0$ the original tame numerator is $A_m=\sum_{Nx=m}C([x]_T/p)$ in the unitary rigid coordinates, where $[x]_T$ is the Teichmüller lift modulo $p^2$. Use $S_m$ for the same sum with $S$. Put $e_p(t)=\exp(2\pi i t/p)$. For $j\bmod p$ the exact first-layer sum is
$$
                    T_j(S)=\sum_{m\ne0} e_p(jm)A_m S_{-m}.           \tag{1}
$$
For $S=B$, the Fourier coefficients of (1) are $F(\zeta^m-1) B_m B_{-m}$, with $B_m$ a unit at $p$ and $\zeta$ the marked primitive root. In particular vanishing of the whole row of $T_j(B)$ is equivalent to vanishing of the original primitive numerator. For $S=C$ both primitive factors of $F$ are present, together with $B_m B_{-m}$. These are first-layer identities.

## Transport between the two actual isogenies

For each $\theta\in(\Lambda/p)^\times$ of norm $-1$ choose $a,b\in\Lambda$ with $Na+Nb=p$, $b/a=\theta\bmod p$. The four-dimensional lattice argument in the linked computation gives all such choices. Write
$$
 M=\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix},\qquad
 M^\dagger M=MM^\dagger=pI,\qquad
 L_M=\ker(M:(\Lambda/p)^2\longrightarrow(\Lambda/p)^2).
$$
Here $L_M$ is the graph of slope $-b/\bar a$, and the image of $M$ is the graph of slope $\theta$. The pullback of the external product of $L$ with itself along $M$ is the external product of $L^p$ with itself, with the specified rigidification. Identify its source sections with $H^{\otimes2}$, and write $\mathcal H_p=H^0(E,L^p)^{\otimes2}$ for its target space of sections. The pullback $M^*$ is an isometry with Haar probability for both Hermitian inner products. This follows from the pullback of the rigidified constant-curvature metric and the preservation of Haar probability under the surjective isogeny.

On one factor use the symmetric holomorphic translations
$$
 G_{t/p}h(z)=e^{-\pi i dp[t/p,z]}h(z+t/p),\qquad
 W_u=p^{-1}\sum_{t\in\Lambda/p} e_p(uNt)G_{t/p}.
$$
Here $[x,y]=(\bar xy-x\bar y)/\delta$. On two factors use the product of the translations and the sum of the pairings. The evenness of $d$ makes $G_{t/p}$ independent of its lift. For $v=t/p$ with $t\in L_M$ one has $G_v M^*=M^*$ exactly. Indeed $Mv$ is a lattice vector and $[Mv,Mz]=p[v,z]$, so the fiber and translation factors cancel. These particular lifts multiply as a group on $L_M$ since the sum of pairings is zero modulo $p$. The simultaneous invariant subspace has dimension $(dp)^2/p^2=d^2$: averaging over $L_M$ is a projection, and each nontrivial translation has trace zero by conjugation with a translation with nontrivial commutator. It follows that this invariant subspace is exactly $M^*H^{\otimes2}$.

For
$$
       \eta(u)=\frac{u-d/(2\delta)}{u+d/(2\delta)}
                       \in(\Lambda/p)^\times
$$
one has $W_uG_{s/p}=G_{\eta(u)s/p}W_u$ exactly. In the two coefficient sums the linear terms in a label $t$ are $-u\operatorname{Tr}(\bar t s)+d[t,s]/2$ and $-u\operatorname{Tr}(\bar t \eta s)-d[t,\eta s]/2$. They agree for the indicated $\eta$, and $N\eta=1$ gives equality of the constant terms. As $u$ runs over $\mathbf F_p$, $\eta$ takes every norm-one value except $1$. The earlier graph calculation proves $W_u$ unitary.

Set $L'=\operatorname{diag}(\eta(u),1)L_M$. Its slope has norm $-1$, and $L'\ne L_M$. Choose a norm-$p$ matrix $M'$ of the same shape as $M$ with kernel $L'$. One can apply the lattice argument to the prescribed ratio $-b'/\bar a'$, using $\bar a'$ as its first coordinate. Since the exact symmetric lifts on $L_M$ conjugate to those on $L'$, the two invariant spaces are carried onto each other. Define the isometry $U_{M',M}$ on $H^{\otimes2}$ by
$$
       (W_u\otimes1)M^*=M'^* U_{M',M},\qquad
                  U_{M',M}=p(M'^*)^{\mathrm{adj}}M^*.                \tag{2}
$$
The adjoint is the metric adjoint with Haar probability. To check the second formula with its scalar, let $\Pi_{L'}$ be the average of its actual symmetric translations. The projection of $G_v M^*h$ onto the $L_M$-invariants vanishes if $v\notin L_M$: its $L_M$-character is the nontrivial commutator character. The two vectors $(W_u\otimes1)M^*h$ and $p\Pi_{L'}M^*h$ are both $L'$-invariant, and their projections back to the $L_M$-invariants both equal $M^*h/p$ since only the zero labels contribute. This determines the $L'$-invariant vector uniquely. In fact $\Pi_{L'}\Pi_{L_M}\Pi_{L'}=p^{-2}\Pi_{L'}$ by the same character computation for the transverse maximal isotropics. Finally $\Pi_{L'}=M'^*(M'^*)^{\mathrm{adj}}$, which gives (2).

For the sums in (1) take $l_a=(a-[a]_T)/p\bmod p$, with the same convention for $b$, and put
$$
      \kappa=\tfrac d2\bigl([l_a,[a]_T]+[l_b,[b]_T]\bigr),\qquad
      u=jNa-\kappa\bmod p .
$$
The phase calculation in (2) of the compensated graph source now gives the exact formula
$$
                   T_j(S)=p\sum_{N\theta=-1}
                            [\,U_{M',M}(C\otimes S)\,](O,O).          \tag{3}
$$
Indeed $H_{a,b}(z)=C(az)S(bz)=[M^*(C\otimes S)](z,0)$. Evaluation after applying $W_u$ on the first factor reads (2) at $(O,O)$. Neither individual term of (2) or (3) has an unspecified square root. Choosing a different admissible $M'$ replaces its output by an old origin-preserving unitary change of coordinates, leaving evaluation at the origin unchanged.

## One marked degree-two circle in the original coordinates

Let $Q=M'M^\dagger$. This is a quaternion of reduced norm $p^2$ in the matrix model; its complex matrix determinant is $p^2$. Its reduction modulo $p$ is nonzero since $\operatorname{im} M^\dagger=L_M\ne L'$. The kernel of its action on $(\Lambda/p^2)^2$ is exactly the graph
$$
                 y=[\theta]_T(1+p\delta j/d)x\bmod p^2.             \tag{4}
$$
In particular the same wild label occurs for all the graphs in (3).

Here is the calculation of the label. Write $\alpha=l_a/[a]_T$, $\beta=l_b/[b]_T$ and $c=\beta-\alpha\bmod p$. Since $b/a=[\theta]_T(1+pc)\bmod p^2$ and $Nb/Na=-1+p/Na$,
$$
             c+\bar c=-1/Na,\qquad
                   \delta\kappa/d=Na(c-\bar c)/2\bmod p.
$$
For a candidate slope $\theta_e=[\theta]_T(1+pe)$, $\operatorname{Tr}e=0$, the vector $(1,\theta_e)$ reduces into $\operatorname{im} M$. Its preimage under $M$ over the local ring is $M^\dagger(1,\theta_e)/p$. Its reduction has coordinates $(a^{-1}(1+Nb(e-c)),\,b(e-c))$. It belongs to $L'$ if its slope divided by $-b/\bar a$ equals $\eta(u)^{-1}$. With $x_0=Na(e-c)$ the ratio is $x_0/(x_0-1)$. Thus
$$
           x_0=1/(1-\eta)=1/2+\delta u/d,\qquad e=\delta j/d .
$$
The denominators $x_0$ and $1-x_0$ do not vanish: $x_0=1/2$ for $u=0$ and has a nonzero trace-zero part otherwise. This verifies that the graph in (4) lies in the kernel. The Smith valuations of $Q$ over the unramified quadratic local ring are $0,2$ by its reduction and determinant. Thus the displayed graph is the whole kernel.

## Fixed field, integral lattice and finite matrix values

The maps in (2) are defined over $K$ on the old sections. In fact $G_{t/p}$ is the unique lift of this translation that has $p$th power one and is carried to its inverse by rigidified inversion. Two such lifts differ by a scalar whose square and $p$th power both equal one. These properties follow directly for the displayed complex lift. They show that Galois carries $G_{t/p}$ to $G_{a_0t/p}$, where $a_0$ is the action of the CM Tate character modulo $p$. The cyclotomic action raises roots to $Na_0$. Hence $W_u$ is defined over $K$, as are the two rigidified isogeny pullbacks. Injectivity of $M'^*$ gives descent of $U$. Extending scalars for a translated test only introduces its fixed old field of definition.

Give $E$ everywhere good reduction over one fixed finite extension and extend the rigidified theta line as in [the height calculation](2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md). Exclude the finitely many primes ramifying in this extension from the study primes. The old sections integral at all finite places give one fixed lattice. Each symmetric $p$-translation preserves the corresponding model lattice after a finite extension that defines its point: the generic isomorphism of lines can differ from an integral one by a vertical divisor, and its $p$th power equal to the identity forces that divisor to vanish. At places away from $p$ the factor $1/p$ of $W_u$ is already integral. At a place above $p$ the good supersingular curve has only the origin as a geometric $p$-torsion point in its special fiber. A specialized lift is therefore a scalar on its line and that scalar has $p$th power one, hence equals one. Every root-of-unity coefficient of $p W_u$ also reduces to one. Thus $pW_u$ acts as zero on reduction, as it is a sum of $p^2$ such terms. The operator has descended to the unramified base, so this is divisibility by $p$ on its integral section lattice, even though individual summands were defined over a ramified extension. This proves integrality of $W_u$; its inverse $W_{-u}$ is integral as well.

The pullback $M'^*$ preserves integral sections and is saturated there. The rigid map of lines extends integrally and the reduction of $M'$ is a surjective isogeny even in characteristic $p$ (its composite with its adjoint is $[p]$). Thus the reduction of a primitive section pulls back to a nonzero section. Applying this statement to the two pullbacks in (2) shows that $U$ and its inverse preserve the fixed old lattice at every place. At every infinite embedding the same calculation gives an isometry, with the conjugated curves and markings at the conjugate embedding. A fixed lattice of finite rank over a number field embedded at all infinite places is discrete. Its simultaneous integral isometries for these positive definite metrics form a finite group. All the operators $U$ of (3), including those with $u\ne0$, belong to that one group independently of $p$. In particular their evaluated matrix coefficients for fixed $C,S$ form a finite set of actual algebraic numbers.

On the fixed old theta translations the conjugation of $U$ can also be read directly. For an old lift $y\in d^{-1}\Lambda^2$, translation upstairs at $y$ commutes with $W_u\otimes1$ and satisfies $G_y M^*=M^*G_{My}$ with the respective level conventions. Thus $U$ carries the old label $My$ to $M'y$. The lift signs are specified by labels modulo $2d$, and the resulting old symplectic action is that of $M'M^{-1}=Q/p\bmod 2d$. The old finite Heisenberg representation is irreducible by its perfect commutator and dimension. Two such operators with identical lifted old action differ by a scalar, which is a unit at all finite places with absolute value one at infinity. Since both operators descend to $K$ the scalar belongs to $\mu_6$. The projection formula (2) specifies which scalar occurs.

More explicitly, on the norm-one group put $V(1)=1$ and $V(\eta(u))=-W_u$. This is an actual representation. In $W_u W_v$ at $u+v\ne0$ the coefficient of the zero translation is $p^{-2}\sum_t e_p((u+v)Nt)=-1/p$ by the sizes of the norm fibers. The covariance and irreducibility of the translation action on the $p$ factor, or direct completion of the quadratic sum at every other translation, yield $W_uW_v=-W_w$ for $\eta(w)=\eta(u)\eta(v)$. For $u+v=0$ the product is the identity by unitarity. Consequently the maps between any consistently chosen representatives for the norm-$p$ kernels obtained by transporting $V$ satisfy an exact composition law; for distinct kernels these transports are $-U$. Also $\sum_u W_u=1$ by additive orthogonality. For each fixed graph in (3) the sum over $j$ of its normalized values is therefore $C(O)S(O)=0$.

The nonzero compensated old entry on the Gaussian ray proved in the linked source is one entry of this complete finite-group calculation. Equations (3) and (4) identify every other summand on the same marked circle. They do not determine the multiplicities of the finite-group entries at a fixed $j$, or exclude cancellation of their sum. Nonvanishing of the original primitive row and the stronger infinitude assertion for the derivative at the augmentation remain open here.
