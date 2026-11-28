#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "plane.h"
typedef unsigned long long u64;
static u64 rng=88172645463325252ULL;
static inline u64 xr(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
static inline int rnd(int n){return xr()%n;}
static inline double fr(){return (xr()>>11)*(1.0/9007199254740992.0);}
int R; int op[64],a[64],b[64];
int cost(){ u64 w[NI+64][2]; for(int i=0;i<NI;i++){w[i][0]=IN0[i][0];w[i][1]=IN0[i][1];}
  for(int g=0;g<R;g++) for(int k=0;k<2;k++) w[NI+g][k]= op[g]? (w[a[g]][k]&w[b[g]][k]):(w[a[g]][k]|w[b[g]][k]);
  return __builtin_popcountll(w[NI+R-1][0]^T0[0])+__builtin_popcountll(w[NI+R-1][1]^T0[1]); }
int main(int c,char**v){ R=atoi(v[1]); rng^=atoll(v[2])*7919; long iters=atol(v[3]);
  for(long rs=0;;rs++){ for(int g=0;g<R;g++){op[g]=rnd(2);a[g]=rnd(NI+g);b[g]=rnd(NI+g);} int cur=cost();
    for(long it=0;it<iters;it++){ double Tm=2.0*(1.0-(double)it/iters)+0.05; int g=rnd(R),oo=op[g],oa=a[g],ob=b[g],m=rnd(3);
      if(m==0) op[g]^=1; else if(m==1) a[g]=rnd(NI+g); else b[g]=rnd(NI+g);
      int cc=cost(); if(cc<=cur||fr()<exp((cur-cc)/Tm)) cur=cc; else {op[g]=oo;a[g]=oa;b[g]=ob;}
      if(cur==0){ printf("FOUND R=%d",R); for(int q=0;q<R;q++) printf(" %d,%d,%d",op[q],a[q],b[q]); printf("\n"); return 0; } } } }
