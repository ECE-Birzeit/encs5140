#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(int argc, char *argv[])
{
    printf("My PID is %d\n", getpid());
    printf("My parent PID is %d\n", getppid());

    while (1);
}
