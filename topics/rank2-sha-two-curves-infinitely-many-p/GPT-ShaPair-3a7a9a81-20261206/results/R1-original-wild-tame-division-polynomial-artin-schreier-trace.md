# R1 — The actual wild–tame coefficient in one division algebra, with its exact Frobenius phase

**Proved intermediate result; not the infinitude or whole Sha theorem.** We use the original c9c9 R46/R47 (blobs 0aef62ce75c8e8e24e37ef1fc83c1d5a957cea1d and b3491e4bf573a30602dce56b375568967785b7c6). The input is specifically the wild coefficient at study conductor $p^2$ and tame coefficient at inert auxiliary $q$ in the original $\Theta_{d,p^2q}$, not the two-tame-axis ratio of c9c9 R27 (which already has an Artin–Schreier orbit-lattice description). We give a single common division algebra over the prime field, two exact old-pole residue functionals, and the precise ambiguity of replacing the actual norm phase by an arbitrary solution of an Artin–Schreier equation.

## Statement

Let $p$ be a sufficiently large ordinary study prime as in R46/R47; $E=E_1/\mathbf F_p$ and $\pi$ its arithmetic Frobenius endomorphism. Let $q\ne p$ be an allowed inert prime with $q\equiv1\bmod p$, and let $\lambda_q:\mathbf F_q^\times\to\mathbf F_p$ be a nonzero homomorphism. In this result impose the further condition $c=\lambda_q(p)\ne0$. Put $L(u)=\lambda_q(Nu)$ on $\mathbf F_{q^2}^\times$ and $C_u=[\Omega u/q]$ as in R47. Define the actual sum
$$
 W_d=\sum_{u\ne0} L(u)K_{d,p}(C_u),\qquad K_{d,p}=\overline U_pD^{p-2}\overline g_d.
$$
R47(1) says that $W_d$ times the specified nonzero scalar is the actual quadratic coefficient; nonzero therefore forces finiteness of the usual $p$-primary group of this same original curve. The following identity retains every term of this sum.

Let $s=x^2$ on $E$ and $R_d(s)\in\mathbf F_p(s)$ be defined by $K_{d,p}=R_d(x^2)$. For $j\in\mathbf F_p$ define the monic polynomial
$$
 P_j(X)=\prod_{\substack{u\in\mathbf F_{q^2}^\times/\mu_4\\ L(u)=cj}}
                    (X-s(C_u)),
 \quad P=\prod_jP_j,\quad
 V=\prod_{j=0}^{p-1}P_j^j,\quad
 H=V'/V.
$$
Then $P\in\mathbf F_p[X]$ is squarefree, all $P_j\in\mathbf F_{p^p}[X]$, and $F(P_j)=P_{j+1}$, where $F$ raises coefficients to their $p$th powers. In the finite étale algebra $A=\mathbf F_p[X]/P$, there is a distinguished solution, modulo addition of one common scalar, $Y_q$ of
$$
 Y_q^p-Y_q=1.
$$
It is distinguished by the actual norm labels, not just the unlabeled $P$. With any $\zeta\in\mathbf F_{p^p}$ satisfying $\zeta^p-\zeta=1$, set
$$
 B_q=H+\zeta P'/P=\frac{A_q(X)}{P(X)}\in\mathbf F_p(X),\quad
 \deg A_q<\deg P,\qquad Y_q=A_q/(P')\pmod P.
$$
For both original rows simultaneously,
$$
 \boxed{W_d=4c\,\mathrm{Tr}_{A/\mathbf F_p}(R_d\,Y_q)
       =-4c\sum_{a\text{ a pole of }R_d}\operatorname{Res}_{X=a}
                        R_d(X)B_q(X)\,dX.}                         \tag{1}
$$
Thus the same actual rational $B_q$ over the prime field, not a freely chosen Artin–Schreier solution, is evaluated only at the fixed old pole set, to jet depth at most $2p-1$. The extension degree of its intermediate construction is $p$, independent of the degree of the q-division field. The degree of $P$ still grows with $q$. Formula (1) asserts no height bound and no nonzero instance.

## Proof

### 1. The quotient and the full norm-log partition

R41 proves $g_d\circ[i]=g_d$. In characteristic zero $D(f\circ[i])=i(Df)\circ[i]$ because $[i]^*\omega=i\omega$; since $p\equiv1\bmod4$, $i^p=i$. Consequently the two terms of $U_p=(D^p-a_pD)/p!$ have the same $[i]$-weight. The composite $U_pD^{p-2}g_d$ has weight $i^{-(p-1)}=1$, and the integral reduction in R47 preserves that identity. The invariant function field is exactly $\mathbf F_p(x^2)$: $x^2$ is invariant, its degree on $E$ is four, and the faithful group $\mu_4$ has order four prime to $p$. This proves the definition of $R_d$.

R46's true poles are the unit old marks of conductor $d\bar\lambda$, disjoint from the 2-torsion and the origin; R47 says their orders become exactly $2p-1$ with no new poles. The quotient $s$ is étale at those marks (a fixed point of any nonidentity element of $\mu_4$ lies in the 2-torsion). Hence $R_d$ is regular at infinity, and every finite pole has order $2p-1$. Likewise the $\mu_4$-action on $E[q]\setminus\{O\}$ is free, so distinct orbit representatives give distinct $s$-values. These values do not meet the old poles, since $q$ is prime to $2d$. The norm $N(i)=1$ ensures that no label is lost by quotienting; every term in $W_d$ occurs with multiplicity exactly four. The homomorphism $L$ is surjective because the norm is surjective and $\lambda_q\ne0$, so each $P_j$ has degree $(q^2-1)/(4p)$.

The actual Frobenius sends $C_u$ to $C_{\pi u}$, and $N(\pi)=p$; therefore $L(\pi u)=L(u)+c$. On dividing labels by $c$, this is precisely $j\mapsto j+1$. This proves the permutation of the monic factor polynomials, their descent to $\mathbf F_{p^p}$, the descent of $P$, and the fact that every Frobenius orbit of a root of $P$ has length divisible by $p$.

### 2. Descent of the weighted logarithmic derivative

Write $F$ for coefficient Frobenius (it fixes the indeterminate $X$). Direct multiplication, keeping the wraparound $p-1\to0$, gives
$$
 \frac{F(V)}{V}=\frac{P_0^p}{P},\qquad F(H)-H=-P'/P.
$$
The derivative of $P_0^p$ is zero in characteristic $p$; this is why the exact carry term is essential. The map $a\mapsto a^p-a$ of $\mathbf F_{p^p}$ has kernel $\mathbf F_p$ and image the trace-zero subspace (both have dimension $p-1$); the trace of $1$ is $p=0$, so $\zeta$ exists. The displayed identity gives $F(B_q)=B_q$. Both terms of $B_q$ are proper rational functions with only simple poles at roots of $P$, proving the claimed numerator. Since $P$ is squarefree, $P'$ is invertible in $A$. For a root $\rho$ of $P_j$, residues of the logarithmic derivatives give
$$
 \frac{A_q(\rho)}{P'(\rho)}=j+\zeta.
$$
These values satisfy $(j+\zeta)^p-(j+\zeta)=1$, proving the equation in the reduced algebra $A$. Replacing $\zeta$ by a second solution adds the same element of $\mathbf F_p$ at every root.

### 3. The actual two functionals

By R47 and R46(8) with the lower vanishings, $W_d\in\mathbf F_p$ (equivalently use the actual mixed coefficient in R47(1), whose scalar is rational at the selected place). Direct reindexing under arithmetic Frobenius gives
$$
 W_d^p=W_d-c\sum_{u\ne0}K_{d,p}(C_u).
$$
Thus the entire unweighted sum vanishes, since $c\ne0$. In particular $\mathrm{Tr}_{A/\mathbf F_p}(R_d)=0$; here the trace is a sum over all distinct geometric roots, and the quotient multiplicity is four. The rational function $R_d$ is defined in $A$ because its poles are disjoint from the roots of $P$. Hence
$$
 \mathrm{Tr}_{A/\mathbf F_p}(R_dY_q)
 =\sum_j\sum_{\rho:P_j(\rho)=0}R_d(\rho)(j+\zeta)=W_d/(4c).
$$
At a root of $P$, the residue of $R_d B_q\,dX$ is exactly the summand $R_d(\rho)Y_q(\rho)$. There is no residue at infinity: $R_d$ is regular there and the coefficient of $X^{-1}$ in $B_q$ is
$$
 \deg(P_j)\sum_{j=0}^{p-1}j+\zeta\deg P=0
$$
in characteristic $p$, since $p$ is odd and $\deg P=p\deg(P_j)$. The residue theorem on $\mathbf P^1$ proves the second formula of (1). Near a pole $a$, with $R_d=\sum_{r=1}^{2p-1}b_{a,r}(X-a)^{-r}+O(1)$, the residue is exactly $\sum_r b_{a,r}[T^{r-1}] B_q(a+T)$. No factorial inverses are used, including for $r>p$. All computations retain both old pole lists, the original $K_{d,p}$, and the full log weight.

### 4. Exact phase ambiguity and the degree-p field trace

Factor $P=\prod_{\nu=1}^h Q_\nu$ into monic irreducibles over $\mathbf F_p$. Every degree is divisible by $p$, as proved in section 1. If the norm labels are forgotten, *all* solutions to $Y^p-Y=1$ in $A$ are
$$
 Y_q+(b_1,\ldots,b_h),\quad b_\nu\in\mathbf F_p
$$
under the CRT decomposition into the factor fields. This follows from the fact that the kernel of Frobenius minus identity in each finite field is its prime field. Hence the set of possible changes to the pair of normalized traces in (1) is exactly the span of the vectors
$$
 T_\nu=\left(\mathrm{Tr}_{\mathbf F_p[X]/Q_\nu\,/\,\mathbf F_p} R_{137},
             \mathrm{Tr}_{\mathbf F_p[X]/Q_\nu\,/\,\mathbf F_p} R_{219}\right).
$$
This is not a statistical assertion about the actual norm labels. For instance if the span has rank two, every pair occurs among arbitrary solutions, including the zero pair, and every fiber has $p^{h-2}$ assignments. Thus even rank two of the factor-trace vectors cannot replace a proof about the distinguished $Y_q$. A common shift costs zero because both total traces vanish. If each factor vector is zero, then the pair of traces is independent of the choice of solution (a special case in which the unlabeled $P$ would suffice).

There is an equivalent field-only expression for the very same scalar. Put $S_d=\sum_{\rho:P_0(\rho)=0}R_d(\rho)\in\mathbf F_{p^p}$, and let $F$ act on this field. The full unweighted trace is zero and hence $(F-1)^{p-1}S_d=\mathrm{Tr}(S_d)=0$. Since $\sum_{j=0}^{p-1}jT^j=-T(T-1)^{p-2}$ in $\mathbf F_p[T]$, the exact expression is
$$
 W_d=-4c(F-1)^{p-2}S_d.
$$
On $\mathbf F_{p^p}$, $F-1$ has nilpotency order $p$ and one-dimensional kernel; thus it is one Jordan block. It follows that the actual $W_d=0$ iff $S_d\in (F-1)^2\mathbf F_{p^p}$. This uses precisely the norm-zero coset rather than arbitrary representatives or arbitrary solutions in the division algebra. The generic orbit-lattice method already appears in c9c9 R27; the new content here is its exact application to R47 together with the common prime-field residue formula and the full phase ambiguity.

### 5. Supply of compatible auxiliary q

For each fixed $p$, $c\ne0$ is equivalent to $p$ not being a $p$-th power in $\mathbf F_q^\times$, since the kernel of any nonzero $\lambda_q$ is the group of $p$-th powers. In $L=\mathbf Q(\zeta_p,p^{1/p})$, the degree over $K=\mathbf Q(\zeta_p)$ is $p$: $v_{\mathfrak p}(p)=p-1$ in $K$, not a multiple of $p$, so $p$ is not a $p$-th power there, and Kummer theory gives the degree. The Galois group over $\mathbf Q$ is the affine semidirect product $C_p\rtimes(\mathbf Z/p)^\times$ with its faithful action (conjugation on translations is the cyclotomic character). Its commutator is $C_p$, so the maximal abelian subfield is $K$. For any fixed compatible rational congruences on $q$ including $q\equiv1\bmod p,\ q\equiv3\bmod4$, adjoining their cyclotomic field has intersection with $L$ equal to $K$ once that field contains $K$. Over that cyclotomic field the group of order $p$ therefore remains intact. Chebotarev in the compositum, for the selected congruence and with finitely many ramified primes excluded, gives relative density $1-1/p$ for nonidentity translation Frobenius. At $q\equiv1\bmod p$ this is exactly the non-pth-power condition (the Kummer extension splits iff a pth root of $p$ is present in the residue field). This pays the additional $c\ne0$ requirement at fixed $p$, without asserting a uniform small-$q$ bound or a nonzero trace.

## Remaining gap

For infinitely many ordinary study primes $p$, one needs an actual admissible $q$ for which at least one of the two distinguished traces in (1) is nonzero, or another true usual-Selmer witness. The identities do not supply this. A Frobenius-compatible phase assignment manufactured by interpolation is not the actual norm label, and nonzero values of the kernels at individual division points do not imply the trace. This result is deliberately not counted as completion or as a new successful study prime. Both original goals remain open here. No unreviewed external preprint or RH/GRH consequence is invoked.
