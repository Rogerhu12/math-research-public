# Fixed quadratic field in the complete 219 product

Status: proved for the full product of the four-colour formula. The element under the norm depends on the auxiliary prime.

Keep the notation of the four-colour calculation. Fix any representative $L$ among its 48 pure Hurwitz quaternions (positive first coordinate), put $d=219$ and $k_L=\mathbf Q(L)$. Write $\beta=\beta_x$ for the normalized generator. For each representative $J$ define
$$
 w_{\beta,J}=4{\bf1}_{c(J)=h(\beta)}-1,\quad u_J=J+L,\quad
 \xi_{\beta,J}=u_J^{-1}(J\beta+\beta L).
$$
Here $u_J\ne0$. The identities $Ju_J=u_JL$ and $J(J\beta+\beta L)=(J\beta+\beta L)L$ put $\xi_{\beta,J}$ in the fixed imaginary quadratic field $k_L$. Put $J\cdot L=-\operatorname{tr}(JL)/2$, using the reduced trace. Outside the fixed divisors of the positive integers $d+J\cdot L$, one has
$$
 \mathcal B_Q\equiv D_L^{a_Q} N_{k_L/\mathbf Q}(\Xi_{Q,L})\pmod Q,\qquad
 D_L=\prod_J(d+J\cdot L)^{\,4{\bf1}_{c(J)=0}-1},\quad
 \Xi_{Q,L}=\prod_{\beta,J}\xi_{\beta,J}^{\,w_{\beta,J}}.
 \tag{1}
$$
Both $D_L$ and $k_L$ are fixed. The choice of $L$ stays constant as $Q$ varies.

To prove this, write $M_{\beta,J}=-\operatorname{tr}(\bar\beta J\beta L)/2$. At $Q$ write the rank-one matrix of $\beta$ as $v w$, column times row, and its adjugate $\bar\beta$ as $v' x$, where $xv=0$ and $wv'=0$. Then $\operatorname{tr}(\bar\beta J\beta L)=(xJv)(wLv')$. The second scalar is nonzero since $L$ has nonsplit characteristic polynomial; the first scalar is a fixed (per $\beta$) nonzero multiple of $F_J(x)=\det(x;xJ)$ since $v$ is perpendicular to $x$. Thus $M_{\beta,J}$ is a nonzero multiple of $F_J(x)$ independent of $J$ except for the displayed form. The factor disappears under $\sum_J w_{\beta,J}=0$. This proves that $\mathcal B_Q$ is represented by the rational product of the $dQ+M_{\beta,J}$ to the same exponents, with no zero or pole at $Q$. On the other hand
$$
 2(dQ+M_{\beta,J})=N(J\beta+\beta L)=2(d+J\cdot L)N_{k_L/\mathbf Q}(\xi_{\beta,J}).
$$
Using the four exact Hecke counts gives $\sum_\beta w_{\beta,J}=a_Q(4{\bf1}_{c(J)=0}-1)$ and proves (1).

A concrete moving valuation of this natural rational lift can be read without factoring the large rational number. Take $L=13i+7j+k$. When $Q=1069$, the prime $r=234089$ divides exactly one of the integers $dQ+M_{\beta,J}$. In the notation $\beta=(a,b,c,e)$, $J=(A,B,C)$ the unique input is $\beta=(-27,4,-18,0)$, $J=(5,5,-13)$. The factor is $468178=2r$; its weight is $-1$ since $h(\beta)=j$ and $c(J)=0$. Consequently the rational lift has $r$-adic valuation $-1$. For $Q=157$ all factors lie between $1$ and $2dQ<r$, so the same valuation is zero, while $a_{157}=22$. In particular the natural lift does not equal one fixed rational number raised to the varying Hecke eigenvalue. It also carries factors outside the fixed denominators of (1).

For exact reproduction, in the example code of the four-colour calculation, within the loop over $\beta$ and the marks, take scalar part in the quaternion basis and enumerate these hits:

```python
beta = (a,b,c,e)
betabar = (a,-b,-c,-e)
L = (0,13,7,1)
M = -mul((0,A,B,C), mul(mul(beta,L),betabar))[0]
if (219*q+M)%234089 == 0:
    print(beta,(A,B,C),h,mark,219*q+M,4*(mark==h)-1)

```

Since $Q$ is inert in $k_L$, the residue norm is onto $\mathbf F_Q^\times$. Formula (1) by itself places no restriction on the odd-order residue of its moving factor. It does not exclude another representative modulo $Q$ with a more rigid interpretation, nor decide whether $\mathcal B_Q$ can be a $p$th power for every admissible $Q$ with a fixed study prime $p$.

At $Q=313$, $p=13$, $s=25$, the same complete-product code gives the counts $(98,72,72,72)$, $\mathcal B_{313}=103$ and $103^{24}=294\not\equiv1\bmod313$. Here $a_{313}=26$, so the fixed factor $D_L^{a_{313}}$ is itself a thirteenth power. The denominators $d+J\cdot L$ are positive even integers at most 438, hence prime to 313. This isolates a nontrivial contribution from the moving quadratic norm in the actual residue group, independently of the example with a moving global valuation. More generally, for every sufficiently large split $p$ one can specify $z^2=-1$ in R31's Gaussian ray construction, along with its two old signs. Thus $a_Q\equiv0\bmod p$ is compatible with the generic family in arbitrary study characteristic, although the corresponding nonzero norm residues have not been proved in that family for infinitely many $p$.
