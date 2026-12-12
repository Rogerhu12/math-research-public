using InvMat=array<array<I,3>,3>;
array<InvMat,435> inverse_input_derivative;
void load_actual_derivative(){
    ifstream in("actual-inverse-derivative.meta");
    for(auto&m:inverse_input_derivative)for(int i=0;i<3;i++)for(int j=i;j<3;j++){
        double l,h;if(!(in>>l>>h)||!isfinite(l)||!isfinite(h)||l>h)throw runtime_error("invalid exact input derivative");
        m[i][j]=m[j][i]=I(l,h);
    }
    string extra;if(in>>extra)throw runtime_error("unexpected derivative coefficient");
}
InvMat actual_matrix(const Tile&t){
    auto v=real_inverse_range(t);InvMat R{};int at=0;
    for(int i=0;i<3;i++)for(int j=i;j<3;j++){
        R[i][j]=R[j][i]=v[at++]+I(i==j?1.:0.);
    }
    return R;
}
InvMat actual_matrix_derivative(const Tile&t,const InvMat&R){
    if(t.k1!=t.k0+1)throw runtime_error("nodewise derivative requires one actual time edge");
    const auto &s=inverse_input_derivative[t.k0];InvMat V{};
    for(int i=0;i<3;i++)for(int j=i;j<3;j++){
        I v(0.);for(int k=0;k<3;k++)for(int l=0;l<3;l++)v=v-R[i][k]*s[k][l]*R[l][j];
        V[i][j]=V[j][i]=v;
    }
    return V;
}
I inverse_pair(const V3&x,const V3&y,const InvMat&m){
    I v(0.);for(int i=0;i<3;i++)for(int j=0;j<3;j++)v=v+x[i]*m[i][j]*y[j];
    return v;
}
