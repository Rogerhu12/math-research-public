"""Keep the 570 physical forms unchanged and protect every Newton step
with the most adverse relative eigenvalue of every current slack. Stop
by a gradient bound on the decrement. Floating point diagnostics only.
"""
import r940_a_frozen_intrinsic_center_of_the_real_40_span_inputs_and_independent_physical_updates as centered
import r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion as actual
import sys

safe=r"""
double cap(F z, F x, const F* p, int n, double eps) {
  double limit=1.;
  for(double sign:{1.,-1.}){
    double t=sign+eps*1.e-6;
    double a=t*x.a, b=t*x.x, c=t*x.y;
    double D=a*a-b*b-c*c;
    for(int j=0;j<n;j++){
      double u=eps+t*z.a-sign*p[j].a;
      double v=t*z.x-sign*p[j].x;
      double w=t*z.y-sign*p[j].y;
      double h=u*u-v*v-w*w;
      double m=(u*a-v*b-w*c)/h;
      double k=std::sqrt(std::max(0.,m*m-D/h))-m;
      if(k*limit>.80)limit=.80/k;
    }
  }
  return limit;
}
"""

def compile_kernel():
    c=centered.cpp
    c=c.replace('struct State{',safe+'\nstruct State{')
    c=c.replace('for(;it<40;it++){','for(;it<155;it++){')
    c=c.replace('norm=std::abs(d.a)+std::hypot(d.x,d.y);',
       'norm=(std::abs(s.grad[0])+std::abs(s.grad[1])+std::abs(s.grad[2]))*100./((1.-eps*1.e-6)*std::sqrt(n));')
    c=c.replace('if(norm<1.e-8)break;','if(norm<1.e-7)break;')
    c=c.replace('double t=1.;\n   for(;t>1.e-9;t*=.5){','double t=cap(x,d,p,n,eps);\n   for(;t>1.e-15;t*=.5){')
    c=c.replace('if(t<=1.e-9)break;', 'if(t<=1.e-15)break;')
    c=c.replace('s.value+t*desc+1.e-10','s.value+t*desc+3.e-9')
    c=c.replace('double* o=result+i*6;', '''
      State end=evaluate(x,p,n,eps,true);
      if(!(end.margin>0. && end.value<1.e90))return i;
      margin=end.margin;
      norm=(std::abs(end.grad[0])+std::abs(end.grad[1])+std::abs(end.grad[2]))*100./((1.-eps*1.e-6)*std::sqrt(n));
      double* o=result+i*6;''')
    assert 'cap(x,d,p,n,eps)' in c and 'norm=(std::abs' in c
    centered.cpp=c
    return centered.compile_kernel()

if __name__=='__main__':
    actual.compile_kernel=compile_kernel
    actual.main()
