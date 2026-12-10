\\ The finite full-inertia cubic Weil calculation. In the basis f_j and with
\\ wave=Psi(omega(v,w)), D_(xv+yw) f_j = wave^(2jx+xy) f_(j+y).
\\ The roots wave and tau run through all primitive choices under the
\\ embeddings of Q(mu_(3p)). No favorable choice of a residue prime is made.

small_part_removed(g, p) = {
  if (g == 0, return(0));
  forprime(ell = 2, p+1, while(g % ell == 0, g = g / ell));
  return(g);
}

test_level(p) = {
  my(m=(p-1)/2, xi=Mod(x,polcyclo(3*p)), wave=xi^3, tau=xi^p);
  my(bcoef=tau^(-1), ccoef=tau^(-2), weights=[1,bcoef,ccoef]);
  my(gpows=vector(p,i,wave^(i-1)), fwd=vector(m), diag=vector(m), back=vector(m));
  my(nums=vector(m+1), row=vector(p), tail=1, current=0, tested=0);
  my(xx, yy, h, k, R, A, B, P, S, val, absnorm);
  for(j=1,m-1,
    fwd[j] = bcoef+ccoef*gpows[(2*j+1)%p+1];
    diag[j] = gpows[(2*j)%p+1]+gpows[(-2*j)%p+1];
    back[j] = bcoef+ccoef*gpows[(-2*j+1)%p+1];
  );
  \\ r_0=0,r_1=1 and fwd_j r_(j+1)=-diag_j r_j-back_j r_(j-1).
  \\ First produce r_j multiplied by the product of all earlier fwd_k.
  nums[1]=0; nums[2]=1;
  for(j=1,m-1,
    nums[j+2]=-diag[j]*nums[j+1];
    if(j>1, nums[j+2]-=back[j]*fwd[j-1]*nums[j]);
  );
  \\ Scale every r_j by the SAME product prod_(k<m) fwd_k.
  \\ It is nonzero in every relevant residue field, since -bcoef/ccoef has
  \\ order six and a power of wave has order one or p.
  forstep(j=m,1,-1,
    row[j+1]=nums[j+1]*tail;
    row[p-j+1]=-row[j+1];
    if(j>1,tail*=fwd[j-1]);
  );
  if(row[2]!=tail || row[1]!=0,error("normalization"));
  \\ Check the recurrence at ALL cyclic positions (including the boundary).
  for(j=0,p-1,
    val=(gpows[(2*j)%p+1]+gpows[(-2*j)%p+1])*row[j+1];
    val+=(bcoef+ccoef*gpows[(2*j+1)%p+1])*row[(j+1)%p+1];
    val+=(bcoef+ccoef*gpows[(-2*j+1)%p+1])*row[(j-1)%p+1];
    if(val!=0,error("odd kernel recurrence"));
  );
  \\ If a torus eigenrow were in the odd kernel, it would annihilate every
  \\ torus conjugate Q_u.  For u=x+y*zeta, the rotated directions are
  \\ u, u*zeta and u*zeta^2. Evaluate the normalized odd row against them.
  for(xx0=0,p-1,
    for(yy0=0,p-1,
      xx=xx0; yy=yy0;
      if((xx^2-xx*yy+yy^2-1)%p==0,
        R=[[xx,yy],[-yy,xx-yy],[yy-xx,-xx]];
        for(j=1,m,
          val=0;
          for(i=1,3,
            A=R[i][1]; B=R[i][2];
            P=gpows[(A*(2*j+B))%p+1]*row[(j+B)%p+1];
            S=gpows[(-A*(2*j-B))%p+1]*row[(j-B)%p+1];
            val+=weights[i]*(P+S);
          );
          if(val!=0,
            absnorm=abs(norm(val));
            if(type(absnorm)!="t_INT" || absnorm==0,error("nonintegral norm"));
            tested++;
            current=small_part_removed(gcd(current,absnorm),p);
            if(current==1,break);
          );
        );
      );
      if(current==1,break);
    );
    if(current==1,break);
  );
  print("p=",p," nonzero_norms=",tested," remaining_gcd=",current);
  if(current!=1,error("remaining characteristic needs further analysis"));
}

main() = {
  my(levels=[41,47,59,83,101]);
  for(i=1,#levels,test_level(levels[i]));
  print("all_five_cyclotomic_certificates_verified");
}
iferr(main(),err,print("FAILED: ",err);quit(1));
quit(0);
