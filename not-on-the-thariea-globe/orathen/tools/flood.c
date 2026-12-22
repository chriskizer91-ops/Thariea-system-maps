// river carve + priority flood on engine grid (8-neighbour), O(n log n)
#include <stdlib.h>
#include <math.h>
typedef struct{float k;int i;}N; static N*h;static int n;
static void push(float k,int i){int c=n++;while(c){int p=(c-1)>>1;if(h[p].k<=k)break;h[c]=h[p];c=p;}h[c].k=k;h[c].i=i;}
static N pop(){N t=h[0];n--;if(n){N v=h[n];int c=0;for(;;){int q=2*c+1;if(q>=n)break;if(q+1<n&&h[q+1].k<h[q].k)q++;if(h[q].k>=v.k)break;h[c]=h[q];c=q;}h[c]=v;}return t;}
static const int dx[8]={1,-1,0,0,1,1,-1,-1},dy[8]={0,0,1,-1,1,-1,1,-1};
// carve: rivers get a course to sea/lake; bumps on the course are cut down. returns river cells with no way out
int carve(float*H,unsigned char*K,int W,int D,int*down,float*maxcut){
 int T=W*D;h=malloc(sizeof(N)*(T+8));n=0;int*ord=malloc(4*T),c=0;char*s=calloc(T,1);*maxcut=0;
 for(int i=0;i<T;i++)down[i]=-1;
 for(int i=0;i<T;i++)if(K[i]==1){int x=i%W,y=i/W;for(int j=0;j<8;j++){int X=x+dx[j],Y=y+dy[j];if(X<0||Y<0||X>=W||Y>=D)continue;int q=Y*W+X;
   if(K[q]==0||(K[q]==2&&H[q]<=H[i])){if(!s[i]){s[i]=1;down[i]=q;push(H[i],i);}else if(H[q]<H[down[i]])down[i]=q;}}}
 while(n){N t=pop();int i=t.i;ord[c++]=i;int x=i%W,y=i/W;for(int j=0;j<8;j++){int X=x+dx[j],Y=y+dy[j];if(X<0||Y<0||X>=W||Y>=D)continue;int q=Y*W+X;
   if(K[q]==1&&!s[q]){s[q]=1;down[q]=i;push(fmaxf(H[q],t.k),q);}}}
 for(int a=c-1;a>=0;a--){int i=ord[a],d=down[i];if(K[d]==1&&H[d]>H[i]){float cut=H[d]-H[i];if(cut>*maxcut)*maxcut=cut;H[d]=H[i];}}
 int miss=0;for(int i=0;i<T;i++)if(K[i]==1&&!s[i])miss++;
 free(h);free(ord);free(s);return miss;}
long flood(float*H,unsigned char*K,int W,int D,float eps,double*sum){
 int T=W*D;h=malloc(sizeof(N)*(T+8));n=0;char*s=calloc(T,1);long r=0;*sum=0;
 for(int i=0;i<T;i++)if(K[i]==0){s[i]=1;push(H[i],i);}
 while(n){N t=pop();int i=t.i,x=i%W,y=i/W;for(int j=0;j<8;j++){int X=x+dx[j],Y=y+dy[j];if(X<0||Y<0||X>=W||Y>=D)continue;int q=Y*W+X;if(s[q])continue;s[q]=1;
   if(K[q]!=2&&H[q]<t.k+eps){float u=t.k+eps-H[q];if(u>.5f){r++;}*sum+=u;H[q]=t.k+eps;}push(H[q],q);}}
 free(h);free(s);return r;}
