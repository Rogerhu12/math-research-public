# R1342. Both inherited physical boundary curves must move to realize the specified material latitudes

For each of the material latitudes \(v=28/125\) and \(v=11/25\), the corresponding space curve of the R1328/R1330 world cannot be the image of that latitude in any exact \(C^2\) isometric realization of the R1324 or R1339 metric. The obstruction survives every angular reparametrization, choice of transverse tangent plane, and ambient Euclidean alignment. It concerns these two particular physical curves and material latitudes. It does not preclude other curves, a different joining latitude, or a finite \(C^0\) Gram tolerance.

Write the fixed metric as \(ds^2+r(s)^2dq^2\), where \(ds=A(v)\,dv\). The unit tangent to a latitude is \(r^{-1}\partial_q\). Its intrinsic covariant acceleration is \(-r_s\partial_s/r\), so its space curvature must be at least \(|r_s|/r=|r_v|/(Ar)\) in every exact realization: the normal component of the space acceleration is orthogonal to this fixed tangent component. This is an arclength property of the curve itself. At the two exact decimal latitudes, the R1339 correction and its derivatives vanish. Exact rational evaluation of the R1331 profile gives
\[
 .488<\frac{|r_s|}r(.224)<.491,\qquad
 .516<\frac{|r_s|}r(.440)<.519.
\]
The displayed expression in each inequality denotes evaluation of the entire ratio at that latitude. Its numerical values are \(0.4896403551856811\) and \(0.5176903286421292\).

## Directed physical and material calculation

The actual R1328 packet hashes are
```
BODY      d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1
MATERIAL  03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e
```
They were rebuilt from the fixed Cartesian and 3675 material inputs. They have 308 and 1072 pieces, respectively. Both witnesses lie in the unchanged interior where neither polar construction modifies the world. The material packet and the Cartesian packet agree on their authenticated common partition. The strict endpoint brackets give points of the inherited material level sets, and the positive local radial derivative supplies the two regular implicit arcs needed below.

Let \(x\) be the local radial variable of the material packet, \(u\) the actual native angle, and \(V(x,u)\) the exact material latitude. With \(u\) fixed first, the kernel brackets a solution of \(V=v\) by directed evaluations at dyadic \(x\)'s. On its whole final interval it checks \(V_x>0\). With prime denoting differentiation in native \(u\) along this latitude, the implicit derivatives are
\[
 x'=-V_u/V_x,\qquad x''=-(V_{uu}+2V_{xu}x'+V_{xx}(x')^2)/V_x .
\]
The actual Cartesian packet gives the position \(X(x,u)\) and its partial derivatives through second order on the same isolating box, including the radial change of scale between the two packets. For the space curve one has
\[
 Y'=X_u+X_x x',\qquad
 Y''=X_{uu}+2X_{xu}x'+X_{xx}(x')^2+X_xx''.
\]
The kernel verifies \(|Y'|^2>0\) and encloses \(\kappa_Y^2=|Y'\times Y''|^2/|Y'|^6\).

| Material latitude | Native angle | Material / body piece | Native \(t\) interval | Upper bound on \(\kappa_Y^2\) |
|---|---|---|---|---|
| \(28/125\) | \(54\pi/512\) | 304 / 122 | \((.2017335351997820,.2017335351997878)\) | .225007441231204 |
| \(11/25\) | \(9\pi/512\) | 524 / 183 | \((.4225048114535016,.4225048114535483)\) | .208959141941199 |

Thus at the first witness \(\kappa_Y<.475<.488\), and at the second \(\kappa_Y<.458<.516\). Even keeping just the unparametrized space-curve image gives a contradiction at each interface. Neither argument needs the older whole-surface area bounds or a choice of sign of the second form.

The intrinsic check uses exact fractions. The spatial check uses the R1328 operation-by-operation directed primitives and trigonometric tables, including all angular modes. With the inputs and packets specified in R1327/R1328, run inside the computations directory

```sh
OPENBLAS_NUM_THREADS=1 python 199e704e_normal_parallel_intrinsic.py INPUTS
c++ -O2 -std=c++17 -ffp-contract=off 199e704e_normal_parallel_port.cpp -o parallel-port
./parallel-port BODY MATERIAL
```
