# A dependent elliptic projection and the odd degree condition in every geometric fibre

Use the geometric fibre of the [single $2p$ graph](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) at any potentially good prime $q\nmid2p$. Work over the algebraic closure of the residue field. Write $E$ for the good elliptic fibre. Use the original basis, $n=2p$,
$$
   M=\begin{pmatrix}a&nb\\nb&nc\end{pmatrix},\qquad
   ac-nb^2=1,\qquad c\equiv\delta\bmod p,\qquad
   G=\operatorname{diag}(M,n).
$$
The isogeny $\pi:E^3\to A$ pulls back the polarization to $G$ and has kernel $(0,X,UX)$ on $E[n]$. Here $U_2=1$, $U_p=u$ is the actual trace-zero operator with $u^2=\delta$ nonsquare. Assume $p>37$ and the binary minimum $r\ge5$. Use $*$ for the elliptic adjoint. A polarized elliptic projection is a map $A\to D$ to an elliptic curve whose composite with its polarized adjoint in that order on $D$ is the identity. It exhibits a principally polarized elliptic direct factor. Call the projection dependent when the first two components of its composite with $\pi$ are linearly dependent over $\mathbf Q$ in $\operatorname{Hom}(E,D)\otimes\mathbf Q$.

**Theorem (proved).** A dependent projection exists if and only if for some primitive column $w=(w_1,w_2)^t\in\mathbf Z^2$ and positive odd integer $d$, setting
$$
     L=w^t\operatorname{adj}(M)w,\qquad m=n-dL>0 ,
$$
there is an endomorphism $\beta$ of $E$ with
$$
 \operatorname{Tr}\beta=0,\qquad \deg\beta=dm,\qquad
           \beta|_{E[2]}\text{ scalar},\qquad
                    \beta|_{E[p]}\in\mathbf F_p^\times u .        \tag{1}
$$
For every dependent projection one has $0<d<p$, $0<m<n$, $(d,m)=1$, $p\nmid m$, and
$$
                 0<dm\le p^2/L\le p^2/r.
$$
The ring $\operatorname{End}(E)$ contains an imaginary quadratic order of discriminant $-dm$ acting on $E[p]$ by the actual Cartan algebra. No hypothesis of ordinary reduction is required.

## 1. The projection equation

As in [the ordinary product test, §1](R2119-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-actual-quartics.md), for any projection with composed row $(f_1,f_2,h)$, degree Gram matrix $S$ on the first two entries and $m=\deg h$ we have
$$
         \operatorname{tr}(M^{-1}S)+m/n=1,\qquad 0<m<n .
$$
The derivation and strict inequalities in that section use only the geometric degree pairing and the graph, so apply also in the supersingular case. For a dependent projection write $f_i=w_i g$ with $g:E\to D$ an isogeny, using a primitive column and Bézout. Thus $d=\deg g>0$ and $dL+m=n$. The equality of the minima of $M$ and $\operatorname{adj}(M)$ follows by signed interchange. Completing the square gives the bound on $dm$ and in particular $d<n/r<p$.

Set $\beta=g^*h$. On $E[p]$ the graph condition gives
$$
                       \beta u=-d w_2 I .
$$
If $p\mid w_2$, then $\beta$ kills $E[p]$, impossible since $0<dm<p^2$. Thus $\beta$ is invertible modulo $p$, $p\nmid m$, and its trace is zero modulo $p$. Since $|\operatorname{Tr}\beta|\le2\sqrt{dm}\le 2p/\sqrt r<p$, its trace is zero integrally. The trace inequality holds also in the supersingular quaternion algebra by definiteness.

## 2. Oddness from the two-gluing

The equality on $E[2]$ is $h=w_2g$, and $L\equiv w_2\bmod2$ by the shape of $M$. Suppose $d$ even. Then $m$ is even. If $L$ is even then $4\mid dL$ and $h$ kills $E[2]$, so $4\mid m$, contradicting $n=2p$. Otherwise $g,h$ coincide on $E[2]$ and have rank one there. Indeed each is singular, and if both were zero the same contradiction modulo four would hold.

Let $\ell:E\to E_1$ be the degree-two quotient by their common kernel on $E[2]$. Write $g=g'\ell$, $h=h'\ell$. The degrees $d/2,m/2$ have opposite parity since $(d/2)L+m/2=p$ and $L$ is odd. The maps $g',h'$ agree on the nonzero point $z$ of $\ell(E[2])$. Interchange their names here if necessary so that $g'$ has odd degree. Then $g'^*h'$ fixes $z$ and has determinant zero modulo two. Yet
$$
   2\operatorname{Tr}(g'^*h')=\operatorname{Tr}(\ell^*g'^*h'\ell)=0
$$
by cyclicity, or by the degree pairing, with the same trace if the names were interchanged. Its reduction is nilpotent and cannot fix $z$. This contradiction proves oddness. We now have $(d,m)=(d,2p)=1$ and $\beta|_{E[2]}=w_2 I$.

Choose $c_0=0$ or $1$ for this scalar. Then $(\beta-c_0)/2$ is integral by factorization through $[2]$. Its discriminant is $-dm$, since $\beta^2=-dm$ and its trace is zero before the translation. The order it generates has the asserted marked reduction. In particular the index-two improvement in the generator over $\mathbf Z[\beta]$ is forced by the actual graph.

## 3. Constructing the projection

Conversely assume the indicated $w,d,m,\beta$. As above $d<p$. The last condition of (1) implies $p\nmid dm$, whence $(d,m)=1$. The norm relation at $p$ gives
$$
    -dm\equiv d^2 L\equiv d^2 a w_2^2\pmod p,\qquad a\delta\equiv1\pmod p .
$$
If $\beta=z u$ on $E[p]$, this says $z^2\delta\equiv d^2 a w_2^2$. Changing $\beta$ to $-\beta$ if necessary gives $\beta u=-dw_2 I$ there. At two the scalar of $\beta$ equals $m\bmod2$ by determinant, hence equals $w_2\bmod2$ since $d$ is odd.

Take $g:E\to D$ to be the quotient by the $d$-primary part of the finite group scheme $\ker\beta$, of order $d$. This part exists by the coprime splitting into orders $d,m$, also for inseparable isogenies. Write $\beta=b'g$ with $\deg b'=m$ and put $h=-b'^*$. Then $g^*h=-\beta^*=\beta$ since the trace is zero. The map $g^*$ is invertible on $n$-torsion. Thus the two congruences on $\beta$ give $w_2g+hU=0$ on $E[n]$. Consequently $(w_1 g,w_2g,h)$ descends through $\pi$, and the projection equation gives identity on $D$ after composition with the adjoint. This proves the converse.
