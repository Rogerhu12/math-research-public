# Polynomial and supersingular matrices for the ordinary CM moment tests

Use the notation of [the marked parity theorem](R2119-recover-all-ordinary-cm-traces-by-level-two-markings.md). In particular $p>37$, $Q=p^a$ with $a\ge1$, $r=(Q-1)/(p-1)$, $h=(p-1)/2$, and the ordered roots on the marked line give $L=e_2-e_1$, $X=(e_3-e_1)/L$. Write $f\in S_{p-1}$ at level one and $R=f/H$ where $H$ is the Hasse invariant. Assume $R(0)=R(1728)=0$ in the original elliptic invariant. In the $X$ coordinate write
$$
                      f=L^h F(X),\qquad H=L^h D(X).
$$
Thus $F,D$ are polynomials over the coefficient field, $D$ is over $\mathbf F_p$ of degree $h$ with simple roots precisely the marked supersingular points, and $F$ has degree at most $h-2$. Indeed $L$ has a simple zero at the cusp $X=\infty$ and no others, $H$ is a unit there, and the unmarked cusp form has order at least two in the marked cusp parameter.

**Theorem (proved).** For even $k=2m+2\ge4$ use the basis of $S_k(2)$
$$
                 g_j=L^m X^j \Theta X,\qquad 0\le j\le m-2,
                 \qquad \Theta X=dX/d\tau
$$
in the Kodaira–Spencer notation of the marked parity theorem. Then the mixed operator $\mathcal U_{Q,f}(g)=U_Q(fg)$ has matrix
$$
      \boxed{\quad (\mathcal U_{Q,f})_{ij}
                    =[X^{Q(i+1)-1-j}]\ F(X)D(X)^{2mr-1}.\quad}     \tag{1}
$$
In particular the simultaneous vanishing of all split CM traces is equivalent to the vanishing of the ordinary matrix traces of (1) times the matrices of $B_{n,\epsilon}$ of that theorem, for $k=4,6,\ldots,p+1$, both parities, and $Q,n$ as in that theorem. One may use the finite bound on $nQ/p$ from [the level-four moment theorem](R2119-two-level-four-moment-forms-test-all-ordinary-cm-traces.md). These trace identities are therefore necessary under the inert first-lift hypothesis for sufficiently large $p$ by [the split trace theorem](R2119-all-split-cm-traces-vanish-under-the-inert-first-lift-hypothesis.md).

In weight $p+1$ all traces in this test also have a formula involving only differences of marked supersingular parameters and matrices of counts of tame quotients. Put $\mathscr S=\{x:D(x)=0\}$ and
$$
               c_x=F(x)/D'(x),\qquad
               \mathcal R(X)=R(J(X))=F(X)/D(X)
                         =\sum_{x\in\mathscr S}\frac{c_x}{X-x}.
$$
For $x,y\in\mathscr S$ let $B_{n,\epsilon}(x,y)$ count the kernels and target markings in the marked parity theorem (1) from the marked curve $x$ to $y$, with no $1/n$ factor. Put $(\Phi v)_{x^p}=v_x$, with no Frobenius on the coefficients of $v$, and write $M=B_{n,\epsilon}\Phi^a$ in the count-matrix convention. Then
$$
      \boxed{\quad \operatorname{Tr}_{S_{p+1}(2)}
                      (\mathcal U_{Q,f} B_{n,\epsilon})
            =\sum_{x\in\mathscr S} c_x
                        \sum_{y\ne x}\frac{M_{yx}-M_{yy}}{x-y} .\quad}       \tag{2}
$$
For $n$ prime to $p$ the left side is $-3$ times the corresponding ordinary CM sum in weight $p+1$. No diagonalization or irreducibility of the Hecke modules is used.

## 1. Cartier coefficient extraction

The basis differs by a common scalar from the marked polynomial basis. Indeed $\Theta X$ is a nonzero scalar times $L X(X-1)$. To check this, $dX$ has no zeros on the open marked line, with a double pole at infinity. In the logarithmic differential trivialization at a cusp the coefficient therefore has orders $1,1,-1$ at $0,1,\infty$, exactly the orders of $L X(X-1)$. The scalar is in $\mathbf F_p^\times$ by the Tate expansions.

Write $g=L^m P(X)\Theta X$ with $\deg P\le m-2$. The input differential in the Cartier construction of §1 of the marked parity theorem is exactly
$$
  f H^{2mr-1}g L^{-mQ}d\tau
                           =F(X)D(X)^{2mr-1}P(X)\,dX ,
$$
since $2hmr=m(Q-1)$. In particular the coefficient is polynomial. The linear Cartier extraction on polynomial differentials takes the coefficient of $X^{Q(i+1)-1}$ to that of $X^i$. Its output multiplied by $L^m$ is the required modular form under Kodaira–Spencer. This proves (1), including the empty basis in weight four. The equivalence follows from the marked parity theorem. For the finite test it suffices that $nQ/p\le k/2$ in each weight, by the two level-four moment forms and their order bound.

## 2. Simple residues in weight $p+1$

Now $m=h$. The map $g\mapsto(g/H)d\tau$ identifies $S_{p+1}(2)$ with the rational differentials
$$
            \frac{P(X)}{D(X)}dX=
                 \sum_{x\in\mathscr S} v_x\frac{dX}{X-x},
               \qquad \sum_{x\in\mathscr S} v_x=0 .
$$
Indeed $\deg P\le h-2$ gives precisely the regularity condition at infinity. This is a vector space of residue columns $v$ with sum zero. On this space the tame operator $B_{n,\epsilon}$ has matrix $B_{n,\epsilon}(x,y)$ as stated. On a normalized quotient, $H(y)=H(x)$ and the target differential pulls back in the Kodaira–Spencer frame with factor $1/n$. Thus each normalized summand is the pullback of the indicated meromorphic differential. The two maps on the open marked correspondence are étale, so the residue in each summand is the target residue. Summing gives the count rule, which in particular preserves the sum-zero condition.

For $m=h$ the polynomial in §1 is $F D^{Q-2}P$. Moving the factor $D^Q$ through Cartier gives
$$
       \frac{\mathcal U_{Q,f}g}{H}d\tau
           =\mathcal C_Q\left(\mathcal R(X)
                                    \frac{P(X)}{D(X)}dX\right),     \tag{3}
$$
where $\mathcal C_Q$ is linear on coefficients and sends the logarithmic differential $dX/(X-x)$ to $dX/(X-x^Q)$. The latter identity follows by expanding at infinity and extracting exponents, also when $x$ is not rational over $\mathbf F_p$. A double pole with constant numerator has zero image since its differential is exact. The product in (3) has no polynomial part, so the output is specified by the simple-pole coefficients, sent to the conjugate indices. Equivalently
$$
       \mathcal U_{Q,f}=\Phi^a A_c,\qquad
       (A_c v)_x=\sum_{y\ne x}\frac{c_y v_x+c_x v_y}{x-y}.
$$
The same displayed formula defines $A_c$ on the whole column space with image in the sum-zero space, by cancellation of each unordered pair. Cyclically moving $\Phi^a$ in the trace thus gives the trace of $A_c M$ on the whole column space. Expanding its diagonal and exchanging $x,y$ in the first sum gives (2).
