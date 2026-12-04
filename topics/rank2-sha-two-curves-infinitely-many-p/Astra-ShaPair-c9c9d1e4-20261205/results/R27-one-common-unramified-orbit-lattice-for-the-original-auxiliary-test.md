# R27. One common unramified local orbit lattice for the original auxiliary test

**Proved intermediate result.** For every sufficiently large regular split study prime $p$ there is a positive-density subfamily of the R23/R26 auxiliary primes on which the exact $p$-adic valuation of the original primitive central-value ratio measures the index of the conjugates of one algebraic number in a single fixed trace-zero local lattice. The original positive characteristic test asks if the smallest possible index $p$ occurs. The entire tower of powers of this same tame auxiliary prime, with its order-$p$ character inflated from level one, gives the identical lattice.

## Exact global descent of the angular blocks

Use [R26](R26-the-original-tame-second-residue-on-both-auxiliary-torsion-directions-of-the-fixed-robert-unit.md) and [R23](R23-a-single-horizontal-central-value-for-the-original-first-residue.md). Put $K=\mathbf Q(i)$, $d=219$, $\delta=-1+i$, the arithmetic differential on $E_1:y^2=x^3-x$ and $f=\partial\log R_{219}$ from R26. Define the rational function
$$
                       F=\delta f/\sqrt d\in K(E_1).
$$
Indeed an element of $G_K$ sends $R_d$ to $R_d$ or its inverse according to its action on $\sqrt d$, by the [old complete unit](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). This proves the field assertion. For complex conjugation $c$, the old marking $P_b=\Omega(1+\bar\lambda_0b)/(d\bar\lambda_0)$, $\lambda_0=(1+i)^3$, has $\{\bar P_b\}=\{[i]P_b\}$ with the same weights. In fact $\bar\lambda_0/\lambda_0=i$, the two dyadic ideals agree, and the odd residues are permuted without changing their Jacobi symbols. Since $v=y/x$ obeys $v([i]Z)=-i\,v(Z)$ and $f$ is even, the old marking formula $f=2\sum\gamma_b v(\cdot+P_b)$ gives $f^c(P)=-i f([i]P)$. As $\bar\delta=i\delta$, this proves
$$
                             F^c(P)=F([i]P).                         \tag{1}
$$

Fix $Q$ in the R26 ray and put, in characteristic zero,
$$
                  A_j=\sum_{d_Q(u)=j} F(P_u),\qquad j\in\mathbf F_p. \tag{2}
$$
Here $P_u=[\Omega u/Q]$, $u$ runs through $(O_K/Q)^\times$ and $d_Q(u)=\operatorname{ind}_Q((u/\bar u)\bmod\pi_Q)$. A Gaussian unit or rational scalar has image zero. For $\sigma\in G_K$ let $t_\sigma$ be the multiplicative scalar of its action on $E_1[Q]$. Then $\sigma A_j=A_{j+d_Q(t_\sigma)}$. The character $d_Q\circ t$ is surjective: the CM character on an odd ideal coprime to $Q$ is its primary generator, and every given unit residue modulo $Q$ is attained by a primary Gaussian generator prime to $Q$. The kernel defines the unique degree-$p$ subfield $L_Q/K$ of the ring class field of conductor $Q$. Indeed the ring class group, since $K$ has class number one, is
$$
              (O_K/Q)^\times/\big(\mathbf F_Q^\times O_K^\times\big)
                   \simeq\mathbf F_Q^\times/\{\pm1\},
$$
under the ratio of split coordinates, and $d_Q$ is the order-$p$ quotient. Complex conjugation inverts this quotient. Equation (1) and $d_Q(i)=0$ give $cA_j=A_{-j}$. Thus all $A_j$ are in $L_Q$, and $A_0$ is in the degree-$p$ subfield of the dihedral extension $L_Q/\mathbf Q$ fixed by $c$. We only assert integrality at the study primes, as proved for the individual values in R26.

The unweighted trace is zero in characteristic zero by R26. With its matched character convention, $M=4dQ$, and $\varpi=\zeta_p-1$, its whole primitive-value equality reads
$$
   \sum_{j\in\mathbf F_p}\zeta_p^{-j}A_j
            =-\frac{4M}{\sqrt d}\,\frac{L(g\otimes\kappa,1)}{\Omega}.
                                                                        \tag{3}
$$
In particular the valuation of this resolvent equals $v_\varpi(R_{\nu,Q})$: R26 proved $L(f^\#,1)/\Omega$ a $p$-unit on exactly this ray.

## Additional positive-density Frobenius condition

Fix a split study prime $p$ outside R23's fixed exceptions and a place $\mathfrak p\mid p$ of $K$. Let $a=\lambda(\mathfrak p)$ be its primary generator, so the arithmetic Frobenius at $\mathfrak p$ acts on $E_1[Q]$ as $[a]$. The CM convention interchanging the two study places replaces $a/\bar a$ by its inverse. Put $b=a/\bar a$. Impose the single extra requirement that $b\bmod\pi_Q$ is not a $p$-th power. Then $k=d_Q(a)\ne0$.

This can be imposed simultaneously with the R26 Gaussian ray choice, $Q=1\bmod p$ and $\nu(2)=1$. In detail, set $K'=K(\mu_p)$. The two Kummer classes $b,2$ in $K'^\times/K'^{\times p}$ are independent. The valuations of $b$ at primes over $\mathfrak p,\bar{\mathfrak p}$ are $\pm(p-1)$, and those of $2$ there are zero. Its valuation over $2$ is nonzero modulo $p$ (the extension $\mathbf Q(\mu_p)/\mathbf Q$ is unramified at $2$ and $v_{(1+i)}(2)=2$). Thus the Kummer group over $K'$ is $\mathbf F_p^2$. The group $\operatorname{Gal}(K'/K)$ acts on both factors by the cyclotomic character since both radicands are in $K$. Its nontrivial scalars generate the full Kummer kernel by commutators. Consequently the intersection of the Kummer compositum with an abelian extension of $K$ containing $K'$ is exactly $K'$. Take the abelian ray field recording the chosen regular primary residue modulo $p$, the fixed dyadic and odd quadratic conditions, and enlarge it by $K'$ if necessary. The prescribed ray element fixes $K'$ since $Q=1\bmod p$. It can therefore be paired with Kummer Frobenius trivial on $\sqrt[p]2$ and nontrivial on $\sqrt[p]b$. Chebotarev over $K$ gives positive density. Degree-two primes of $K/\mathbf Q$ have density zero among its prime ideals, so this also yields a positive-density set of degree-one primes and of their underlying rational primes. Conjugating the selected prime does not change the two power-residue requirements. These steps use only the fixed Gaussian ray conditions of R23/R26.

## Integral orbit index and the top Jordan coefficient

On this subfamily, $L_Q/K$ is unramified at $\mathfrak p$, and arithmetic Frobenius acts as the generator $A_j\mapsto A_{j+k}$. In particular its completion is the unique unramified degree-$p$ extension of $\mathbf Q_p$, common to *all* these $Q$ in a fixed $\overline{\mathbf Q}_p$. Write $\mathcal O$ for its integer ring, $\sigma$ for arithmetic Frobenius, and set
$$
 \mathcal O^0=\ker\operatorname{Tr}_{\mathcal O/\mathbf Z_p},\qquad
 W_Q=\mathbf Z_p[\sigma]A_0\subset\mathcal O^0.
$$
If the value in (3) is nonzero, then
$$
   \boxed{\quad[\mathcal O^0:W_Q]=p^{v_\varpi(R_{\nu,Q})-1}.\quad}     \tag{4}
$$
If the value vanishes, $A_0=0$ and $W_Q=0$. Hence the original angular residue is nonzero exactly when this index is $p$. In all cases $A_0\in(\sigma-1)^2\mathcal O$; the original test is exactly $A_0\notin(\sigma-1)^3\mathcal O$.

For the proof choose an integral normal basis $B$ with $\operatorname{Tr} B=1$: lift a normal element of the finite residue extension, whose trace must be nonzero, and rescale by its unit trace. Write $A_0=X(\sigma)B$ with $X\in\mathbf Z_p[T]$, $\deg X<p$. The trace is $X(1)=0$. The group-ring identification extends to
$$
 \mathcal O^0\xrightarrow{\ \sim\ }\mathbf Z_p[\zeta_p],\qquad
      (\sigma-1)G(\sigma)B\longmapsto G(\zeta_p).
$$
It follows either from the integral augmentation kernel, or directly because the annihilator of $\sigma-1$ in the cyclic group ring is generated by $1+\cdots+\sigma^{p-1}$. Under this identification $W_Q$ corresponds to the ideal generated by $X(\zeta_p)/(\zeta_p-1)$. The equality
$$
 \sum_{j=0}^{p-1}\zeta_p^{-kj}\sigma^j A_0
       =X(\zeta_p^k)\sum_{j=0}^{p-1}\zeta_p^{-kj}\sigma^j B
$$
has left side (3), and the last factor is a unit since its residue is $\operatorname{Tr} B=1$. Since $k\ne0$, $X(\zeta_p^k)$ has the same normalized valuation as $X(\zeta_p)$. This proves (4). If the resolvent is zero then $X$ is divisible by $\Phi_p$ and $T-1$, so its degree bound gives $X=0$. The final two assertions follow from R23's lower bound $v_\varpi R\ge2$ and its equality criterion.

The finite-field form is also explicit. Now write $\Delta=\sigma-1$, $\sigma(x)=x^p$ on $\mathbf F_{p^p}$, and reduce $A=A_0$. R26's zeroth and first moments give $\sum\sigma^j A=\sum j\sigma^j A=0$. In $\mathbf F_p[T]$ the corresponding polynomials are $(T-1)^{p-1}$ and $-T(T-1)^{p-2}$. The second-moment polynomial is $2T^2(T-1)^{p-3}-T(T-1)^{p-2}$, obtained by applying $(T\,d/dT)^2$ to $(T-1)^{p-1}$. Thus
$$
        \Delta^{p-2} A=0,\qquad
        \operatorname{ind}_Q(\mathcal B_Q)\ne0
            \ \Longleftrightarrow\ \Delta^{p-3} A\ne0.                \tag{5}
$$
The actual moment for the specified index is $2k^2\sigma^2\Delta^{p-3} A$. Choose once for this study prime an Artin--Schreier generator $w$ with $w^p-w=1$. All the $A_0\bmod p$, for varying $Q$ on the subfamily, belong to $\mathbf F_p[w]_{\le p-3}$. Formula (5) asks if one reaches degree exactly $p-3$, since finite difference lowers degree by one with nonzero leading multiplier in degrees less than $p$.

## The positive-depth tower with the tame character fixed

At level $Q^n$, form (2) with $P_u^{(n)}=[\Omega u/Q^n]$ for $u\in(O_K/Q^n)^\times$ and $d_Q(u\bmod Q)$. Denote the resulting orbit sums by $A_{j,n}$. The preimages of $P_v$ under $[Q^{n-1}]$ for each unit $v\bmod Q$ comprise precisely its unit lifts, all with the same angular index. The old norm identity is $\operatorname{Norm}_{[Q^{n-1}]}R_{219}=R_{219}$ since $Q$ is primary and $N(Q^{n-1})$ is a square. Trace of its logarithmic derivative in the arithmetically normalized differential therefore gives
$$
                         A_{j,n}=Q^{\,n-1} A_{j,1}.                    \tag{6}
$$
The rational integer factor is a $p$-unit, and is $1\bmod p$. Thus every one of these old tame levels gives exactly the same integral lattice $W_Q$ and the same reduced $A$. Indeed every order-$p$ character of the local units at $Q$ is trivial on the pro-$Q$ principal units. Characters of nontrivial higher conductor in the tower change the weight and do not occur in (6). The open question remains whether the specific algebraic periods in (2) achieve the final Jordan coefficient of (5) as $Q$ varies, for infinitely many study primes.