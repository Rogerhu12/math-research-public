# R1 — Exact signed multiplier evaluation lattice and conductor

**Proved intermediate result.** Same restricted rational Laurent-operator class as [b3775ba7 R1](../../GPT-ShaPair-b3775ba7-20261206/results/R1-exact-rational-laurent-jet-denominator.md) (6d36b455df4d075671326133b78fc1c1d95caddb), same actual four Gaussian directions and negative mothers of [R95](../../Astra-ShaPair-053b0974-20261205/results/R95-the-global-physical-joint-image-lattice.md). Not a theorem about arbitrary integral physical preimages.

## Statement

Use $K=\mathbf Q(i)$, the four $\gamma_i=\alpha_i/\bar\alpha_i$, fixed finite rational exception set $S$ containing 2 and the direction supports, $R=\mathbf Z[1/S]$. Let $I$ be the positive characteristic-zero nonzero uniformizer jet exponents of either actual mother (or their union) in depth $H$; $J=I\cup(-I)$. Define $M=(\mathcal O_K[1/S])^I$, $A=R[z_1^{\pm1},\ldots,z_4^{\pm1}]$, $\mathfrak a=(z_i-1)_i$, and $L_0=\mathrm{ev}_I(A)$, $L_2=\mathrm{ev}_I(\mathfrak a^2)$ inside $M$, at the actual nodes $(\gamma_i^n)_i$. These are multiplier evaluation lattices, not physical jets.

For $p\notin S$ set $b_p(k)=\min_i v_{\mathfrak p}(\gamma_i^k-1)$ for $k\ne0$, either place over $p$, normalized $v_{\mathfrak p}(p)=1$. Conjugation inverts each direction, so the value is independent of the place and sign of $k$. Set
$$e_p=\sum_{n\in J}b_p(n),\quad d_{p,n}=\sum_{k\in J,\ k\ne n}b_p(n-k),\quad a_{p,n}=d_{p,n}+2b_p(n).$$
Then the full relative module is
$$L_0/L_2\simeq(R/D_I R)^2,\qquad D_I=\prod_{p\notin S}p^{e_p}.$$
The exact absolute local lengths are
$$
\ell_{\mathbf Z_p}(M_p/L_{0,p})=\sum_{\{n,k\}\subset J}b_p(n-k),\qquad
\ell_{\mathbf Z_p}(M_p/L_{2,p})=\sum_{\{n,k\}\subset J}b_p(n-k)+2e_p,
$$
where pairs are distinct and unordered. After splitting the two embeddings, the largest coordinate-product ideal in $L_{2,p}$ has exponent $a_{p,n}$ in coordinate $n\in J$. Thus the least integer prime to $S$ clearing **every** independent integral multiplier in $M$ into $L_2$ is
$$D_{\rm all}=\prod_{p\notin S}p^{\max_{n\in J}a_{p,n}}.$$
For empty $I$, both denominators are 1 and lengths zero. Both log denominators are $O(H^{5/4})$ by the R95 ideal-power count.

## 1. Entire local evaluation algebra

Work over $O=\mathbf Z_p$ at split primes (choose one embedding), $O=\mathbf Z_p[i]$ at inert primes. The module $M_p$ after scalar extension to $O$ is $O^J$, with two embeddings at positive $n$ corresponding to signed indices $n,-n$. The extended evaluation lattices use polynomials over $O$. The extension is faithfully flat and unramified, and lengths of finite $\mathbf Z_p$-modules equal their lengths over $O$ after extension (check each cyclic summand).

Let $m$ be the order of the tame residue subgroup of the four directions and $h=\min_i v(\gamma_i^m-1)\ge1$. As in b3775ba7 R1 choose a Laurent monomial $\beta=\prod_i\gamma_i^{u_i}$ generating the tame group and with $v(\log(\beta^m))=h$: start with tame-generating exponents, vary one minimal-log exponent by $mc$, avoid the one prohibited residue of $c\bmod p$. Logs lie in a common one-dimensional $\mathbf Q_p$-line (trace zero at an inert prime), so $r_i=\log(\gamma_i^m)/\log(\beta^m)\in\mathbf Z_p$. Logarithmic isometry and the tame condition give
$$v(\beta^k-1)=b_p(k)=0\ (m\nmid k),\qquad h+v_p(k/m)\ (m\mid k)$$
for every nonzero signed $k$. In particular $\beta$ has infinite order.

Put $X_n=\beta^n$. Group these distinct nodes by residue $c=X_n\bmod p$. On a block let $\zeta_c$ be its Teichmuller lift, $T=X/\zeta_c-1$, $t_n=X_n/\zeta_c-1\in pO$, $P_c(T)=\prod_{n\text{ in block }c}(T-t_n)$. All indices there are congruent modulo $m$. On this block
$$\gamma_i^n=\zeta_i^n(1+t_n)^{r_i},$$
where $\zeta_i$ is the Teichmuller part of $\gamma_i$ and $\zeta_i^n$ is constant on the block. This follows by principal-unit logs and has integral binomial series, including inverse directions.

Every integral power series evaluates on the block as an integral polynomial of degree less than the block size: in the finite free complete ring $O[T]/P_c$, $T$ is topologically nilpotent, since $T^{\deg P_c}\in p(O[T]/P_c)$. Thus the series converges in this ring. In particular each $\gamma_i^{\pm n}$ is represented by an integral polynomial in $X$ on every block. The monic block polynomials in $X$ have pairwise unit resultants, so CRT assembles them. Conversely $X$ itself is an evaluated Laurent monomial. Consequently the entire local evaluation ring is
$$B=L_{0,p}\otimes_{\mathbf Z_p}O
\simeq O[X]/\prod_{n\in J}(X-X_n)
\simeq\prod_c O[T]/P_c.$$
The first isomorphism is evaluation; injectivity follows because the nodes are distinct over the fraction field. At split primes the scalar extension does nothing.

On $c\ne1$, some $\gamma_i^n-1$ has a nonzero constant residue on the block, so is a unit (reduction in $(O/p)[T]/T^{\deg P_c}$). On $c=1$, each augmentation generator is represented by $(1+T)^{r_i}-1$, divisible by $T$, and $X-1=T$ itself belongs to the image of the augmentation ideal by monomial telescoping. Thus the augmented square image $L_{2,p}\otimes O$ is the full block algebra off $c=1$, and $(T^2)$ on that block.

## 2. Relative Smith module and absolute index

If no principal block, the relative quotient is zero. Otherwise its indices are $J_0=\{n\in J:m\mid n\}$, closed under negation. Put $P=P_1$, $a=P(0)$, $k_0=|J_0|/2$. Here $t_n=\beta^n-1$, and
$$1/t_n+1/t_{-n}=-1,\qquad P'(0)/P(0)=k_0,\qquad v(a)=e_p.$$
The relative quotient after scalar extension is $O[T]/(P,T^2)$. Modulo $T^2$ the two relations generated by $P$ are $(a,k_0a)^t,(0,a)^t$. Subtract $k_0$ times the second column from the first to obtain diagonal $a,a$. Hence it is $(O/aO)^2$, and faithful unramified extension preserves the two $\mathbf Z_p$ elementary-divisor exponents $e_p,e_p$. Membership in the relative image on the principal block is precisely divisibility by $a$ of the constant and linear coefficients of its integral interpolation polynomial. In particular the constant multiplier has order $D_I$, agreeing with b3775ba7 R1. Global primary decomposition over the PID $R$ yields the claimed relative isomorphism; the lattices are finite full-rank submodules, as follows already from the local polynomial calculation (or interpolation over the field).

For the absolute index, the monomial evaluation matrix has Vandermonde determinant $\pm\prod_{\{n,k\}\subset J}(X_n-X_k)$. Its valuation is the sum of $b_p(n-k)$, since all $X_k$ are units. This gives the first length; add $2e_p$ for the second. Neither is the R95 physical index.

## 3. Exact conductor for independent multiplier correction

Prescribe multiplier $s\in O$ at just node $n$ in block $c$, zero elsewhere. The unique degree-less-than-block-size polynomial on that block is
$$F_n(T)=\frac{s}{\Delta_n}\prod_{\substack{k\text{ in block }c\\ k\ne n}}(T-t_k),
\qquad\Delta_n=\prod_{\substack{k\text{ in block }c\\k\ne n}}(t_n-t_k).$$
It is integral iff $v(s)\ge v(\Delta_n)=d_{p,n}$, by its leading coefficient and the integral monic numerator. Differences outside the block contribute zero to $d_{p,n}$. This is already sufficient on a nonprincipal block.

On the principal block put $P_n=P/(T-t_n)$. Then
$$P_n(0)=-a/t_n,\qquad P_n'(0)/P_n(0)=k_0+1/t_n.$$
Since $t_n\in pO$ and $k_0\in O$, the latter ratio has valuation $-v(t_n)$. The constant and linear coefficients of $F_n$ therefore have valuations
$$v(s)-d_{p,n}+e_p-b_p(n),\qquad v(s)-d_{p,n}+e_p-2b_p(n),$$
respectively (zero multiplier is trivial). The membership condition of section 2 is exactly $v(s)\ge d_{p,n}+2b_p(n)$, which also implies polynomial integrality. Thus each asserted coordinate exponent is necessary and sufficient. A coordinate-product ideal lies in the augmented lattice iff each of its coordinate summands does; this proves the conductor formula. In particular $p^u O^J$ is contained iff $u\ge\max_n a_{p,n}$. Faithful flatness descends to $M_p$, and the local-global criterion on finite $R$-modules gives exactly $D_{\rm all}$.

For each $n$, at most two signed $k$ have $|n-k|$ equal to a given integer up to $2H$. Hence
$$\max_n a_{p,n}\le2\sum_{j\le2H}b_p(j)+2\sum_{j\le H}b_p(j).$$
The R95 ideal-power count, which includes every prime power, bounds the sum of the right side times $\log p$ by $O(H^{5/4})$. It similarly bounds $\log D_I$. All products are finite by the nonzero Gaussian numerators for finitely many differences.

## 4. Scope

This separates two independent relative Smith obstructions from the full Vandermonde collisions paid by arbitrary independently assigned multipliers. It quantifies a cost of using a single rational Laurent operator after independent interpolation on the actual active positions. The actual constant target needs only its own class, not the full absolute index or $D_{\rm all}$. Arbitrary R95 physical preimages need not be in the cyclic Laurent span of the mother; physical integrality does not imply integrality of normalized multiplier coordinates. Neither the conductor nor relative Smith module provides the missing native denominator lower bound or a new successful study prime. Both original goals remain unproved. No external unreviewed result is used; only the actual directions, R95 count and integral interpolation.