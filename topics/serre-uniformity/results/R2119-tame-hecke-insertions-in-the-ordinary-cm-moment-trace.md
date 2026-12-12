# The mixed Fourier and tame Hecke trace is an ordinary CM moment

Use [the ordinary moment theorem](R2119-ordinary-class-sums-as-traces-of-a-fourier-coefficient-operator.md): $p>37$, $Q=p^a$ with $a\ge1$, $K=\overline{\mathbf F}_p$, $f\in S_{p-1}$, $H$ the Hasse invariant and $R=f/H$. Assume
$$
                              R(0)=R(1728)=0 ,
$$
as holds in [the elliptic-point theorem](R2119-the-first-lift-trace-kernel-vanishes-at-both-elliptic-invariants.md). Let $k=d+2$ with $d\ge2$ even, and let $T_n$ denote the usual level-one Hecke operator in weight $k$ for $p\nmid n$. Write $\mathcal U_{Q,f} g=U_Q(fg)$ on $S_k$.

**Theorem (proved).** For every positive $n$ prime to $p$, with no restriction on $n/Q$,
$$
        \operatorname{Tr}_{S_k}(\mathcal U_{Q,f} T_n)
           =-\frac12
             \sum_{\substack{s\in\mathbf Z,\ s^2<4nQ\\p\nmid s}}
                      s^{d}\,t_{4nQ-s^2}(R).                         \tag{1}
$$
In particular, if all the split traces vanish, the left side vanishes for the entire good Hecke algebra and every $Q$. This covers the full space, without assuming semisimplicity. Moreover the operator for $Q=p$ pairs to zero by trace with the algebra including $T_p$, since $\mathcal U_{p^a,f}=T_p^{a-1}\mathcal U_{p,f}$ in characteristic $p$ and trace is cyclic.

## 1. The trace from a single differential

Put $A=E_4$, $B=E_6$, $X=J(x)$ for the classical elliptic invariant of the framed source $x$. Choose the unique integers
$$
            k=12l+4i+6j,\qquad 0\le i\le2,\quad 0\le j\le1 ,
$$
so $l\ge0$. Write $G=\Delta^l A^i B^j$ and $W=(\Theta J)/G$ of weight $-d$. As $\Theta J=-A^2 B/\Delta$, $W$ is regular off the cusp. The basis of $S_k$ is $GJ^b$, $0\le b<l$. For $g\in S_k$ the coefficient of $GJ^b$ is
$$
                        -\operatorname{res}_{q=0}
                     \ g W J^{-b-1}\frac{dq}{q},
$$
since $1/J$ is a parameter at the cusp. This change of parameter is valid in characteristic $p$ by the formal residue rule.

Use all degree-$n$ kernels on the source, with $y=x_C$ in the normalized quotient frame and $Y=J(y)$. Work on the disjoint union of the tame modular correspondences for the different kernel types as in [the ordinary CM trace theorem, §2](R2119-ordinary-cm-traces-from-the-inert-first-lift-kernel.md). One can impose level three on the source and divide sums of residues by the common number of effective auxiliary markings. Write $d\tau_x$ for the Kodaira–Spencer differential notation in which a weight-two form $h$ gives $h\,dq/q$ at the standard Tate frame, and $dX=(\Theta J)(x)d\tau_x$. In particular
$$
                         dY=\frac{(\Theta J)(y)}n d\tau_x            \tag{2}
$$
by the normalized quotient rule in the same reference.

Put $m=(Q-1)/(p-1)$. On these correspondences consider
$$
                  \Omega=f(x)H(x)^{dm-1} W(x)^Q G(y)
                                      \frac{d\tau_x}{X^Q-Y}.          \tag{3}
$$
The weight is two before including $d\tau_x$. We claim that $n$ times the left side of (1) equals minus the sum of the cusp residues of (3).

In fact $n T_n$ sums the normalized values over all kernels. In the coefficient extraction above we can move $U_Q$ off the product onto the testing series $WJ^{-b-1}$ by raising the latter to the $Q$th power. This is the constant-term identity for decimation of indices, since the testing series is over $\mathbf F_p$. We may also insert $H^{dm-1}$ by its expansion. Summing the resulting $Y^b X^{-Q(b+1)}$ gives precisely (3) with the extra factor
$$
                              1-(Y/X^Q)^l .
$$
The trace of a differential from the correspondence gives the sum of the residues upstairs. Here this can also be checked in tame Tate parameters: a parameter mapping to a parameter of ramification order $e$ on the source multiplies $dq/q$ by $e$, and the $e$ conjugate branches give that same constant-term factor. Auxiliary markings cancel with the indicated normalization.

At a cusp let $M,M'$ be the positive pole orders of $X,Y$. Then $QM\ne M'$, since $M'/M$ is the ratio of the two diagonal entries of a triangular isogeny representative with product $n$ prime to $p$. The order of the denominator inverted in (3) thus contributes $\max(QM,M')$. In the term with $(Y/X^Q)^l$, the factor $G(y)Y^l$ has order zero and $W(x)^Q X^{-Ql}$ has order $-QM$. The cusp form $f$ contributes at least $M$, $H$ is a unit, and $d\tau_x$ has order $-1$. These orders use Tate frames, where changing to the normalized quotient frame involves only units because $p\nmid n$. Hence the discarded term has zero residue. This works also for $l=0$ and for $M'>QM$. The claim follows.

## 2. Ordinary fixed pairs

By the residue theorem it remains to sum noncuspidal residues. Only points with $Y=X^Q$ can contribute since all the modular factors are holomorphic on the open correspondence. Away from elliptic points these zeros are simple by (2), as $d(X^Q)=0$. At a supersingular source the positive power $H^{dm-1}$ then gives residue zero.

At an elliptic point of effective order $e$ the denominator has order $e$ on a fine transverse parameter: the target map is étale on marked deformations, $Y-Y_0$ has order $e$, and $X^Q-X_0^Q$ has order $Qe$. The assumption on $R$ gives $f=HR$ of order at least $e$, so these residues vanish as well.

At any remaining point select an identification of the quotient with $x^{(Q)}$, giving an isogeny $\phi:x\to x^{(Q)}$ of degree $n$ and differential multiplier $u$ in the indicated frames. The normalized target is $x^{(Q)}$ scaled by $u$. Thus $W(y)=u^{-d}W(x)^Q$, using that $W$ has coefficients in $\mathbf F_p$. By (2) the residue is
$$
               -n f(x)H(x)^{dm-1}W(x)^Q/W(y)
                          =-n R(X)\big(u H(x)^m\big)^d .             \tag{4}
$$

Let $V_Q:x^{(Q)}\to x$ be Verschiebung. The endomorphism $\alpha=V_Q\phi$ has degree $nQ$ and differential multiplier $u H(x)^m$, since the Hasse invariant is the multiplier of the one-step Verschiebung and its successive factors are Frobenius powers. The dual endomorphism factors through the relative $Q$-Frobenius and has zero differential. Consequently the trace $s$ of $\alpha$ reduces to $u H(x)^m$, a unit. Thus $s^2<4nQ$, since equality would give a scalar of degree divisible by $p$.

Conversely, let an ordinary curve and an endomorphism of norm $nQ$ and trace prime to $p$ be given, choosing the endomorphism with nonzero differential among a conjugate pair. It acts on the connected factor of the ordinary $p$-divisible group by a unit, so its dual kills the full connected subgroup of order $Q$. Hence the dual factors uniquely through relative $Q$-Frobenius. Dualizing recovers $\phi$, of degree $n$.

## 3. Class weights

For each $s$ the discriminant $s^2-4nQ$ is split and prime to $p$. Exactly one of the two roots of the polynomial is a unit in the differential embedding. Ordinary canonical lifting as in §3 of the ordinary moment theorem identifies the pairs with this distinguished scalar with the ideal classes of every order containing the generated order. Here no finite-field descent is needed: one counts the geometric curve with its endomorphism, since the factorization in §2 already supplies the marking onto its Frobenius transform. Reduction and lifting are inverse by the same distinct-root argument. All these orders together give the imprimitive convention of the trace.

At a nonelliptic point there are two identifications with the specified Frobenius transform, giving opposite endomorphisms and equal values of (4) since $d$ is even. The normalized residue sum counts each kernel once. Passing to the sum over endomorphisms therefore divides by two. The elliptic terms in the CM sums are zero by the assumption on $R$. This gives the right side of (1) multiplied by $n$. Dividing by $n$ proves the formula, and the Hecke assertions follow by linearity and the usual level-one product relations.
