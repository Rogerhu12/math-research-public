# The constant border fixes a nonzero signed meridian moment at an exact angular resonance

Use the [constant equatorial border for the near-resonant thirteenth meridian](R935-a-normalized-fifth-compatibility-using-the-full-forced-thirteenth-meridian-at-the-true-octic-ground.md). For any even pole-regular angular channel \(k\ge2\), let \(S=1-z^2\),
\[
 J_k=S\partial_z^2-2(k+1)z\partial_z-k(k+1),\quad T=(-J_k)^{-1},
 \quad A=I-TV_k,\quad B=A+1\phi,\quad \phi y=y(0).
\]
The complex weighted Chebyshev norm is \(\| \sum c_nT_n\|_r=\sum |c_n|r^n\). Consider real profiles and real radial functions. Suppose \(B\) has a two-sided bounded inverse on the even space at radius \(r>1\), with bound \(M\). Set \(u=B^{-1}1,\ \gamma=1-u(0)\); thus \(Au=\gamma 1\). Use \(\langle v,w\rangle_k=\frac12\int_{-1}^1 S^k v w\,dz\) and \(m=\langle u,1\rangle_k,\ m_0=\langle1,1\rangle_k\). The moment \(m\) here is signed, as in the [square-residue calculation](R935-a-square-residue-and-one-regular-meridian-correction-for-the-full-thirteenth-response.md).

Since \(-J_k y=-S^{-k}(S^{k+1}y')'+k(k+1)y\), integration by parts has zero polar endpoint terms. Analytic regular functions and their Green images are admissible. Thus \(T\) is symmetric for this inner product on the specified smooth inputs. Let \(\psi(y)=\langle(-J_k)u,y\rangle_k\). This is a bounded linear functional on the Chebyshev space because \(u\) is smooth on the closed real interval and \(\|y\|_\infty\le\|y\|_r\). There is no need to bound two derivatives at the same complex radius. Applying \(-J_k\) to \(Au=\gamma\) gives \((-J_k)u-V_k u=\gamma k(k+1)\). Symmetry gives the exact identities
\[
 \psi(Ay)=\gamma k(k+1)\langle1,y\rangle_k,\quad
 \psi(1)=k(k+1)m,\quad
 \psi(By)=k(k+1)[\gamma\langle1,y\rangle_k+m\phi(y)] .
\]
In particular \(\psi(u)=k(k+1)\langle u,u\rangle_k+\langle S u',u'\rangle_k>0\). Put \(y=B^{-1}u\). Both \(|\phi y|\le M\|u\|_r\) and \(|\langle1,y\rangle_k|\le m_0M\|u\|_r\), so that
\[
 \boxed{\quad |m|\ \ge\
 \frac{\langle u,u\rangle_k+\langle Su',u'\rangle_k/[k(k+1)]}{M\|u\|_r}
          -m_0|\gamma|.\quad}
\]
Every term except the sign of \(m\) can therefore be bounded without cancellation between positive and negative lobes. In the exact case \(\gamma=0\), \(m\ne0\) follows already from \(\psi B=k(k+1)m\phi\) and invertibility: \(\psi(u)>0\) rules out a zero functional. This holds for a normalized mode with any number of interior zeros.

For an explicit bound using only \(M,r,k\) at the exact zero, take any \(C_r\ge\sup_{n\ge1}n^2/r^n\). One convenient choice is \(\sum_{n\ge1}n^2r^{-n}=r(r+1)/(r-1)^3\). The Markov bound \(|T_n'|\le n^2\) gives \(\|u'\|_\infty\le C_rM\). With \(d=\min(1/2,1/(2C_rM))\), we have \(u\ge1/2\) on \([-d,d]\) because \(u(0)=1\). Hence
\[
 |m|\ge\frac{d(1-d^2)^k}{4M^2}>0.
\]
For nonzero \(\gamma\), if \(\delta=1-|\gamma|>0\), the same argument with \(d=\min(1/2,\delta/(2C_rM))\) gives a lower bound \(\delta^2 d(1-d^2)^k/(4M^2)-m_0|\gamma|\). A direct directed squared-norm integral generally retains more information.

At an exact common \(3/13\) root the mixed term \(D\Re(q^2w^3\bar v)\) in the [joint quartic potential](R935-two-genuine-angular-jacobi-modes-and-a-degree-five-equation-for-a-mixed-cubic-compatible-velocity.md) has, in the circular angular-average normalization of its actual cofactor formula, the coefficient \(D=\langle D_Z C,M_{zz,zp,pp}\rangle\). Here \(Z\) is the normalized thirteenth angular velocity, and \(M=\mathcal L_{V_3}^{P}W_{20}^{P}\) with \(P=\operatorname{diag}(1,-1,0)\) denotes the full third-order source. This uses the derivative in the real \(v\)-direction at \(w=1,v=0\), with the common physical affine density multiplier removed. The constant-border identities of the square-residue proof remain valid at \(\gamma=0\):
\[
 \mathcal L_X U_r=-M_{13}-\ell \mathcal T,\quad
 \langle D_Z C,\mathcal L_X U_r\rangle
   =\langle D_{U_r}C,\mathcal L_X Z\rangle=0 .
\]
Consequently \(D=-\ell J\) with \(J=(k^2-1)(k+1)m/k,\ k=13\). The just-proved transversality of the constant border gives \(D\ne0\) exactly when the unit traceless forcing coefficient \(\ell\ne0\). In particular a zero forced projection at the exact resonance cannot result from cancellation of this moment when the same constant border is known invertible. The coefficient and finite-defect results require precisely that border; a successful augmentation in a different direction is a separate hypothesis.

There is also a signed formula if a transverse derivative is known. Let \(v\) be any real static parameter along a differentiable meridian family, and let \(\lambda(v)\) be the simple zero eigenvalue continued from the resonant point of \(H_k=-\partial_z^2-(k^2-1)\rho''/\rho\), with unweighted spatial \(L^2(dz/2)\) inner product. Write \(f=S^{(k+1)/2}u\). The same pole regularity as above gives \(H_k f=\gamma k(k+1)S^{(k-1)/2}\). Differentiate at the zero and pair with \(f\). When the endpoint class is fixed and the differentiated eigenfunction satisfies the same regular boundary condition, the term \(\langle f,H_k\dot f\rangle\) vanishes. The Hellmann–Feynman identity yields
\[
 \lambda'(v)\langle S u,u\rangle_k=\gamma'(v)k(k+1)m .
\]
Thus for a transverse parameter the two derivative signs determine the sign of the true moment. No new spectral sign or finite-shell qualification is inferred without its actual static parameter and directed inputs.


The sign is also accessible on the same fixed meridian with one further right-hand side. Solve \(B y=u\) with the already bounded inverse and set \(E=\langle u,u\rangle_k+\langle Su',u'\rangle_k/[k(k+1)]\). Applying the displayed functional identity to this \(y\) gives, at every defect,
\[
       m\,y(0)=E-\gamma\langle1,y\rangle_k .
\]
At a true zero the right-hand side is strictly positive. Both factors on the left are nonzero and have the same sign. On a parameter box the same sign test works wherever a directed lower bound for \(E-\gamma\langle1,y\rangle_k\) is positive and the interval for \(y(0)\) excludes zero. Division of the two directed intervals then encloses \(m\). This calculation uses the previously certified constant-border inverse for a new right-hand side.
