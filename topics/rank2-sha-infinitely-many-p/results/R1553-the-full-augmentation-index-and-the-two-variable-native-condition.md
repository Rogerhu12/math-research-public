# R1553 — The full augmentation index and the native local smallness

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-local-index-and-the-native-smallness-inside-the-full-two-point-augmentation-condition.md)。以下保留全部证明正文。

# The local index and the native smallness inside the full two-point augmentation condition

Take the fixed function $W(P,R)=G(P+R)-G(P)$ on $E^2$, where $E:y^2=x^3+225$ and $G$ has the original primitive level-$90$ residues. Use the full old ray, old coefficient field $F$, fixed finite set $S$, and torsion markings of [the full two-point criterion](../notes/2026-12-09-a-fixed-function-of-two-division-points-and-the-integral-augmentation-condition-on-the-full-ordinary-fields.md). We compute the size of its integral linear condition and distinguish the positive valuation of the native projection from that of one value of $W$.

For a single good split prime $p=\pi\rho$, let $\widetilde L_n=F(E[\rho^n])$, $D=[\widetilde L_n:F]=(p-1)p^{n-1}$, and let $\tau$ generate the full cyclic group, with wild generator $1+\rho$. At a place $v$ of $F$ write $\Lambda_v=\mathcal O_{\widetilde L_n,S}\otimes_{\mathcal O_{F,S}}\mathcal O_{F,v}$ for the semilocal integral algebra (using completed local integers) and $U_v=\ker(\operatorname{Tr}_{\widetilde L_n/F}:\Lambda_v\to\mathcal O_{F,v})$. Normalize valuation by $v(p)=1$ at both split markings. The old field is split at these places. For $s\ge1$ one has
$$
 \operatorname{length}_{\mathcal O_{F,v}}\big(U_v/(\tau-1)^s\Lambda_v\big)
   =
 \begin{cases}
      (s-1)(n-1),&v\mid\pi,\\
      s(n-1),&v\mid\rho.
 \end{cases}                                                        \tag{1}
$$
These indices are for the full integral orbit lattice over one base embedding. They do not posit independent vanishing of each entry of a conjugate orbit. The increase from $s=3$ to $s=5$ at either marking is exactly $2(n-1)$. In the two-point criterion these exponents correspond respectively to the known order at least two and to the fourth-order condition.

## The trace ideal and cyclic determinant

The map $\tau-1$ on the characteristic-zero trace-zero part has determinant of absolute algebraic value $D$ up to sign. After scalar extension the full semilocal Galois representation is regular; deleting its constant character leaves the factors $\zeta-1$ for all nonidentity $D$th roots of unity. In particular
$$
 \operatorname{length}(U_v/(\tau-1)^s U_v)=s\,v(D).
$$
The kernel of $(\tau-1)^s$ on $\Lambda_v$ is the diagonally embedded base ring. Applying trace gives
$$
  (\tau-1)^s\Lambda_v/(\tau-1)^s U_v
  \simeq \Lambda_v/(U_v+\mathcal O_{F,v})
  \simeq \operatorname{Tr}\Lambda_v/D\mathcal O_{F,v}.
$$
Consequently the length wanted in (1) is
$$
        (s-1)v(D)+v(\operatorname{Tr}\Lambda_v).                    \tag{2}
$$

Above $\pi$ the entire division algebra is finite étale. Its trace ideal is the unit ideal: in an unramified field factor the residue trace of the separable finite field extension is surjective, and lifting an element of residue trace one gives a unit trace. Above $\rho$ it is the fully ramified height-one formal division tower. To check its trace ideal without ignoring the tame factor, extend the base DVR faithfully flatly to its completed maximal unramified integers. In an integral ordinary multiplicative frame the full tower then has integers $W[\zeta_{p^n}]$ with $\Phi_{p^n}(1+T)$ Eisenstein; the $\rho$-torsion and the $p$-torsion groups at each depth agree on this connected formal group since their endomorphisms differ by a unit. The elementary cyclotomic sum over the units modulo $p^n$ gives
$$
 \operatorname{Tr}(\zeta_{p^n}^j)=
 \begin{cases}
    0,&p^{n-1}\nmid j,\\
    -p^{n-1},&p^{n-1}\mid j,\ p^n\nmid j,\\
    (p-1)p^{n-1},&p^n\mid j.
 \end{cases}
$$
These traces of integral power-basis elements lie in $p^{n-1}W$; already the trace of one has exactly this valuation. The trace ideal commutes with this scalar extension and hence equals $p^{n-1}\mathcal O_{F,v}$ before extension. For the fixed field of the tame subgroup its trace ideal to the old base is the same: the trace from the full to the wild field is onto on integers since $p-1$ is a unit. This proves (1) and its wild-subfield analogue (replace $D$ by $p^{n-1}$, of unchanged valuation).

## The price per full orbit in one and in several prime towers

Normalize the logarithm of an integral lattice index by the absolute field degree, as for the finite term in a height or a determinant estimate. For (1) the total contribution above the rational prime $p$ is
$$
       \frac{(2s-1)(n-1)}{2(p-1)p^{\,n-1}}\log p.                   \tag{3}
$$
Indeed half of the split old embeddings give each marking. In particular summing this quantity over all $n\ge2$ and all possible study primes converges, since
$$
          \sum_{n\ge2}\frac{n-1}{(p-1)p^{\,n-1}}
                         =\frac{p}{(p-1)^3}.
$$

For the mixed grids with $p_i\nmid p_j-1$ for $i\ne j$, put $D_{\mathbf n}=\prod_i(p_i-1)p_i^{n_i-1}$. At a place over $p_i$ the projector onto the trivial character of all tame factors and all wild factors except $i$ is integral. On the other summands the full augmentation ideal $I$ acts as the unit ideal. The invariant summand of the integral algebra is the integral algebra of the single wild $i$th field: invariants are integers in the fixed field, and division by the subgroup order is integral. Its trace-zero lattice is the intersection with the trace-zero lattice of the full algebra, since the factor between the two traces is a $p_i$-unit. The image of $I^s$ there is exactly the image of $(\sigma_i-1)^s$. Thus (1) holds at each of these places with $n_i$ in place of $n$ and the corresponding ordinary marking. The normalized contribution from all study places is
$$
                   \sum_i\frac{(2s-1)(n_i-1)\log p_i}{2D_{\mathbf n}}.
 \tag{4}
$$
At other finite places outside $S$ the input $W(P,R)$ in this criterion belongs exactly to the complement of the joint wild-trivial projector in the sense that its projection on the latter is zero. The projector is integral there; on the complement $I$ acts as the unit ideal. Thus these places contribute no order-dependent condition for the actual input. This assertion about $W$ does not claim that an arbitrary trace-zero element of the full field satisfies all the tame-prime divisibilities.

If only active depths $n_i\ge2$ are counted, the sum of (4) over *all* finite prime sets and all these depths is still finite. For a distinguished $i$ the others introduce at most the Euler product
$\prod_q(1+\sum_{n\ge2}1/((q-1)q^{n-1}))=\prod_q(1+(q-1)^{-2})$, which converges. The distinguished factors have the convergent sum after (3). This computation measures the index of the stated raw lattice condition. It does not estimate the size of any further arithmetic constraint from the fixed polar function.

## The extra local valuation and the independent variable at depth two

Return to a single $p$, with $R=[\rho]Q_n$ and $\gamma=1+p$. Let $H(T)=\sum_{u\in\mu_{p-1}}G([u]T)$ be the full tame sum in an integral ordinary multiplicative parameter at $\rho$, and $H_U=H-\pi^{-1}[\rho]^*H$ its unit-supported part. If the native characteristic-zero order is at least $k\ge1$, then
$$
          \operatorname{ord}_T(\bar H)\ge (k+1)(p-1),
 \qquad
 v_\rho\left(\sum_{u\in\mu_{p-1}}W([u]Q_n,[u][\rho]Q_n)\right)
       \ge\min\left(1,\frac{k+2}{p^{n-1}}\right).                   \tag{5}
$$
Bars mean reduction of the integral formal germ. The additive transform of the tame-invariant generator is a unit multiple of $\sum_{u\in\mu_{p-1}}(1+T)^u$; its nonconstant terms below degree $p-1$ vanish in the residue field. Indeed for $1\le j<p-1$ the coefficient is the sum of $\binom uj$, a polynomial of degree $j$ with zero constant term. Any tame-invariant bounded unit measure is a principal-unit Iwasawa multiple of this generator. The operator $[\gamma]^*-1$ kills a constant and raises every positive residual order by at least $p-1$, since $[\gamma]T=T+T^p+T^{p+1}$ in this coordinate modulo $p$. Applying $k$ differences to the unit measure proves the first bound for $\bar H_U$. The pullback $[\rho]^*$ multiplies the order of a nonzero positive residual germ by $p$, and $H(0)=0$. Thus $\bar H$ has the same bound. A final difference $[1+\rho]^*-1$ raises it once more by at least $p-1$. A primitive connected parameter has valuation $1/\varphi(p^n)$, giving (5), including the possibility of terms divisible by $p$ in earlier degrees. In particular the fourth-order condition gives the genuine bound $6/p$ at depth two. This concerns a sum of $p-1$ terms. The unaveraged fixed rational function has the separate, explicitly nontrivial-tame leading term computed in (5) of the two-point criterion.

There is also an exact redundancy in counting the many choices of $R$ at depth two. Set $P=Q_2$ and $R=[x\rho]P$ with $x\in\mathbf Z/p$; these are all the points of $E[\rho]$. In the wild group of order $p$ use the generator $s=1+\rho$. Then $[1+x\rho]P=[s^x]P$, since $\rho^2P=0$. For $0\le j<p$, form the integral moments of $W$ and $G$ on their actual conjugate orbits in this coordinate, before dividing by $p$:
$$
 \begin{aligned}
 M_j(W_x)&=\sum_{u\in\mu_{p-1}}\sum_{t=0}^{p-1}
          \binom tj W([us^t]P,[us^t]R),\\
 M_i(G)&=\sum_{u\in\mu_{p-1}}\sum_{t=0}^{p-1}
               \binom ti G([us^t]P).
 \end{aligned}
$$
Changing index in the first argument $P+R$ gives
$$
           M_j(W_x)\equiv\sum_{i=0}^{j-1}\binom{-x}{j-i}M_i(G)
                              \pmod p.                              \tag{6}
$$
Representatives can wrap because $j!$ is a $p$-unit. Thus all the $x$ at this level supply one polynomial of degree at most $j$ in $x$, with its coefficients given by the original lower moments. The fixed polar curves in (1) of the two-point criterion are present throughout this identity. Their existence and the density of the torsion grids do not alone supply an independent vanishing condition for every $R$. Divergence of a global height or capacity argument would have to use more of that fixed function than the normalized indices (3) and (4).
