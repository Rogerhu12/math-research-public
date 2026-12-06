# The same-prime Fay relations of the complete original torsion table

**Proved intermediate result.** The original horizontal nonvanishing claim is not asserted.

Use the fixed curves, old Robert divisors, Néron variable, \(K,U,G,\tau,T_\pm\) and signs \(\xi(T_-)=1,\xi(T_+)=-1\) of [R104 reciprocity](R104-gaussian-euclidean-reciprocity-for-the-original-torsion-trace.md). Thus
\[
 K(z,u)=u^{-1}+U(z)+uG(z)+O(u^2),\quad
 G=(U^2-x)/2,\quad DU=-x.
\]
Put \(q=p^2\). For \(a\in\mathbf Z[i]/p\), including zero, define
\[
 \mathcal K_a(X,Y;u,v)=
 \sum_{T\in E[p]\setminus\{O\}}K(T-X,u)K([a]T-Y,v),
 \qquad
 \mathcal S_a(X,Y)=
 \sum_{T\in E[p]\setminus\{O\}}U(T-X)U([a]T-Y).
\]
Marks and parameters are first generic. The identities extend by their joint Laurent expansions; holomorphic and antiholomorphic displacements are kept independent.

## The exact three-term identity

For \(a\ne0\) in the residue field,
\[
\begin{split}
 \mathcal K_a(X,Y;u,v)
 ={}&\mathcal K_{a-1}(X,Y-X;u+v,v)\\
 &+\mathcal K_{a^{-1}-1}(Y,X-Y;u+v,u). \tag{1}
\end{split}
\]
One also has the inversion relation
\[
 \mathcal K_a(X,Y;u,v)=\mathcal K_{a^{-1}}(Y,X;v,u). \tag{2}
\]
Both keep the same \(E[p]\) orbit; no division field at a moving Gaussian denominator is introduced.

For a direct proof of (1), use
\[
 K(x,u)K(y,v)=
 K(x,u+v)K(y-x,v)+K(y,u+v)K(x-y,u). \tag{3}
\]
As a function of \(x\), the difference is periodic, satisfies
\(\partial_{\bar x}F=-uF/A\), and has zero residues at its only potential poles \(x=0,y\). It is therefore smooth. Fourier expansion on the compact torus shows that a smooth periodic eigenfunction with this eigenvalue is zero for generic \(u\). Meromorphic continuation in the parameters proves (3) throughout their domain. Substitute \(x=T-X,y=[a]T-Y\). In the second term replace \(T\) by \([a]T\); this permutes the punctured orbit. Equation (2) is the same reindexing.

The same poles and Fourier argument gives the distribution identity
\[
 \sum_{S\in E[p]}K(z+S,u)=pK(pz,u/p). \tag{4}
\]
The residues match, including their factor \(p\), and the antiholomorphic eigenvalue is again \(-u/A\). The coefficient of \(u\) is
\[
 \sum_{S\in E[p]}G(z+S)=G(pz). \tag{5}
\]

Set \(B_p(Z)=G(pZ)-G(Z)\). For \(a\ne0,1\), scaling \(u,v\) by one parameter and taking its constant coefficient in (1) gives
\[
\begin{split}
 \mathcal S_a(X,Y)
 ={}&\mathcal S_{a-1}(X,Y-X)
 +\mathcal S_{a^{-1}-1}(Y,X-Y)\\
 &+B_p(X)+B_p(Y)+B_p(X-Y). \tag{6}
\end{split}
\]
Indeed the remaining single-leg terms in (3) are
\(G(x)+G(y)+G(x-y)\). Each of \(1,a,1-a\) permutes \(E[p]\), and \(G\) is even, so (5) gives exactly the last three terms.

## Zero slopes and coincident marks

No zero-slope term is discarded:
\[
 \mathcal K_0(X,Y;u,v)
 =K(-Y,v)\{pK(-pX,u/p)-K(-X,u)\}. \tag{7}
\]
This follows directly from (4) after omitting \(O\). When \(a=1\), both terms on the right of (1) are interpreted using (7). In the constant-coefficient version, the last summand \(B_p(X-Y)\) in (6) is replaced by
\((q-1)G(X-Y)\), because \(x-y=Y-X\) is then independent of \(T\).
If marks coincide, displace one mark before taking the joint Laurent coefficient and combine all terms before specialization. This prescription follows from the meromorphic identity and retains its full boundary. The original \(X=T_\pm,Y=Q\) are distinct, since the actual old Robert poles avoid \(E[2]\).

## The actual original row and its scope

For the complete divisor \(\sum_Qe_Q[Q]\), the original trace is exactly
\[
 C_a(p)=-\frac1{2d}\sum_{X,Q}\xi(X)e_Q[z]\,
                    \mathcal S_a(X,Q+z),\qquad\bar z=0. \tag{8}
\]
Indeed differentiating the second \(U\) in the shifted mark gives \(x([a]T-Q)\), and
\(\sum_Qe_Qx(P-Q)=-D^2\log f(P)\); the first weighted \(U\) sum is \(2d\tau(T)\).
Thus (1), (6) and (7) give exact relations for the complete original row and its full two-mark block.

The first transformed mark pair \((X,Q-X)\) can use the proven [actual half-period law](R104-the-actual-half-period-action-on-the-original-robert-source.md). The other pair is \((Q,X-Q)\), with correlated old labels. At an odd old conductor prime where \(Q\) is primitive, these two components are \((Q_{\mathrm{old}},-Q_{\mathrm{old}})\). The original pair has components \((0,Q_{\mathrm{old}})\); after exchange they have the other coordinate zero. Simultaneous Gaussian unit dilations preserve these zero coordinates. The full correlated pair is therefore not identified with the original product packet by those operations. Reversing (3) can return it to the two preceding terms, which is the same identity, not a new vanishing condition.

These are exact same-prime Manin-type relations with all old signs and boundaries. They do not assert that one original Fourier coefficient being divisible by a high power of \(p\) forces every transformed old packet to satisfy that condition.
