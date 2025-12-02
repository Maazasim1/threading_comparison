
#include <stdlib.h>
#include <time.h>

static int cmp(const void*a,const void*b){
    int x=*(int*)a,y=*(int*)b;
    return x-y;
}

double serial_sort(int*a,int n){
    clock_t s=clock();
    qsort(a,n,sizeof(int),cmp);
    clock_t e=clock();
    return (double)(e-s)/CLOCKS_PER_SEC;
}
