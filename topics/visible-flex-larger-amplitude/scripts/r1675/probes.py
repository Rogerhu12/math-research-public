"""Rebuild the separate probes from the common exact certificate routine."""
from pathlib import Path
import sys,hashlib
base=(Path(__file__).parent/"../r1673_four_ray_cones.py").read_bytes().decode().splitlines(keepends=True)
Section="".join([
   *base[0:59],
   "            # A perturbed initial direction kills the terminal component\n            # on T(0). The central angle is rounded in both coordinates.\n            center,radius=mode\n            angle=arb(center)/1000\n            co=f*floorint(scale*angle.cos())\n            si=f*floorint(scale*angle.sin())\n            U=co*y-(-1)**i*si*z\n            H=(radius*1000+2)*f\n            ge.append(H**2*(sq(y)+sq(z))-sq(U))\n",
   *base[67:143],
   "# Up to two intervals per selector. Include sigma=0 in the first interval.\nout=[run([s,2430,[25+50*l,25],p]) for l in range(2*sel,min(21,2*sel+2)) for s in [950,1040] for p in [540,580]]\n",
   *base[157:160]]).splitlines(keepends=True)
Lift="".join([
   *base[0:16],
   "N=35\n",
   *base[17:35],
   "    width=scale-ceilint(scale*t.cos())+2\n",
   *base[36:47],
   "    center,radius,branch,sign1,sign2=mode\n    co=A[25];si=A[26]\n    ang=arb(center)/1000\n    idx=0\n    eq.append(sq(co)+sq(si)-C)\n    ge.append(((1000*radius+2)*f)**2*C-sq(co-floorint(scale*ang.cos())*f*one)-sq(si-floorint(scale*ang.sin())*f*one))\n",
   *base[47:58],
   "        T0=np.outer(e[i+1],co)\n        T0[2]=-(-1)**i*si\n        N0=np.outer(e[i+1],si)\n        N0[2]=(-1)**i*co\n        Y=d[i]-np.outer(e[i],one)*(sn*f)\n        eq.append(dot(T0,Y))\n        ge.append(sq(Y)-2*dot(Y,N0))\n        ge.append(sq(Y)+2*dot(Y,N0))\n        ge.append((mill*1000*f)**2*C-sq(Y))\n",
   *base[67:68],
   "        gam=sigma[i]*dot(h[i],h[(i-1)%4])\n        ge.append(gam)\n        if i in branch:\n            orient=[sign1,sign2][idx]\n            U=A[27+4*idx:30+4*idx]\n            charge=A[30+4*idx]\n            idx+=1\n            eq.append(sq(U)-C)\n            ge.append(dot(U,N0)-(1-B)*C)\n            ge.append(sq(Y)-2*dot(Y,U))\n            ge.append(sq(Y)+2*dot(Y,U))\n            ge.append(sq(Y+U+N0)-4*C)\n            ge.append(sq(Y-U-N0)-4*C)\n            zed=orient*dot(U,h[i]+sigma[i]*h[(i-1)%4])\n            ge.append(zed)\n            q=dot(charge,one)\n            ge.append(dot(charge,2*one-charge))\n            ge.append(q-C+gam)\n            ge.append(q-C-gam+zed)\n            cost.append(q)\n        else:cost.append(C-gam)\n",
   *base[69:122],
   "            # squared length of the 35-vector is 1+4+sum |d|^2+1+2+8 < 18\n            return F(raw+18*eps,sum(v))\n",
   *base[124:128],
   *base[142:143],
   "out=[]\ndef trials(j,branch,mid,rad,s):\n    vals=[]\n    for w in range(4):\n        mode=[mid,rad,branch,2*(w//2)-1,2*(w%2)-1]\n        opts=[s,2430,mode,540]\n        try:\n            data=solve(patterns[j],opts,19200)\n            val=verify(patterns[j],opts,19200,data)\n            vals.append(round(float(val),7))\n            out.append([j,opts,str(val),data])\n        except Exception as err:\n            import traceback\n            traceback.print_exc()\n            print(\"UNRESOLVED\",opts,repr(err))\n            vals.append(None)\n    print(\"LIFT\",j,branch,mid,rad,s,vals,flush=True)\nfor s in [1040]:\n    for j,br in [(3,[0,2]),(3,[1,3]),(1,[0,2]),(0,[0,1]),(2,[0,1])]:\n        trials(j,br,50+sel*100,50,s)\n",
   *base[157:160]]).splitlines(keepends=True)
Pair="".join([
   *Lift[0:47],
   "    center,radius,branch,sign1,sign2,direction=mode\n",
   *Lift[48:70],
   "        c=f*floorint(scale*ang.cos())\n        u=f*floorint(scale*ang.sin())\n        b=u*y+(-1)**i*c*z\n        ge.append(((1000*radius+2)*f)**2*(sq(y)+sq(z))-sq(c*y-(-1)**i*u*z))\n        # Strengthened angular inequality with a prescribed direction of travel.\n        if i in branch:\n            sign=direction[idx]\n            ge.append(dot(b,(B+3*f)*sign*one-b))\n            ge.append(dot(sign*b,one))\n",
   *Lift[70:88],
   "            if orient:\n                ge.append(zed)\n                ge.append(orient*dot(U,h[i]))\n                ge.append(orient*sigma[i]*dot(U,h[(i-1)%4]))\n",
   *Lift[89:92],
   "            ge.append(q-2*C+zed if orient else q-C)\n",
   *Lift[93:156],
   "def trials(j,branch,mid,rad,s,ds):\n    vals=[]\n    for u in [-1,0,1]:\n        for v in [-1,0,1]:\n            mode=[mid,rad,branch,u,v,ds]\n            opts=[s,2430,mode,540]\n            try:\n                data=solve(patterns[j],opts,19200)\n                val=verify(patterns[j],opts,19200,data)\n                vals.append(round(float(val),7))\n                out.append([j,opts,str(val),data])\n            except Exception as err:\n                print(\"UNRESOLVED\",opts,repr(err))\n                vals.append(None)\n    print(\"PAIR\",j,branch,mid,rad,s,ds,vals,flush=True)\nfor j,br in [(3,[0,2]),(1,[0,2])]:\n    for ds in [[1,1],[1,-1]]:\n        trials(j,br,50+sel*100,50,1040,ds)\n",
   *base[157:160]]).splitlines(keepends=True)
sources={"Section":(Section,"e2e79572c1eb3c15489dae40fa61bc5d722dcbdfce4b2f4511e9dfa2cf0a62de"),
"Lift":(Lift,"276ac333552e4be49b52dd6bd943ae94b59ac67e8e99ce9f8370ba93c09e5292"),
"Pair":(Pair,"afcad21ec37a509bea8d759ac7380d07add2fc89c71fec5ff54b4f6acb085190")}
pieces,expected=sources[sys.argv[1]]
raw="".join(pieces).encode()
assert hashlib.sha256(raw).hexdigest()==expected
Path(sys.argv[2]).write_bytes(raw)
