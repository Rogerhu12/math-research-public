# R15. A fixed integral autocorrelation for the complete 219 angular sums

Let $K=\mathbf Q(i)$, $E=E_1:y^2=x^3-x$, $d=219$, $\delta=-1+i$, and use the fixed normalization of #86 R26–27,
$$
 F=\delta\,(\partial\log R_{219})/\sqrt d\in K(E).
$$
Here $\partial$ is dual to $dx/(2y)$. All sums in this note use the complete original old marking. We work on the generic single-$Q$ ray of #86 R23, with the removal of $\nu(2)=1$ supplied by [our R13](R13-full-generic-ray-dyadic-periods.md) and #86 R31. Write $p\ge7$ for the split study prime, $Q\equiv1\bmod 8$ for the auxiliary prime, $Q\nmid 2d$, $p\mid Q-1$, $H=(O_K/Q)^\times$, $d_Q(u)=\operatorname{ind}_Q((u/\bar u)\bmod\pi_Q)\in\mathbf F_p$, and $P_u=[\Omega u/Q]\in E[Q]$. We do not impose a Frobenius condition on either place of $K$ above $p$.

Use the angular blocks and their primitive resolvents
$$
 A_j=\sum_{d_Q(u)=j} F(P_u),\qquad
 S_a=\sum_{j\in\mathbf F_p}\zeta_p^{-aj}A_j,\quad a\in\mathbf F_p^\times .
 \tag{1}
$$
There exists a positive rational integer $D_0$, independent of $p,Q,u$, such that $D_0 F(P_u)$ is an algebraic integer. Put $\widetilde A_j=D_0 A_j$. Then
$$
 b_k=\frac1Q\sum_j\widetilde A_j\widetilde A_{j+k}\in\mathbf Z,\qquad
 B(T)=\sum_{k\in\mathbf F_p}b_k T^k\in \mathbf Z[T]/(T^p-1).
 \tag{2}
$$
Here $b_k=b_{-k}$ and $\sum b_k=0$. For every $a\ne0$,
$$
                 B(\zeta_p^a)=\frac{D_0^2}{Q}\,S_a S_{-a}.             \tag{3}
$$
Outside a fixed finite set of study primes,
$$
\begin{array}{ll}
 \operatorname{ind}_Q(\mathcal B_Q)\ne0 &\Longrightarrow\
       B\in I^4\smallsetminus I^5,\\
 \operatorname{ind}_Q(\mathcal B_Q)=0 &\Longrightarrow\
       B\in I^8,
\end{array}                                                           \tag{4}
$$
in the **integral** cyclic group ring, $I=(T-1)$. A zero resolvent is included in the second case. These are statements about the actual numerator before division by a reference central value. No positivity of this autocorrelation is asserted here; its integrality alone does not give a positive Gram representation. The new integrality in (2) is simultaneous at every finite place, including both Gaussian places above the moving conductor $Q$.

## Fixed poles, including primes of bad reduction

Write $\lambda_0=(1+i)^3$, $T_0=(0,0)$, and use the old identity
$$
 \partial\log R_{219}(Z)=2\sum_b\gamma_b v(Z+P_b),\qquad
 v=y/x,\qquad
 P_b=[\Omega(1+\bar\lambda_0 b)/(d\bar\lambda_0)],\quad
 \gamma_b=\left(\frac{N(1+\bar\lambda_0 b)}{d}\right).
 \tag{5}
$$
Only nonzero weights are included. On characteristic-zero $E$, $v$ has precisely the two simple poles $O,T_0$: near $O$, $x$ and $y$ have pole orders $2,3$; at $T_0$, $y$ is a uniformizer and $x$ has order $2$. Thus every geometric pole of $F$ belongs to the fixed finite set $\mathscr P=\{-P_b,T_0-P_b\}$. Each $P_b$ is killed by the rational integer $4d$, since $4/\bar\lambda_0=\delta$ is Gaussian integral. Translation by $T_0$ preserves annihilation by $4d$. The odd component of each $P_b$ at every rational prime dividing $d$ is nonzero: the numerator is a unit modulo each prime of $O_K$ over $d$ by the nonzero Jacobi symbol. Hence all points in $\mathscr P$ have nontrivial odd component, and none equals $O$. This remains sufficient if poles cancel in (5).

Here is the integral specialization argument including all vertical divisors. Enlarge a fixed number field so that all of $\mathscr P$ are rational. At all but finitely many places the Weierstrass equation is smooth, the fixed rational function has no vertical pole, and the only possible poles on the elliptic scheme are the closures of its geometric pole sections. The finiteness of vertical poles follows also by spreading out $F$ on the complement of those sections. At each remaining finite place take a fixed finite local extension over which $E$ has good reduction; this is possible since $j(E)=1728$ is integral. On the proper smooth elliptic scheme over that discrete valuation ring the divisor of the extended rational function has only the fixed horizontal pole sections and a finite vertical pole order. A fixed power of its residue characteristic cancels the latter. Normality of the scheme then makes the scaled function regular on the complement of the pole sections (no codimension-one poles there). Choose a single positive integer $D_0$ clearing all these finitely many vertical orders, simultaneously for all relevant places of the fixed coefficient field and their chosen extensions. Fixed scalars in (5) are included in this choice.

For any geometric place of an evaluation field of residue characteristic $\ell$, pass to a common local extension with that good model. The reduction of a pole has order dividing $4d$. If $\ell\ne Q$, the prime-to-$\ell$ torsion specialization theorem on the good abelian scheme gives $\widetilde P_u$ exact order $Q$, because $u$ is a unit modulo $Q$. Since $Q\nmid 4d$, no pole specializes to this point. If $\ell=Q$, every point of $\mathscr P$ retains its characteristic-zero order, which is greater than one and prime to $Q$; $\widetilde P_u$ has order $1$ or $Q$. Again they are disjoint. This second argument covers even a point of the formal kernel specializing to the identity. The point section consequently lies in the open on which $D_0F$ is regular. This proves the promised absolute integrality after passage back from the local extension. It does not require disjointness of different old poles from each other in bad characteristic or an everywhere-good rational Weierstrass equation over $K$.

## Inertia at the two moving places and descent

By #86 R27, $A_j\in L_Q$, where $L_Q/K$ is the cyclic degree-$p$ quotient of the ring class field of conductor $Q$. Its Galois group has a generator $\sigma$ indexed so that $\sigma A_j=A_{j+1}$. One has $cA_j=A_{-j}$ for complex conjugation $c$ with the original square-lattice realization. Indeed $F^c(P)=F([i]P)$, and the angle of $i$ vanishes. The trace relation $\sum_j A_j=0$ holds in characteristic zero by #86 R26. It uses the vanishing of the imprimitive value of the fixed rank-two $219$-twist at the trivial tame character, with the same old marking.

Both primes $\pi_Q,\bar\pi_Q$ are totally ramified in $L_Q/K$. For clarity, the ring class group for $K$ of class number one is
$$
   (O_K/Q)^\times/(\mathbf F_Q^\times O_K^\times).
$$
At $\pi_Q$, the map of local units takes $x$ to the class of $(\bar x,1)$ in the split residue algebra, where $\bar x$ here denotes the residue of a local unit. Composing with the angle map gives the surjective $\operatorname{ind}_Q$; diagonal rational units and the Gaussian units have trivial image. The other local unit subgroup maps onto the same order-$p$ quotient by the negative angle. Local class field theory identifies these two images with inertia in the respective completions. Thus the full degree-$p$ Galois group is inertia at each place. This assertion uses no decomposition condition at the study prime.

At either of these two places all $\widetilde A_j=\sigma^j\widetilde A_0$ have the same residue, since they are integral. Their sum is zero and $p$ is a unit in residue characteristic $Q$. It follows that **every** $\widetilde A_j$ is in the maximal ideal over that place. For each $k$ the numerator of (2) is the actual field trace
$$
 C_k=\operatorname{Tr}_{L_Q/K}(\widetilde A_0\widetilde A_k).
$$
It is an algebraic integer of $K$ and belongs to the maximal ideal at each of the two places over $Q$, by the preceding argument applied to every summand. On restriction to $K$ its normalized integral valuation is therefore at least one at both places. Thus $C_k\in Q O_K$. Reindexing gives $C_k=C_{-k}$; conjugation gives $cC_k=C_{-k}$. Consequently $C_k/Q\in O_K\cap\mathbf Q=\mathbf Z$. Finally $\sum C_k=(\sum \widetilde A_j)^2=0$. Multiplying the two Fourier sums in (1) proves (3) without an embedding or a sign choice in the autocorrelation.

## The two depths in the integral cyclic group ring

Fix a place above the split study prime, write $v_\varpi(\zeta_p-1)=1$, and discard the fixed divisors of $D_0$ as well as the fixed exceptions of #86 R23/R26 and our R13. The precise equality in #86 R26 (8), rewritten as #86 R27 (3), identifies $S_a$ with $-4(4dQ)/\sqrt d$ times $L(g_{\nu^a}\otimes\kappa,1)/\Omega$. Its factor outside this primitive value is a study unit. #86 R26 proves the reference primitive $L(f_{\nu^a}^{\#},1)/\Omega$ is a unit on this same regular ray. #86 R23 and the full-ray dyadic comparison therefore give $v_\varpi(S_a)=2$ exactly when $\operatorname{ind}_Q(\mathcal B_Q)\ne0$, and $v_\varpi(S_a)\ge4$ otherwise, for every $a\ne0$. Equivalently, $a$ and $-a$ have the same valuation because $L_Q/K$ is unramified at $p$, whereas adjoining $\zeta_p$ is totally ramified there; $\zeta_p\mapsto\zeta_p^{-1}$ can be taken to fix the completion containing the $A_j$. No global complex-conjugation inference between the two split study places is needed.

In $R=\mathbf Z[T]/(T^p-1)$ the kernel of the evaluation at $\zeta_p$ is $\mathbf Z(1+\cdots+T^{p-1})$, which meets $I$ trivially by augmentation. The image of $I^n$, for any $n\ge1$, is exactly $(\zeta_p-1)^n\mathbf Z[\zeta_p]$. Since $B(1)=0$, (3) translates its valuation into integral ideal membership; $(1-\zeta_p)$ lies above the unique prime at $p$. This proves (4).

In particular the bounded denominator $D_0$, the division by the full rational $Q$, and the depth jump all hold simultaneously for a single original integer circulant. The proof gives no upper bound of $3$ for the valuation of a nonzero $S_a$ over an infinite set of study primes. The infinitude for the usual Tate–Shafarevich groups remains open.

## One integral group element before choosing the study prime

Let $G_Q=(O_K/Q)^\times/(\mathbf F_Q^\times O_K^\times)\simeq\mathbf F_Q^\times/\{\pm1\}$ have order $m=(Q-1)/2$. Let $\operatorname{ang}(u)$ be the class of $u/\bar u$ in the last quotient and write $G_Q$ additively. Put
$$H_x=D_0\sum_{\operatorname{ang}(u)=x}F(P_u),\qquad
\mathcal C_Q=\frac1Q\sum_{x,y\in G_Q}H_xH_y[y-x].$$
The scalar action on $E[Q]$ translates these blocks via the full quotient: the primary-generator argument of #86 R27 realizes every invertible residue before projection to order $p$. Thus the blocks belong to the full ring class field of conductor $Q$, and both local unit images computed above are the whole $G_Q$. We have $cH_x=H_{-x}$ since $\operatorname{ang}(i)$ is trivial, and $\sum H_x=0$. As $Q\nmid m$, their common residue is zero at both moving places. The trace and conjugation argument in (2) then gives $\mathcal C_Q\in\mathbf Z[G_Q]$. For each order-$p$ angular quotient $e:G_Q\to\mathbf F_p$, expanding the two sums over the fibers of $e$ shows $e_*(\mathcal C_Q)=B(T)$ with $[1]=T$, with no multiplicity factor. Both $\mathcal C_Q$ and the choice of $D_0$ precede the choice of the study prime. Formula (4) retains its regularity hypotheses separately at each $p$.

### Repository sources

* #86 R26, *The original tame second residue on both auxiliary torsion directions of the fixed Robert unit*, equations (5), (7), (8).
* #86 R27, *One common unramified local orbit lattice for the original auxiliary test*, equations (1)–(3) and the global ring class description before its additional local selection.
* #86 R23, *A single horizontal central value for the original first residue*, and #86 R31, *The dyadic factor on the full tame character family* at commit `5d9c2b0b0f89009241fa53578b02cc421d305f1d`.
* This session R8, *The original single first-division unit*, for the literal marking in (5), and R13, *Full generic ray dyadic periods*, at commit `f816c1d925b081d155d8171295ade7fdc4bb87f9`.
