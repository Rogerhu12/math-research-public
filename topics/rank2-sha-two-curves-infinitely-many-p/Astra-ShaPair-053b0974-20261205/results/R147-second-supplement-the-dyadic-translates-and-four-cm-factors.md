# The dyadic translates and the two Artin factors of the completed angular period

Keep the $Q$, the group ring, the two characters $\eta_1=\chi_{\bar\delta}\omega^{-1}$, $\eta_2=\omega$, the one-sided characters $F,S$ and the two-sided character $\Psi$ of the [completed Hecke form](R147-supplement-the-completed-two-column-ray-and-the-full-hecke-form.md). Thus $\delta=11-4i$ and $i=37\bmod\delta$, whereas $\eta_1,\eta_2$ use the residue $i=-37\bmod\bar\delta$. Write $V_d h(z)=h(dz)$, $\lambda_2=1+i$ and let $\mathcal P$ retain $n\equiv1\bmod8$, $137\nmid n$.

## The dyadic component of the actual product

For any of the two assigned ideal characters $\kappa$ define
$$
 A(\kappa)=(1-\kappa(\lambda_2)V_2)\theta_\kappa,\qquad
 D(\kappa)=(2\kappa(\lambda_2)V_8-V_4)\theta_\kappa .
$$
For each of the three ordered pairs in the completed expression one has
$$
 \mathcal P K(\alpha,\gamma)=\mathcal P\bigl[
       \gamma(2)A(\alpha)D(\gamma)+\alpha(2)D(\alpha)A(\gamma)\bigr].
\tag{1}
$$
In fact the equality holds coefficientwise at every $n\equiv1\bmod8$ even before the deletion at 137. In a term of the first placement $n=Na+4Nb$, the first norm is odd and
$$
 \chi_8(Na)=(-1)^{Nb}=2\,1_{\lambda_2\mid b}-1.
$$
The odd first norm is recorded by $A(\alpha)$ and the sign on the second leg by $D(\gamma)$: ideals divisible by $\lambda_2$ contribute an extra factor $\gamma(\lambda_2)$ and a further norm dilation by $2$. This proves the first term and interchange proves the second. It works on each individual Gaussian summand with the same old residue characters and all its designated Euler deletions. Since $Q\equiv1\bmod8$ and $Q\ne137$, $\mathcal P U_Q=U_Q\mathcal P$.

All the dyadic scalars in (1) are explicit. In the universal group ring they are
$$
\begin{array}{c|ccc}
 &F&S&\Psi\\ \hline
 \lambda_2 &[2]&[2^{-1}]&[1]\\
 2 &[4]&[4^{-1}]&[1].
\end{array}
$$
Indeed $(1+i_Q)^2=2i_Q$, $(1-i_Q)^{-2}=(-2i_Q)^{-1}$ and $(1+i_Q)/(1-i_Q)=i_Q$, with $i_Q\in\mu_4$. The old $\eta_2$ values at $\lambda_2,2$ are $\zeta^5,\zeta^{10}$, the $\eta_1$ values are their reciprocals. To check, both rational Legendre values are $+1$, $1+i=101=3^{90}\bmod\bar\delta$, and $2=3^{10}\bmod137$. Each complete assigned $\kappa$ value is the product of its old entry and its ray entry. Consequently the right hand side of (1) involves only vectors in the actual unmodified global automorphic representations of $\theta_\alpha,\theta_\gamma$ before applying $\mathcal P$ to their product. The coefficientwise projection is essential for replacing the left hand side in this way.

## The oriented Hecke character and the rational twisting comparison

For an ideal of $K$ prime to $2$, let $\rho((a))=a$ for its unique generator $a\equiv1\bmod(1+i)^3$. This is the algebraic CM character of $E_1$. The fixed weight-two function-side representation is
$$
 \Pi=\operatorname{AI}_{K/\mathbf Q}(\rho\chi_\delta).
\tag{2}
$$
Here $\chi_\delta((a))$ is $(a\bmod\delta\mid137)$. Formula (2) has the literal R108 eigenvalues: for a split good prime $\ell=a^2+b^2$ with $a+bi$ primary, they are
$$
 (a+bi)(a+37b\mid137)+(a-bi)(a-37b\mid137).
$$
They vanish at odd inert primes. The ray character on the old split factor is on the $\delta$ side, and the choice of primary generator fixes its dyadic phase. At $\ell=5$, the primary generator $-1+2i$ has first and second Legendre signs $+1,-1$, respectively, so that the eigenvalue is $4i$. This is the positive **function** convention in the preceding identities.

Fix any complex group character $\xi$ of $G_Q$. In the following displays the same letters $F,S,\Psi$ denote its character specializations before extending by zero at the specified Euler factors. On ideals away from $Q$, put $u((a))=\xi(a\bmod\bar\pi)$, $v=u^c$, and let $\nu$ be the rational Dirichlet character $t\mapsto\xi(t\bmod Q)$. One has
$$
 F=u^2,\quad S=v^{-2},\quad \Psi=u/v,\qquad
 uv=\nu\circ N,\qquad F=\Psi(\nu\circ N),\quad S=\Psi(\nu\circ N)^{-1}.
\tag{3}
$$
The last two equalities concern the Hecke characters themselves. For example, a character primitive on both places can become trivial at one place after twisting; $F$ and $S$ retain their individual, single-sided deletions in the Fourier identity (1). Therefore, before the dyadic translates, the two weight-one representations in the first completed term are the two in the doubly depleted term twisted by $\nu$ and $\nu^{-1}$, respectively. The second completed term reverses these twists. Their Artin tensor products are canonically isomorphic. The old scalings in (1) fix the three different test vectors.

Writing $r=\omega^c/\omega$, the common four-dimensional Artin representation decomposes as
$$
 \operatorname{Ind}_{K}^{\mathbf Q}(\eta_1\Psi)\otimes
 \operatorname{Ind}_{K}^{\mathbf Q}(\eta_2\Psi)
 =
 \operatorname{Ind}_{K}^{\mathbf Q}(\chi_{\bar\delta}\Psi^2)
 \ \oplus\
 \operatorname{Ind}_{K}^{\mathbf Q}(\chi_{\bar\delta}r).
\tag{4}
$$
This uses the elementary tensor induction identity $\operatorname{Ind}a\otimes\operatorname{Ind}b=\operatorname{Ind}(ab)\oplus\operatorname{Ind}(ab^c)$ and $\Psi^c=\Psi^{-1}$. Here $r$ has exact order $17$ since its two finite ramified factors lie over different places of $137$. Let $\tau=\chi_{137}\circ N=\chi_\delta\chi_{\bar\delta}$. Tensoring the function-side two-dimensional representation (2) with (4) gives the four two-dimensional constituents
$$
 \operatorname{Ind}(\rho\tau\Psi^2),\qquad
 \operatorname{Ind}(\rho\Psi^{-2}),\qquad
 \operatorname{Ind}(\rho\tau r),\qquad
 \operatorname{Ind}(\rho r^{-1}).
\tag{5}
$$
Thus the variable pair has exactly the original quadratic twist $E_{137}$ and the reference $E_1$ with the opposite squared angular ray; the other pair has fixed old order-17 labels. If a Petersson functional is written with the coefficient-conjugate dual instead, replace $\Pi$ by $\bar\Pi$ throughout that convention, interchanging the two $\delta,\bar\delta$ choices in (2). In particular, this does not change the prescribed R108 Hecke direction in the actual modular identity.

The decomposition establishes an equality of representations and hence of the complete Euler-characteristic polynomials with their correct local representations. It neither evaluates the old order-17 special values nor determines a normalized linear trilinear period from its squared modulus. The preceding completed $U_Q$ identity specifies the linear functional on these test vectors. An independent comparison with the marked generalized Jacobian period remains necessary to identify its horizontal scalar.
