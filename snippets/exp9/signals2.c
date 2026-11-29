/*
 * Catching signals with sigset
 */
#include <stdio.h>
#include <stdlib.h>
#include <signal.h>
#include <unistd.h>

void sigset_catcher(int);

int main(void)
{
    sighold(SIGUSR1);
    sigset(SIGUSR2, sigset_catcher);
    printf("Waiting for signal\n");
    pause();
    printf("Done\n");
    exit(0);
}

void sigset_catcher(int n)
{
    printf("\nReceived signal %d will release SIGUSR1\n", n);
    sigrelse(SIGUSR1);
    printf("SIGUSR1 released!\n");
}
