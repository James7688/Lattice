// Exact disk lattice counting: geometry-specific short boundary walks.
#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>
#include <chrono>
#include <vector>
#include <algorithm>
using I=long long;
#define CHECK(e) do{auto s=(e);if(s!=cudaSuccess){fprintf(stderr,"%s\n",cudaGetErrorString(s));return 1;}}while(0)
template<int K>
__global__ void disk_walk(I r,I d,I* out){
    __shared__ I buf[8];
    int t=threadIdx.x;
    I x=1+(I(blockIdx.x)*256+t)*K;
    I total=0;
    if(x<=d){
        I n=r*r-x*x;
        I y=(I)sqrtf((float)n);
        while(y*y>n)--y;
        while((y+1)*(y+1)<=n)++y;
        I e=y*y-n;
        total=y-x;
        #pragma unroll
        for(int j=1;j<K;j++){
            ++x;
            if(x<=d){
                e+=2*x-1;
                if(e>0){e-=2*y-1;--y;}
                total+=y-x;
            }
        }
    }
    for(int s=16;s;s/=2)total+=__shfl_down_sync(0xffffffff,total,s);
    if(t%32==0)buf[t/32]=total;
    __syncthreads();
    if(t<32){
        total=t<8?buf[t]:0;
        for(int s=16;s;s/=2)total+=__shfl_down_sync(0xffffffff,total,s);
        if(t==0)out[blockIdx.x]=total;
    }
}
int main(){
    CHECK(cudaSetDevice(0));
    const I radii[]={100000,1000000,5000000,30000000};
    const I expected[]={31415925457LL,3141592649625LL,78539816333093LL,2827433388217293LL};
    const int ks[]={1,2,4,8,16,32};
    for(int ri=0;ri<4;ri++){
        I r=radii[ri],d=(I)sqrt(double(r*r/2));
        while((d+1)*(d+1)<=r*r/2)++d;while(d*d>r*r/2)--d;
        int maxblocks=int((d+255)/256);
        I*p;CHECK(cudaMalloc(&p,maxblocks*sizeof(I)));
        std::vector<I> h(maxblocks);
        std::vector<double> ms[6];
        for(int trial=0;trial<12;trial++)for(int j=0;j<6;j++){
            int m=(j+trial)%6,k=ks[m],blocks=int((d+256*k-1)/(256*k));
            auto start=std::chrono::steady_clock::now();
            switch(k){
                case 1:disk_walk<1><<<blocks,256>>>(r,d,p);break;
                case 2:disk_walk<2><<<blocks,256>>>(r,d,p);break;
                case 4:disk_walk<4><<<blocks,256>>>(r,d,p);break;
                case 8:disk_walk<8><<<blocks,256>>>(r,d,p);break;
                case 16:disk_walk<16><<<blocks,256>>>(r,d,p);break;
                case 32:disk_walk<32><<<blocks,256>>>(r,d,p);break;
            }
            CHECK(cudaGetLastError());CHECK(cudaMemcpy(h.data(),p,blocks*sizeof(I),cudaMemcpyDeviceToHost));
            I sum=0;for(int b=0;b<blocks;b++)sum+=h[b];
            I count=1+4*r+4*d+8*sum;
            double t=std::chrono::duration<double,std::milli>(std::chrono::steady_clock::now()-start).count();
            if(count!=expected[ri]){fprintf(stderr,"mismatch r=%lld k=%d\n",r,k);return 2;}
            if(trial>=3)ms[m].push_back(t);
        }
        printf("r=%lld count=%lld",r,expected[ri]);
        for(int m=0;m<6;m++){std::sort(ms[m].begin(),ms[m].end());printf(" k%d=%.6f [%.6f,%.6f]",ks[m],ms[m][4],ms[m].front(),ms[m].back());}
        puts("");fflush(stdout);CHECK(cudaFree(p));
    }
}
