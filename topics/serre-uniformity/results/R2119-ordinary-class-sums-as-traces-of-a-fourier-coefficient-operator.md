# Ordinary class sums as exact traces of a Fourier coefficient operator

Let $p>37$, $Q=p^a$ with $a\ge1$, and $f\in S_{p-1}$ of level one over $K=\overline{\mathbf F}_p$. Let $H$ be the Hasse invariant and $R=f/H$. For every $D>0$ with $(-D/p)=1$, take the ordinary trace $t_D(R)$ with imprimitive terms and the effective automorphism weights as in [the ordinary CM trace theorem](R2119-ordinary-cm-traces-from-the-inert-first-lift-kernel.md). Put $A=E_4$, $B=E_6$, $\Delta=(A^3-B^2)/1728$. Let $U_Q$ take the coefficients of indices divisible by $Q$ and divide the indices by $Q$, **without** conjugating coefficients.

**Theorem (proved).** For every even $d\ge2$ the rule $g\mapsto U_Q(fg)$ is an endomorphism of $S_{d+2}$. With $m=(Q-1)/(p-1)$ it has trace
$$
 \begin{aligned}
 \operatorname{Tr}_{S_{d+2}}(g\mapsto U_Q(fg))
    &=\sum_{\substack{i,j\ge1\\4i+6j=d}}
           [A^{(Q-1)i}B^{(Q-1)j}]\ f H^{dm-1}\\
    &=-\frac12\sum_{\substack{s\in\mathbf Z,\ |s|<2\sqrt Q\\p\nmid s}}
                          s^d\,t_{4Q-s^2}(R).                         \tag{1}
 \end{aligned}
$$
Thus vanishing of all split CM traces implies the simultaneous vanishing of these operator traces in every weight and at every positive Frobenius power. This statement applies to arbitrary $f$ under that split trace hypothesis. The bounded split range alone does not furnish the hypothesis.

## 1. The coefficient extraction

Since the expansion of $H$ equals one in the residue field, one may apply $U_Q$ to $(fH^{dm-1})g$, of weight $Qd+2$. On a monomial $\Delta A^uB^v$ of that weight, the answer is
$$
 \begin{cases}
      \Delta A^{(u+1)/Q-1}B^{(v+1)/Q-1},
                     & Q\mid u+1,\ Q\mid v+1,\\
      0,&\text{otherwise}.
 \end{cases}                                                        \tag{2}
$$
Indeed choose any integers $i_0,j_0$ with $4i_0+6j_0=d$. Since $4(u+1)+6(v+1)=Qd$, the exponent pair $(u+1,v+1)$ equals $Q(i_0,j_0)+b(3,-2)$ for some $b\in\mathbf Z$. Put $C=A^3/B^2$ and $\Theta=q\,d/dq$. The Ramanujan identities give
$$
        \Delta A^uB^v=(A^{i_0}B^{j_0})^Q\,C^b\,\Theta\log C/1728 .
$$
Here $\Theta\log C=(\Theta C)/C$ is a logarithmic derivative in characteristic $p$. Since $U_p(\Theta\log C)=\Theta\log C$, a step of $U_p$ on $C^b\Theta\log C$ replaces $b$ by $b/p$ when $p\mid b$ and gives zero otherwise, by differentiating $C^b$ in the other case. The logarithmic derivative identity follows by expanding $C$ as a formal product of powers of $1-q^n$ with integer exponents read modulo $p$ at each step. More explicitly lift $C\in1+q\mathbf F_p[[q]]$ to an integral series with constant one and successively match its coefficients using integer powers of $1-q^n$. Terms with $p\mid n$ have zero logarithmic derivative, and for every other $n$ the divisor indicator $n\mid j$ is unchanged on replacing $j$ by $pj$.

The factor raised to the $Q$th power has coefficients in $\mathbf F_p$ and can be pulled out after all $a$ steps. This proves (2), including for negative $b$. Applying (2) to the basis $\Delta A^{i-1}B^{j-1}$ proves the endomorphism assertion and the first equality in (1).

## 2. Summing short models

Summing $f(A,B) H(A,B)^{dm-1}$ over $A,B\in\mathbf F_Q$ gives exactly the first sum in (1). Indeed each variable contributes $-1$ at a positive multiple of $Q-1$ and zero at every other exponent including zero. The total weight is $d(Q-1)$. The singular locus gives zero by the cusp factor $\Delta$, and the supersingular locus gives zero since $dm-1\ge1$.

These parameters give all short Weierstrass equations with their standard differential, up to the fixed invertible normalizations of weights four and six. For a smooth equation with integral Frobenius trace $s$ we have
$$
                              H(A,B)^m=s\bmod p .
$$
For clarity, write the short equation as $y^2=P(x)$ with $P$ a monic cubic. The coefficient of $x^{p-1}$ in $P(x)^{(p-1)/2}$ is the Hasse invariant in this frame. This follows by applying Cartier to $dx/y=P(x)^{(p-1)/2}dx/y^p$, since only that exponent contributes. The factor two for the standard differential does not change it. Counting points, $s$ reduces to minus the sum over $x\in\mathbf F_Q$ of $P(x)^{(Q-1)/2}$ and hence to its coefficient at $x^{Q-1}$. Factoring this power as the product of the $p^i$th powers of $P(x)^{(p-1)/2}$ gives $H^m$: the least digit must be $p-1$ since the degree of the first factor is below $2p-1$, and then one repeats.

Each $\mathbf F_Q$-isomorphism class occurs with multiplicity $(Q-1)/|\operatorname{Aut}_{\mathbf F_Q}E|$ by scaling. Thus the sum equals
$$
              -\sum_{[E]/\mathbf F_Q\ {\rm ordinary}}
                      \frac{s(E)^d R(j(E))}{|\operatorname{Aut}_{\mathbf F_Q}E|}.
$$

## 3. Multiplicities at trace $s$

Fix $s$ prime to $p$ with $s^2<4Q$. The two roots of $X^2-sX+Q$ generate the same quadratic order, of discriminant $-(4Q-s^2)$ prime to $p$, with $p$ split. Use a fixed embedding at $p$ and denote by $\pi$ the unique root with positive valuation. The ordinary curves of trace $s$ correspond to the CM ideal classes of all orders containing $\mathbf Z[\pi]$, with the indicated geometric reductions. We recall the argument to specify the factor of two.

By ordinary Serre–Tate theory the canonical lift of an ordinary curve lifts all its endomorphisms. A lift preserving an endomorphism with distinct eigenvalues modulo $p$ on the two ordinary factors is necessarily canonical: its Serre–Tate parameter raised to their difference is one, and that difference is a $p$-adic unit. See N. Katz, [*Serre–Tate local moduli* (1981), §2, Theorem 2.1](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf). Apply this to the $Q$-Frobenius, whose action on the differential is zero modulo $p$. Thus its characteristic-zero scalar in the differential embedding is $\pi$, and the CM order contains $\mathbf Z[\pi]$.

Conversely reduce a CM curve of any such order at the chosen place, taking good reduction after extension. Its reduction is ordinary by the split CM reduction theorem. The scalar $\pi$ has norm $Q$ and reduces to a purely inseparable endomorphism. Indeed the two idempotents of $\mathbf Z_p[\pi]\simeq\mathbf Z_p\times\mathbf Z_p$ split the ordinary $p$-divisible group into the connected and étale parts. The action on the connected part is the root divisible by $p$, by the differential, and the étale action is a unit. The kernel thus has full connected degree $Q$. Consequently this endomorphism is the relative $Q$-Frobenius followed by an isomorphism. That isomorphism specifies the $\mathbf F_Q$-form by finite-field descent. Indeed all the data are defined over some finite extension. Iterating through its degree gives an automorphism, and after further iteration it becomes the identity since the automorphism group is finite. The descended curve has trace $s$.

These constructions are inverse by uniqueness of the canonical lift, since the reduced CM pair lifts with its distinguished scalar. In particular an isomorphism commuting with Frobenius is an isomorphism of the descended forms. Every geometric automorphism commutes with this Frobenius by commutativity of the ordinary endomorphism ring, and the unit group is preserved by canonical lifting. For each order the complex CM classes are the proper classes of primitive forms of its discriminant. Summing over the overorders is exactly inclusion of the imprimitive forms of discriminant $-(4Q-s^2)$, since their contents give the corresponding indices. The automorphism order is $2w_Q$ in the effective convention for individual quadratic forms. Thus for fixed $s$ the sum of $R/|\operatorname{Aut}|$ is $t_{4Q-s^2}(R)/2$. Ordinary curves have $p\nmid s$ and equality in the Hasse bound is excluded. This finishes (1).
