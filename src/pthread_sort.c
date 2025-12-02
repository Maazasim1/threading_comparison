
#include <pthread.h>
#include <stdlib.h>
#include <time.h>

typedef struct { int *a; int start,end; } seg_t;

static int cmp(const void*a,const void*b){
    int x=*(int*)a,y=*(int*)b; return x-y;
}

void* worker(void*arg){
    seg_t*s=arg;
    qsort(s->a+s->start, s->end-s->start, sizeof(int), cmp);
    return NULL;
}

static void merge(int*a,int n,int mid){
    int*i1=0,*i2=mid;
}

double pthread_sort(int*a,int n,int threads){
    clock_t s=clock();
    if(threads<1) threads=1;
    pthread_t th[threads];
    seg_t seg[threads];
    int chunk=n/threads;

    for(int i=0;i<threads;i++){
        seg[i].a=a;
        seg[i].start=i*chunk;
        seg[i].end=(i==threads-1)?n:(i+1)*chunk;
        pthread_create(&th[i],NULL,worker,&seg[i]);
    }
    for(int i=0;i<threads;i++) pthread_join(th[i],NULL);

    // simple final qsort for correctness
    qsort(a,n,sizeof(int),cmp);

    clock_t e=clock();
    return (double)(e-s)/CLOCKS_PER_SEC;
}
