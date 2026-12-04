# R19. Finite-depth Hurwitz neighbors compute every jet of the original joint period

**Status. Proved intermediate result.** On the mixed auxiliary family of [R17](R17-single-genus-period-for-both-original-point-operators.md) the following finite neighbor sums give the *entire* scalar $P_\eta/P_3\bmod(\zeta_p-1)^r$. In particular they compute the previously missing corrections from the varying global evaluation. The study primes with nonzero second or third scalar have not been shown to be infinite.

## The compact chart and rational neighbors

Use [previous R31 §§4–6](../../Astra-ShaPair-371d49f5-20261204/results/R31-the-original-first-coefficient-as-a-marked-definite-toric-jet.md) and this session's R17. Write $\varpi=\zeta_p-1$ and $\mathcal O$ for the Hurwitz order. The study prime $p$ is sufficiently large and Gaussian split, $Q=1\bmod4p$ and the two residual uniformizer eigenvalues are distinct. The actual $\Pi_{\nu,Q}$ is the normalized induction of two characters with restrictions to integral units $\nu^{-1},\nu$ of order $p$. Its conductor is $Q^2$, since both characters have conductor exponent one. The single-axis CM form in R18 has a different conductor. Take $A,B$ equal to the actual characteristic-zero uniformizer values of the inducing characters multiplied respectively by $Q^{-1/2},Q^{1/2}$ as in R31(7), including the unramified parts of the original Gaussian ray character. All three of $A,B,B-A$ are units by the generic condition.

Use a local coefficient ring $\mathscr O_0$ with uniformizer $\varpi$. Indeed the old dyadic representation and its fixed algebraic vectors are defined over a fixed number field unramified at all sufficiently large $p$. The values on a uniformizer of the Gaussian inducing character are Gaussian numbers up to fixed finite factors, order-$p$ ray factors and half powers of $Q$. A square root of $Q$ belongs to $\mathbf Q_p$ by Hensel. Thus an unramified extension of $\mathbf Q_p$ followed by adjoining $\zeta_p$ suffices. Use a fixed stable lattice for $W$, which has compact-mod-center image and trivial central character. The prime exclusions cover its fixed denominators. The global primitive JL realization can require a further valuation ring $\mathscr O'$. The divisions below are on local vectors over $\mathscr O_0$.

Represent a projective row $x$ uniquely as $r(x)=(u,1)$, $u\in\mathbf Z_Q$, or $(1,v)$, $v\in Q\mathbf Z_Q$. Let $f_\nu$ have value one on these representatives; extend its value on primitive rows by $\nu(c)^2$ on multiplying by a unit $c$. This section reduces to the old spherical section and has a nontrivial compact character cocycle in characteristic zero. Depth-$j$ balls are the fibres over $\mathbf P^1(\mathbf Z/Q^j)$, with a single depth-zero root. A test has depth at most $j\ge1$ if its chart values are constant on those fibres.

For each depth-$j$ ball $D$ choose an integral quaternion $b_D$ of norm $Q^j$ with primitive left kernel $D$ modulo $Q^j$. To do this prescribe at $Q$ the right ideal of matrices whose two columns are annihilated by a primitive row for $D$ modulo $Q^j$, and use the whole order at other primes. These conditions define an integral right ideal of index $Q^{2j}$ since the column lattice has elementary divisors $1,Q^j$. Hurwitz norm-Euclideanity, proved in R31 §4, gives a generator of norm $Q^j$ which is a unit at all other primes. Set $b_{\rm root}=1$. For $g\in\Gamma=\mathcal O[1/2]^\times/\mathbf Z[1/2]^\times$ choose norm-one or norm-two representatives.

For $t=\min_i v_Q((r(x)b_Dg)_i)$ one has $0\le t\le j$, independent of $g$. Indeed the elementary divisors show that the primitive annihilator modulo $Q^i$ is precisely the depth-$i$ ancestor of $D$ for each $1\le i\le j$. Thus $t$ is the common prefix length with $D$, capped at $j$. Write $\det(b_Dg)=Q^j\delta$ and $r(x)b_Dg=Q^t c\,r(x')$ with units $c,\delta$. The normalized Iwasawa action gives
$$
 (I_\nu((b_Dg)_Q)f_\nu)(r(x))=A^{j-t}B^t\,\nu(c^2/\delta).             \tag{1}
$$
Indeed the second diagonal is $Q^t c$, the first is $Q^{j-t}\delta/c$ and the modulus is included in $A,B$. The same formula holds for $j=0$. The value of $t$, the chart for $x'$, and $c\bmod Q$ are determined by $r(x)\bmod Q^{j+1}$. Hence (1) has depth at most $j+1$.

## An integral one-layer identity

Put $\mathcal F_D=|\Gamma|^{-1}\sum_g I_\nu((b_Dg)_Q)f_\nu$. Its chart reduction is the reduction of $C_D(x)=A^{j-t}B^t$. For the parent $D^-$ of a depth-$j$ ball, $j\ge1$, the common-prefix formula gives the exact step identity
$$
 C_D-A C_{D^-}=H_j{\bf1}_D,\qquad H_j=B^{j-1}(B-A).
$$
For $x\notin D$ the two common-prefix lengths agree, and on $D$ they are $j,j-1$. Both $H_j$ and $|\Gamma|=24$ are units.

Let $\xi$ be a depth-$d$ integral $W$-valued test with chart values $\xi_D$ on depth-$d$ balls, $d\ge1$. Define
$$
 S_d(\xi)=\sum_D \xi_D\otimes(\mathcal F_D-A\mathcal F_{D^-})/H_d,
 \qquad R_d(\xi)=(\xi-S_d(\xi))/\varpi.                                \tag{2}
$$
The reductions of $\xi$ and $S_d(\xi)$ agree at every row by the step identity; (1) gives depth at most $d+1$ for their difference. Therefore the exact division in (2) gives an integral depth-$(d+1)$ test in $\mathscr O_0$.

Let $L_\nu$ denote identity evaluation in the primitive global JL realization of R31. For $h=b_Dg$ its finite components away from $2,Q$ are integral units and the fixed local inputs at those places are spherical. Its real component acts trivially in weight zero. Its rational principal adele acts on identity evaluation as the identity by left $B^\times(\mathbf Q)$ invariance; the central character is trivial. Equivariance, with $W(h_2^{-1})w$ as dyadic input, therefore gives
$$
 L_\nu(w\otimes I_\nu(h_Q)f_\nu)
       =L_\nu(W(h_2^{-1})w\otimes f_\nu).                              \tag{3}
$$
The same realization occurs on both sides.

Let $e_\Gamma=|\Gamma|^{-1}\sum_g W(g_2)$, and take $w_0\in W^\Gamma$ with $\phi_0(w_0)=1$ for the old invariant functional of R31. After the fixed prime exclusions the invariant lattice is $\mathscr O_0 w_0$ by the old multiplicity-one argument and averaging. Form
$$
 C_d(\xi)=e_\Gamma\sum_D
  \bigl(W(b_{D,2}^{-1})-A W(b_{D^-,2}^{-1})\bigr)\xi_D/H_d,
 \qquad c_d(\xi)=\phi_0(C_d(\xi)).
$$
Then $C_d(\xi)=c_d(\xi)w_0$. Since $(b_Dg)^{-1}=g^{-1}b_D^{-1}$, (3) gives $L_\nu(S_d(\xi))=c_d(\xi)u_\nu$, where $u_\nu=L_\nu(w_0\otimes f_\nu)$. R31 §5 gives its reduction modulo the maximal ideal of $\mathscr O'$ as the nonzero scalar $c_Q\bar\phi_0(w_0)$ because $\bar f_\nu$ is spherical. Hence $u_\nu$ is a unit. The primitive normalization ensures $\ell_\nu=L_\nu/u_\nu$ is integral on every local lattice vector. The resulting exact identity is
$$
       \ell_\nu(\xi)=c_d(\xi)+\varpi\,\ell_\nu(R_d(\xi)).                \tag{4}
$$
It uses no uniformizer assertion over $\mathscr O'$.

## Scalar jets and carries

Set $\xi_0=\xi$ and $\xi_{h+1}=R_{d+h}(\xi_h)$. Iteration yields the finite congruence
$$
 \ell_\nu(\xi)\equiv\sum_{h=0}^{r-1}\varpi^h c_{d+h}(\xi_h)
                                  \pmod{\varpi^r\mathscr O'}.           \tag{5}
$$
The last error is $\varpi^r$ times an integral evaluation. Only norms through $Q^{d+r-1}$ occur. Apply (5) separately to the true depth-one class sums $T_\eta,T_3$ of R17 and old R31. Dividing the two expansions computes $P_\eta/P_3$ completely modulo $\varpi^r$ since $P_3$ is a unit by R31 §6 and $u_\nu$ cancels. Thus this procedure requires neither a global JL eigenvector nor a chosen identification between $u_\nu$ and $P_3$. For valuation both are units.

R17 proves the whole test $T_\eta$ has zero specialization before applying the varying functional; hence $\xi=T_\eta/\varpi$ is integral of depth one. Put $a_0=c_1(\xi)$, $a_1=c_2(R_1\xi)$ and $a_2=c_3(R_2R_1\xi)$. Then
$$
       P_\eta/u_\nu\equiv\varpi a_0+\varpi^2a_1+\varpi^3a_2
                                     \pmod{\varpi^4\mathscr O'}.        \tag{6}
$$
The unconditional $v_\varpi(P_\eta)\ge2$ in R17 implies $a_0\in\varpi\mathscr O_0$ by restriction of valuations. For $s_2=a_0/\varpi+a_1$ the valuation is two exactly when $\bar s_2\ne0$. When $\bar s_2=0$, take $s_3=s_2/\varpi+a_2$; the valuation is three exactly when $\bar s_3\ne0$. The displayed divisions include all carries, including the first and second changes of the functional on the lower-order parts of the test. Either nonzero test proves finiteness of at least one of the original two usual primary groups at that study prime by R17.

## The deepest digit in the full pairing

The only variation of $\mathcal F_{D'}$ over the depth-$d$ ball $D$ for $D'$ of depth $d$ is for $D'=D$: for the others $t<d$ in (1), requiring only $t+1\le d$ digits. For two children $x,y$ of $D$ the variation $R_d(\xi)(x)-R_d(\xi)(y)$ is consequently $\xi_D$ multiplied by
$$
 -\frac{B^d}{\varpi H_d|\Gamma|}\sum_{g\in\Gamma}
  \big(\nu(c_g(x)^2/\delta_g)-\nu(c_g(y)^2/\delta_g)\big),             \tag{7}
$$
where $c_g,\delta_g$ are as in (1) for $b_D g$. This is an identity for the characteristic-zero divided test: all parent terms and all other balls cancel. The projected scalar subsequently uses $\phi_0 W(b_{D',2}^{-1})$ at each child $D'$. Isolating a pole or a nonzero row in a single term of (7) does not account for that complete neighbor sum.