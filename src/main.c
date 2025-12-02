#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "serial_sort.h"
#include "pthread_sort.h"
#include "openmp_sort.h"

int main(int argc, char **argv) {
    if(argc < 3){
        fprintf(stderr, "Usage: %s <method> <size> [threads]\n", argv[0]);
        return 1;
    }

    char *method = argv[1];
    int n = atoi(argv[2]);
    int threads = (argc > 3) ? atoi(argv[3]) : 1;

    if(n <= 0 || threads <= 0){
        fprintf(stderr, "Invalid size or threads\n");
        return 1;
    }

    int *arr = malloc(n * sizeof(int));
    if(!arr){
        fprintf(stderr, "Memory allocation failed\n");
        return 1;
    }

    for(int i = 0; i < n; i++) arr[i] = rand();

    double t = 0;

    if(strcmp(method, "serial") == 0) t = serial_sort(arr, n);
    else if(strcmp(method, "pthread") == 0) t = pthread_sort(arr, n, threads);
    else if(strcmp(method, "openmp") == 0) t = openmp_sort(arr, n, threads);
    else {
        fprintf(stderr, "Unknown method: %s\n", method);
        free(arr);
        return 1;
    }

    printf("%f\n", t);
    free(arr);
    return 0;
}
