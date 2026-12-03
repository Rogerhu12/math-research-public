# R27 supplement — Support and control at the original augmentation

状态：已证明（中间结论）。采用[R27](R27-two-common-fixed-weight-one-forms-and-the-original-kato-scalars.md)的同一原曲线与指定类。

In Castella §6.3 let $R=(\Lambda[1/p])_{(S)}$, let $k=R/S$, let $M$ denote the compact reversed Selmer module on the diagonal line, and let $X$ denote the discrete dual in (6.5). Both have generic rank one. Write $z$ for the specified projection of the big diagonal class and $L_{\rm aux}$ for the other Katz factor of (6.7). In R27, $L_{\rm aux}(0)\ne 0$ in characteristic zero on **each** row.

Equation (6.6) uses the discrete control isomorphism $r^*$, together with conjugation and the central rational comparison. It identifies the rational dimension $t$ of the central reversed group with $\dim_k X_R/SX_R$. The elementary divisor theorem over the DVR $R$ gives
$$
 t=1\ \Longleftrightarrow\ (X_R)_{\rm tors}=0.
$$
Equation (6.7) and $L_{\rm aux}\in R^\times$ give
$$
(X_R)_{\rm tors}=0\ \Longleftrightarrow\ M_R/Rz=0.
$$
The module $M_R$ is free of rank one. Indeed its $S$-torsion vanishes by the degree-zero global cohomology exact sequence, since $H^0(K,V_{\psi_d})=0$. Therefore Nakayama identifies the condition on the right with $z\bmod S\ne0$ in $M_R/SM_R$.

It suffices that the map from $M_R/SM_R$ to the central compact reversed group is **injective**. If $m\in M_R$ has zero global specialization then $m=Sx$ in global $H^1_R$. The strict restriction of $x$ vanishes, since the corresponding local $H^1_R[S]$ is a quotient of $H^0(K_{\mathfrak p},V_{\psi_d})=0$. The same argument applies at the finitely many primes at which the Selmer convention imposes a zero restriction. Their rational invariants vanish because the local elliptic torsion is finite. The other $p$-adic prime is relaxed. Hence $x\in M_R$, proving injectivity. The image of $z\bmod S$ is Castella's actual $\kappa_{d,p}$, with the normalization of Definition 6.1.2. This proves the equivalence (6.8) using only the support of the torsion module. Lemma 6.2.2 puts $t=s_d-1$ in our case, since a fixed nontorsion rational point has nonzero localization.

The word “isomorphisms” for the compact map in Proposition 6.2.1 would give additional surjectivity that is unnecessary here. Nor does (6.7) by itself identify the length of an $S$-primary module with the dimension of its reduction modulo $S$. For instance $R/S^2$ has length two and one-dimensional reduction. The equivalences above use neither claim.

A fixed Hecke operator separates the two weight-two rows of R27. Choose the two auxiliary primes distinct from $5$. Then $a_5(f_{219})=-a_5(f_{137})$ since $(30003/5)=-1$. Put $a=a_5(f_{137})$. The two summands in its CM formula cannot cancel: their ratio is a root of unity times a Gaussian prime over $5$ divided by its conjugate (up to inversion), whose divisor is nonzero. On the direct sum of the two eigensystems $(1\pm T_5/a)/2$ are integral projectors away from the prime divisors of the fixed nonzero algebraic integer $2a$. After restricting to $F=\mathbf Q(\sqrt{30003})$, the twist isomorphism identifies the two underlying linear representations; the two rational restrictions in $H^1(F,V_pE_{137})$ occupy the $+$ and $-$ eigenspaces of ${\rm Gal}(F/\mathbf Q)$. These are exact decompositions for the actual fixed tame data. They do not provide the missing common nonvanishing across study primes.


Source: F. Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, §6.1–6.3, especially (6.6)–(6.8), [author text](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). The local conditions and all classes here remain those of that construction.
