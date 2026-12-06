# R138 second supplement. The canonical marked root on the shared unary division polynomial

Let $E=E_{137}$, $A=(0,0)$, $2U_*=P$, $2R_0=T$ and $B=U_*+A$ as in private R355. Let $u$ be its fixed corrected scalar (3), and $D=[B]-[A]$. On each good plus residue field, that result fixes
$$
 C_Q=u^{N/4}F_{N,D}(R_0)/F_{N,D}(O),\qquad
 \operatorname{div}(F_{N,D})=ND,\qquad C_Q^8=Z_Q.
$$
Its choice of the half-points and embedding of $\sqrt2$ may be used here as stated; its proof gives the independence of the resulting canonical $C_Q$. Write $x_1(S)=x_E(S)/137$ for the abscissa on $E_1$ under the quadratic twist. Put
$$
 x_1'=x_1(R_0-A),\quad x_2'=x_1(B),\quad x_3'=x_1(R_0-B),
 \qquad g(X,V)=(X^2-1)^2-VX^2.
$$
These three abscissas and $u$ are fixed over $\mathbf Q(i,\sqrt2)$ before reducing at $Q$. Exclude any additional primes where the indicated fixed differences give the origin or an evaluation has a pole. With the R138 unshifted polynomial $B_\alpha$ and its actual two-isogeny coset $\mathcal V_Q$,
$$
       C_Q=\prod_{v\in\mathcal V_Q}
                u^2\frac{g(x_1',v)g(x_2',v)}{g(x_3',v)}.                    \tag{1}
$$
In particular this evaluates the canonical unpowered root on the same moving polynomial that occurs in the original R138 angular interpolation.

Indeed let $W=W_\alpha$ on $E_1$, transported to $E$ up to a nonzero scalar. Translation permutes its entire rational zero group, so $W(Z-A)/W(Z-B)$ has divisor $ND$. Its ratio at $R_0,O$ is
$$
     \frac{DW(R_0-A)DW(-B)}{DW(R_0-B)DW(-A)} .
$$
Compute invariant derivatives on $E_1$ since their common scaling under the twist cancels. On the full curve the identity $W_\alpha(Z)=s(\alpha Z)\mathcal B_\alpha(x(Z))$ follows from $s=\Sigma/U,\ s^2=1/x$, with $\mathcal B_\alpha(X)=X^{N/2}B_\alpha(1/X^2)$. This is a polynomial because $\deg B_\alpha=N/4$. Its special reduction is $\prod_v g(X,v)$ and in particular $\mathcal B_\alpha(0)=1$. Thus at every finite $\alpha$-kernel point $L$, including $-A=A$, we have $DW_\alpha(L)=\alpha e_\alpha(L)\mathcal B_\alpha(x(L))$ with the actual deck character of the R138 two-isogeny proof. In the four-fold quotient its value is one: $(R_0-A)+(-B)-(R_0-B)-(-A)=O$. The four factors $\alpha$ cancel as well. All $g(x_j',v)$ are nonzero since $W_\alpha$ has a simple zero at the relevant point. Now $|\mathcal V_Q|=N/8$ gives the factor $u^2$ per member, proving (1).

Private R356 realizes the same $C_Q$ by a different fixed map $h\circ[2]$ on $E$ and the complete fibres of its elementary abelian covering; it also pays the ramification factors there. Formula (1) is specifically a specialization of the same $B_\alpha$ seen by the original arithmetic theta values on $E_1[\pi]$. It does not identify the product over this isogeny coset with the positive angular fibre.

## Sources and independent review

The actual marked half and canonical root are from private R355, research commit `c5ea8e32e5821a4444619a60b64ee4bffc9bb861`, proof blob `48e4b35a923957e9f1701738130c3804e636e332`. Its fixed-cover realization is private R356, commit `b49bb4fe603178ee13f779e21ba9c84d86153651`, proof blob `f27a0b704102795df2ad2630676fe7a2908304b8`; those assertions are used as registered and are not re-proved here. The shared polynomial and its even-kernel character are proved in the [first R138 supplement](R138-supplement-the-shared-unary-polynomial-on-the-two-isogeny-coset.md).

The root and the separate global reviewer read this proof in full, including the finite two-torsion evaluation at A, the four signed deck factors, and the exponent u². The global reviewer independently evaluated the displayed product from the R355 points and scalar at Q=313,617,641,881,1201,1217,1249, obtaining respectively 210,4,13,4,183,238,239, in agreement with that canonical root. These checks are not used in place of the proof above or as evidence of the missing all-prime angular comparison.
