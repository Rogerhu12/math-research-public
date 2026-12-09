# A fixed function of two division points and the integral augmentation condition on the full ordinary fields

Let $G$ be the level-$90$ function on $E:y^2=x^3+225$ with the original primitive residues $r_B=\chi(b)/6$ at $-B$, the differential $dz=dx/(2y)$ and $G(O)=0$. Use the fixed old field $F$, integer ring outside $S$ and ordinary full-ray conditions of [the integral Galois difference theorem](2026-12-09-higher-integral-galois-differences-of-a-fixed-elliptic-function-in-the-opposite-division-tower.md). The following single rational function on $E^2$ will be used at every prime and every depth:
$$
 W(P,R)=G(P+R)-G(P)
      =\sum_B r_B\frac{y(P+B)-y(R)}{x(P+B)-x(R)} .                 \tag{1}
$$
The chord identity follows from zeta addition and $\sum_Br_B=0$, first at regular generic points and then as a rational-function identity. The polar divisors are the old vertical curves $P=-B$ with residues $-r_B$ in the $P$ coordinate and the oblique curves $P+R=-B$ with residues $r_B$. Evaluation on $R=O$ gives zero. There is an absolute constant $C_E$ with $h(W(P,R))\le C_E$ whenever $P,R$ are torsion and both arguments of $G$ are regular. Indeed $G$ has bounded height on torsion under this fixed rational map on $E$, and so do the two separate summands.

Fix first a single sufficiently large good ordinary study prime $p=\pi\rho$ on the prescribed ray, and compatible primitive $Q_n\in E[\rho^n]$ with $[\rho]Q_n=Q_{n-1}$ and $Q_0=O$. Use the original dual marking. Write $\widetilde L_n=F(E[\rho^n])$ for the full division field. The local scalar $s=1+\rho$ on the $\rho$-adic direction generates the principal units: its difference from one has valuation exactly one, with $v_\rho(p)=1$ and $p>2$. It is trivial on the Teichmüller component. Let $\sigma_s$ be this Galois action, choose a generator $\epsilon$ of the Teichmüller group $\mathcal U$ and let $\tau=\epsilon\sigma_s$. Then $\tau$ generates $\operatorname{Gal}(\widetilde L_n/F)$. The input
$$
          C_n=W(Q_n,Q_{n-1})=(\sigma_s-1)G(Q_n)                     \tag{2}
$$
is a single algebraic value, before any tame average. Its absolute height is bounded by the same $C_E$ independently of $p$ and $n$. Write $h_p$ for the characteristic-zero order of the original trivial-tame $G$ unit measure at its augmentation. Then for each fixed $k\ge1$,
$$
        h_p\ge k\quad\Longleftrightarrow\quad
        C_n\in(\tau-1)^{k+1}\mathcal O_{\widetilde L_n,S}
                         \quad\text{for all }n.                    \tag{3}
$$
There are no denominators supported on the divisors of $p-1$ in this assertion. The unique total-trace-zero characteristic-zero inverse of order $k+1$ for $C_n$ has trace transition $\rho$ in the tower. It is integral at every place outside $S$ if $h_p\ge k+1$. If $h_p=k$, its valuation at the étale place $\pi$ is eventually $v_\pi([(X-1)^k]\Theta_\pi)-(n-1)$ in the original principal-unit coordinate.

Here is the local decomposition proving these assertions. At the places above $p$, the full tame projector $e_\mathcal U=(p-1)^{-1}\sum_{u\in\mathcal U}u$ is integral. On each nontrivial tame character $\tau-1$ is an integral automorphism: the tame character of $\epsilon$ stays different from one in the residue field and the wild factor reduces to a unipotent operator. Unramified scalar extension to split characters, followed by faithful flatness, verifies the assertion over the original ring. On the trivial tame component one has exactly
$$
                e_\mathcal U C_n=(p-1)^{-1}(\sigma_s-1)A_n,
                \qquad A_n=\sum_{u\in\mathcal U}G([u]Q_n).
 \tag{4}
$$
Thus integral solvability from the single-prime difference theorem gives one extra difference for this actual $C_n$. Replacing the principal generator $1+p$ by $s$ changes its Iwasawa difference by an integral unit factor; in the marked completion $s=(1+p)^b$ with $b\in\mathbf Z_p^\times$. Conversely an integral preimage at all depths in (4) implies characteristic-zero divisibility of $(X^b-1)\Theta_\pi(X)$ by $(X-1)^{k+1}$ by the finite-truncation argument of that theorem (using inverse indices gives the same order). This proves the necessary order $h_p\ge k$.

At *every* finite place outside $Sp$, the full wild averaging projector is integral since its group order is $p^{n-1}$. Its image on $C_n$ is exactly zero by (2). On the remaining summand $\tau-1$ is invertible. Indeed after splitting the wild group a nontrivial wild value has nontrivial $p$-power order in the residue field, while the semisimple values of the tame group have order dividing $p-1$. Their product cannot be one. This proof works even when the tame group itself is not semisimple at the place under consideration. The integrality of (2) before taking differences follows directly from the disjoint old poles and the $p$-primary torsion orders. Applying the integral cokernel criterion over $\mathcal O_{F,S}$ now proves (3). The trace-zero inverse on the trivial tame component in (4) is $(p-1)^{-1}$ times the canonical order-$k$ inverse for $A_n$ in coordinate $s$; the other tame components are integral above $p$. At the outside places the full wild projection of the canonical inverse is zero as well, by trace-zero uniqueness. This proves both claims about its integrality and its boundary valuation. Finally the true distribution of $G$ gives $\operatorname{Tr}_{n+1/n} C_{n+1}=\rho C_n$ for $n\ge1$, since $\sigma_s$ commutes with trace. The same transition for the rational canonical inverse follows from uniqueness.

The actual connected value of (2) can have a small nonzero valuation irrespective of $h_p$. Let $b_0=\operatorname{ord}_O G$, a fixed positive finite integer since $G$ has nonzero old poles. Exclude primes dividing $b_0$ or its first nonzero Taylor coefficient. In any good unit-linear-term parameter $t$, reduction of $[\rho]t$ starts at $u t^p$ for a nonzero $u$, by ordinarity. The group law gives $t(P+R)-t(P)=t(R)(1+O(t(P),t(R)))$. Thus reduction of (1) on $R=[\rho]P$ starts with $b_0 c u\,t^{p+b_0-1}$ if $G$ starts with $c t^{b_0}$. Whenever $p+b_0-1<\varphi(p^n)$, the smaller terms with positive integral valuation cannot cancel this term at the primitive parameter. Consequently
$$
                      v_\rho(C_n)=\frac{p+b_0-1}{\varphi(p^n)}.
 \tag{5}
$$
For $p-1>b_0$ this leading term has nontrivial tame weight $b_0\bmod(p-1)$. The complement in the proof of (3) explains why this particular nonzero value alone does not settle the native condition.

## The complete two-variable grids

Take any finite set of distinct full-ray study primes $p_i=\pi_i\rho_i$ with $p_i\nmid p_j-1$ for $i\ne j$, and any depths $n_i\ge1$. Such sets can be enlarged by choosing a new split prime on the old ray whose norm avoids the class one modulo each previous $p_i$; this is a finite ray class prescription at the old split pairs, followed by excluding the smaller primes. Use the compatible CRT marking from [the simultaneous wild difference theorem](2026-12-09-the-diagonal-integral-galois-difference-on-simultaneous-opposite-ordinary-division-towers.md):
$$
 \lambda=\prod_i\rho_i^{n_i},\qquad
 P=Q_{\mathbf n}=\sum_i[(\lambda/\rho_i^{n_i})^{-1}]Q_{i,n_i}.
$$
Let $\widetilde L_{\mathbf n}=F(E[\lambda])$, let $I$ be the augmentation ideal of its **full** Galois group over $F$ in $\mathcal O_{F,S}[\operatorname{Gal}(\widetilde L_{\mathbf n}/F)]$, and put $\lambda_0=\prod_i\rho_i$. Then $R=[\lambda_0]P$ is the simultaneous immediate parent, with the zero-depth coordinates omitted. On each $i$th direction the scalar $s=1+\lambda_0$ is a principal unit generator. In particular the values $W(P,[\lambda_0]P)$ still have the exact transition $\rho_i$ under increasing any single depth. In the full primitive fibers this follows either from $W=(s-1)G$ with fixed $s$ for this prime set, or by applying the distribution of $G$ to both arguments using $[\rho_i]Q_{\mathbf n+\mathbf e_i}=Q_{\mathbf n}$.

More generally let $P$ range over all primitive generators of $E[\lambda]$, and let $R$ range independently over $E[\lambda/\lambda_0]$. Then $P+R$ remains primitive and $R=(s'-1)P$ for a principal-unit action $s'$ in the product of the wild groups, with no generation requirement on $s'$. We have
$$
 \begin{split}
 h_i\ge k\text{ for every }i
  \quad\Longleftrightarrow\quad
 W(P,R)\in I^{k+1}\mathcal O_{\widetilde L_{\mathbf n},S}
                       \quad\text{on all these grids.}              \tag{6}
 \end{split}
$$
It is enough in the converse to use the marked immediate parents. In the forward assertion both points of the rational function really vary. Even for a single fixed $p$, as $n\to\infty$ the complex grids of primitive $P\in E[\rho^n]$ and arbitrary $R\in E[\rho^{n-1}]$ become dense in $E(\mathbf C)^2$. The lattice $\rho^{-n}\Lambda$ has covering radius $O(p^{-n/2})$; avoiding its sublattice $\rho^{1-n}\Lambda$ costs at most one additional short lattice step. The two variables can be chosen independently in these grids.

For the proof above $p_i$ take the integral projector onto the trivial joint character of *all* tame factors and all wild factors except the $i$th. All these orders are prime to $p_i$ by the stated choice of primes. On the complementary component $I$ acts as the unit ideal: a nontrivial character of that prime-to-$p_i$ group has some group value different from one in the residue field. On the projected component $I$ is generated by $\sigma_i-1$, and (6) of the simultaneous wild theorem identifies the projection of $G(P)$ with
$$
  \frac1{\prod_j(p_j-1)}
    \prod_{j\ne i}\frac{\rho_j^{n_j}}{p_j^{n_j-1}}
                 (1-\rho_j^{-1}[\rho_j^{-1}]_i)\,A_{i,n_i}
 \tag{7}
$$
up to the unit reindex for changing the primitive $P$. All denominators in (7) are $p_i$-units. Multiplication by $s'-1$ on this component is an integral multiple of the native Iwasawa difference. For $s=1+\lambda_0$ that multiple is a unit; the remaining Euler factors have nonzero augmentation in characteristic zero. The single-prime criterion proves the local sufficiency and the converse along unbounded $i$-depths. At an outside place distinct from all study primes, the entire wild product has unit order. Its trivial character gives zero on $(s'-1)G(P)$, and on its other characters $I$ again acts as the unit ideal. These are all the finite places required by the local-to-global integral image test. This proves (6). In particular the fourth-order assumption at each native factor imposes the **fifth** full augmentation condition on the globally fixed function (1), with fixed $S$ and the same uniform torsion height bound. Inferring failure of this integral condition for infinitely many study primes from the two fixed polar divisors remains open.
