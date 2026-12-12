# Constructing a common motion from moving normal fields by one linear coframe

**Proved.** There is a position reconstruction on the material sphere in which the unknown data to be attached to the [exact wide belt](./R940-one-static-tensor-can-prescribe-the-entire-stress-moment-on-an-exact-thick-hyperbolic-motion.md) are **unit normal fields** and a single phase at one label per time. They must have the same signed pullback area form (including the sign across parabolic curves). With these inputs the remaining system for the physical differentials is linear and homogeneous. On a dense rank-three set even that system reduces to algebra, continuous extension of a line, and the periods of a single real one-form. This works on nonconvex surfaces. Rank three really occurs in an open collar of the actual translated waist, with a removable first-order degeneracy on the waist itself.

## From signed area to matching frames

Take $n_t:M\longrightarrow\mathbb S^2$, $M$ a smooth oriented two-sphere, continuous in time into $C^2$. The subscript $0$ denotes a reference time. Put $E_t=n_t^\perp$ with its induced orientation and connection $\nabla^t=P_t d$, $P_t$ orthogonal projection. Require
$$
                   n_t^*\omega=n_0^*\omega
$$
for round signed area $\omega$. Choose at one label $o$ an orientation-preserving isometry $Q_t(o):E_0(o)\to E_t(o)$ continuously, with $Q_0=I$. Then there is a unique parallel isometry $Q_t$ on all of $M$. Indeed in oriented orthonormal frames the connection one-forms have exterior derivatives equal, up to the same sign, to the displayed area forms. This follows by differentiating the frame dot products, keeping the normal components of the derivatives. On the circle bundle of these isometries the difference connection is therefore flat. Around each small coordinate disk its angle is obtained by integrating a closed one-form, and transport around any loop is trivial by subdividing a null homotopy into such disks. Transport gives the required $Q_t$, with spatial $C^1$ continuity in time by the connection equations. No inverse of $dn_t$ was used.

In an extension problem one takes the actual two oriented tangent frames of the isometric belt at $o$ to specify $Q_t(o)$. Throughout that connected belt the map sending $dX_0$ to $dX_t$ is already parallel, since both induced connections are the Levi-Civita connection of its one metric. Thus the prescribed phases have no remaining ambiguity there.

## A common linear system

All unknown spatial derivatives come from **one** section $\theta\in C^1(T^*M\otimes E_0)$, taking positive oriented isomorphism values. Require
$$
 d^{\nabla^0}\theta=0,\qquad
 \ell_t(\theta)=
 \langle Q_t^{-1}\partial_1 n_t,\theta_2\rangle
       -\langle Q_t^{-1}\partial_2 n_t,\theta_1\rangle=0
                    \quad\text{for all }t.                       \tag{1}
$$
The component expression is evaluated on a local oriented coordinate frame. On an already prescribed belt set $\theta=dX_0$ there. Then
$$
              X_t(x)=X_t(o)+\int_o^x Q_t\theta,\qquad
              g=\theta^t\theta                                  \tag{2}
$$
solve all the metric equations exactly. Indeed the tangential component of $d(Q_t\theta)$ is $Q_t d^{\nabla^0}\theta$ by parallelism, and the normal component is $-\ell_t(\theta)$. Thus the forms are closed and integrate on the sphere, with continuity into $C^2$. They give immersions with normals $n_t$. Conversely every such isometric family with these normals gives the signed area identity by Gauss, the parallel isometries by its induced connection, and (1) by differentiating the positions. With prescribed phases and base values, (1) and (2) exhaust the solutions. One may also solve on simply connected caps with data on a connected overlap and integrate from that overlap.

All remaining geometric tests apply to the *reconstructed* positions. For instance the principal curvature constraints of radius $R$ are the two inequalities
$$
            -\theta^t\theta/R\le (dn_t)^t Q_t\theta
                                \le\theta^t\theta/R .
$$
If also $(T X_t)\cdot n_t>R\,n_t^t T n_t$ for a common positive diagonal $T$ of the [ellipsoid type](./R940-an-ellipsoidal-level-replaces-the-failed-star-coordinate-on-all-the-real-cylindrical-disk-families.md), the offset argument there supplies embedding and reach at least $R$. With $R>.1D_0$ this would give the full tube. The graph alone of the normal fields gives no displacement or diameter bound: use (2), respecting the same material labels. When extending a belt, the signed marked lower bounds persist by restriction. Unmarked separation of two subpatches alone need not imply separation of the whole surfaces.

## The rank-three reconstruction

Each row $\ell_t$ acts on four real entries. If their span exceeds three anywhere there is no positive coframe. Suppose the rank-three set is dense. On it the kernel line is given by the signed maximal minors of any independent triple. For existence this line must extend as the span of an everywhere invertible positive $C^1$ section $B$, unique up to pointwise scalar multiplication. The sign of a chosen generator may be set on the belt. Every row annihilates $B$ by continuity. Normalize it to equal $dX_0$ on a prescribed belt if such normalization is possible.

Define a real one-form $\gamma$ by
$$
                    \gamma\wedge B=-d^{\nabla^0}B.
$$
This is an ordinary two-by-two solve since $B_1,B_2$ are independent. Then the only remaining condition is that $\gamma$ have zero integrals on closed curves. Indeed $\theta=f B$ requires $d\log|f|=\gamma$, and conversely one may take $f$ to be a constant multiple of $\exp\int\gamma$. For the prescribed belt take $f(o)=1$ and $\gamma=0$ there. On the full connected material sphere the answer is unique up to a global scalar before this normalization. In using this test the extending line, the periods and the positive determinant are substantive conditions. Extending normals with the right signed area by itself does not suffice.

## Actual removal of the first degeneracy

In the original metric $a^2 ds^2+dr^2$ of the translated annulus, $a=\cosh(\lambda r)$ and $\lambda=.064$. Use the orthonormal material basis $a^{-1}\partial_s,\partial_r$ and its images by the true positions. In these frames $Q_t$ identifies the two bases and the coefficients of the second form are $k_t,h_t,L_t$. On a trial coframe with columns $(p,q),(u,v)$ the row is
$$
                  k_t u+h_t(v-p)-L_t q .
$$
Thus the rank is the dimension of the span of $(k_t,h_t,L_t)$. At $r=0$ write $k_i=k_{t_i}(s,0)$, use $h=0$, $L=-\lambda^2/k$, and denote $\partial_s$ by a prime. By [the physical Codazzi equations](./R940-an-actual-full-width-augmented-annulus-and-a-pressure-potential-at-fixed-waist-time.md), $h_r=\lambda^2 k'/k^2$ at the waist. For any triple the first radial derivative of its determinant at zero is therefore
$$
       -\frac{\lambda^4}{k_1 k_2 k_3}
          \det\left[\,k_i^2,\ k_i'/k_i,\ 1\,\right]_{i=1}^3 .    \tag{3}
$$

For **each** $s$ in the pure translated patch there is a triple making (3) nonzero. Its curvature is $k_t(s,0)=c+\eta F(\omega z-t)$, where $F(x)=\sum_{n\ge1}\cos(nx)/n^{10}$. On each interval between the multiples of $2\pi$, $F$ is a genuine degree-ten polynomial. Indeed $F^{(10)}=-\sum_{n\ge1}\cos(nx)=1/2$ there in distributions, by the periodic delta Fourier identity. The time interval contains an open subinterval within one such branch. If (3) vanished for all triples, $k'/k$ would be affine in $k^2$ on this interval because $k$ is positive and nonconstant. The polynomial $P=c+\eta F$ would satisfy $\omega P'=a_0P+a_1P^3$. Comparing degrees forces $a_1=a_0=0$, impossible. This proves the assertion.

Consequently on every compact subinterval of that patch a finite list of time triples detects rank three for all sufficiently small $0<|r|<d$, by continuity, (3) and a finite cover. At $r=0$ there are two independent rows since $k$ varies. In each detecting triple replace the third row by its difference from its linear combination of the first two at zero, divided by $r$ (permute to use an independent pair). This is a regular full-rank array across the waist by (3). The common kernel is exactly the line of the identity coframe there in the indicated frames. In particular reconstruction has no free scale function on this open piece once one value has been fixed.

For a complete construction the normal data and the coframe have to be continued on the remaining regions. The rank calculation uses the actual belt only. A rank-three assertion on the unknown caps and a cap solution of the scalar integrability test have not been assumed as conclusions.
