# The simultaneous traces of all positive strict classes to the proper neutral fields

**已证明（同一四标签加强选素与完整通常比较之下）。** Put \(k=\mathbf F_p\) and \(k_2=\mathbf F_{p^2}\). For the true neutral field \(N\), the simultaneous proper cyclic corestrictions of its six-dimensional positive strict elliptic group at depth one have the form
\[
 \left(\operatorname{res}_{C_\chi} X(c_0+\tau_\chi c_1)\right)_{\chi\in\mathbf P^1(k)},\qquad
 c_0,c_1\in k_2,\qquad \{\tau_\chi\}=\ker(N_{k_2/k}).
\]
Here the cyclic field is indexed by the projective class of its quotient character. The kernel is exactly the two-dimensional positive image of the genuine elliptic mixed norm variety. Its two classes have representatives whose group-ring corestrictions vanish at every one of the \(p+1\) cyclic subfields. In the displayed formula each restriction on the protected base plane is injective, including at the two original coordinate axes.

## The full label and the marking of a cyclic field

Use the simultaneous choice in [the two axial traces](R1084-two-strict-positive-classes-with-opposite-traces-on-the-two-cyclic-axes.md), its true point and local identifications, and the [full strict comparison](R1084-the-entire-marked-residual-kernel-on-the-neutral-field-is-strict-ordinary.md). Write \(e=p-1\), \(R=k[x,y]/(x^p,y^p)\), with the odd centered group parameters for the two directions. The alternating entries are \(H,F,L\); \(H\) begins with \(d x^2+C y^2\), and the first cubics of \(F,L\) are independent modulo that quadratic. On the normalization of the node \(H=0\), write
\[
 x=y r(y),\quad r(0)=\lambda,\quad \lambda^p=-\lambda,\quad
 f=F/y^3,\quad l=L/y^3.
\]
Set \(f_0=f(0), l_0=l(0)\). These two elements form a \(k\)-basis of \(k_2\). The identification with the original protected values is the \(k\)-linear isomorphism
\[
 X(c)=\operatorname{Tr}_{k_2/k}(c l_0)X_1-
              \operatorname{Tr}_{k_2/k}(c f_0)X_2 .
\]
Choose \(\chi\) by sending \(s,t\) to the \(a\)-th and \(b\)-th powers of the same generator of its actual cyclic quotient; \((a,b)\ne(0,0)\). In the quotient centered parameter \(u\), the linear terms of the original \(x,y\) are \(a u,b u\). Every term of order \(e+1\) is zero there. Corestriction on the underlying elliptic cohomology is the coefficient projection \(R\to k[u]/(u^p)\) with the same horizontal basis, by the Shapiro comparison in the cited full graph. The element \(u^e\) is precisely the cyclic norm. Its multiple on each normalized horizontal vector is the restriction of the corresponding original base value.

## The full list for the two classes with opposite axial traces

Under the top-coefficient pairing \([x^e y^e]\) on \(R\), their actual first two slots are the two functional representatives
\[
 U_1(v)=\operatorname{Tr}[y^e]\,c l v,\qquad
 U_2(v)=-\operatorname{Tr}[y^e]\,c f v
\]
on \(R/(H)\). The third slot is zero. Both slots belong to \(I^eR\), \(I=(x,y)\). If \(g\in I^eR\), direct coefficient multiplication gives
\[
 [u^e]\chi(g)=[x^e y^e]\,g(bx-ay)^e .
\]
Indeed the coefficient paired against \(x^i y^{e-i}\) is
\(\binom{e}{i} b^{e-i}(-a)^i=a^i b^{e-i}\) in \(k\). No nonlinear coordinate term can contribute at this degree. In the degree-\(e\) part of the node the test is \(y^e(b\lambda-a)^e\), so the actual trace of the class indexed by \(c\) is
\(\operatorname{res}_{C_\chi}X(\tau_\chi c)\), with
\[
  \tau_\chi=(b\lambda-a)^e=\frac{\overline{b\lambda-a}}{b\lambda-a}.
\]
This scalar only depends on \([a:b]\). Nonzero \(b\lambda-a\) represents each \(k\)-line of \(k_2\) once, and two such elements have equal conjugate quotient precisely when their ratio is in \(k^\times\). Thus all norm-one elements occur exactly once. For the two coordinate quotients the multipliers are \(1,-1\) in that order. The two positive divisible classes have the constant profile \(\operatorname{res}_{C_\chi}X(c_0)\) by restriction-corestriction on their actual order-\(p^2\) lifts.

## Every proper trace of the positive mixed image is zero

Put \(\bar\Lambda=k[x,y]/(x^e,y^e)\). By [the full two-slot realization](R1084-the-whole-ordinary-sha-group-on-the-two-direction-norm-variety-has-representatives-in-just-the-two-positive-horizontal-slots.md), each class in the true positive mixed group has a representative \((h_1,h_2,0)\) with
\[
 Hh_1=Hh_2=Fh_1+Lh_2=0.
\]
The corresponding \(E/N\) representative has slots \(xy(h_1,h_2,0)\), allowing one common invertible change from the two centered integral parameters. We claim \(h_i\in I^{e-1}\bar\Lambda\). For the top-coefficient pairing on \(\bar\Lambda\) the representing functionals factor through the node
\[
 C_{\rm mix}= (k+y k_2[[y]])/
                   (k y^e+y^{e+1} k_2[[y]]) .
\]
In fact the two circle relations there are \(y^e\) and \(r(y)^e y^e\), with \(\lambda^e=-1\); multiplication by the maximal ideal then kills all higher terms. Since this quotient has no degree \(>e\), each representing element has order at least \(2e-2-e=e-2\). Its homogeneous part of degree \(e-2\) is determined by the induced functional on the top node degree \(e\), a copy of \(k_2/k\). Write these two functionals as \(\operatorname{Tr}(c_i\cdot)\). Both \(c_i\) lie in the same one-dimensional trace-zero \(k\)-line. Evaluate the last displayed slot relation on all \(y^{e-3}w\), \(w\in k_2\), which are actual elements of the node. It gives
\[
    \operatorname{Tr}\bigl((c_1 f_0+c_2 l_0)w\bigr)=0
       \quad\text{for every }w\in k_2.
\]
The trace pairing is perfect. The two trace-zero elements are on one \(k\)-line, and \(f_0,l_0\) are independent. Thus both \(c_i=0\); the claim follows. In particular the image \(xy h_i\) has degree at least \(e+1\) in the full label, so every cyclic projection of this actual cohomology vector vanishes, independently of a choice of positive representative.

The positive strict group is generated by the preceding three planes. The two nonconstant coordinates and the two constant ones have independent traces already at the two original axes. This proves the asserted complete common kernel. For \(c_1\ne0\) the profile has a vanishing cyclic entry exactly when \(-c_0/c_1\) has norm one, and then the cyclic field with that entry is unique. These statements compute the full proper-field traces on the same neutral field; they leave the construction of a further independent ordinary class open.
