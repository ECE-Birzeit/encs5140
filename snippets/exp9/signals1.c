/*
 * Catching signals with sigset
 */
#include <stdio.h>
#include <signal.h>
#include <unistd.h>
#include <stdlib.h>

void signal_catcher(int);

int main(void)
{
    int i;

    if (sigset(SIGINT, signal_catcher) == SIG_ERR) {
        perror("Sigset cannot set SIGINT");
        exit(SIGINT);
    }
    if (sigset(SIGQUIT, signal_catcher) == SIG_ERR) {
        perror("Sigset cannot set SIGQUIT");
        exit(SIGQUIT);
    }

    for (i = 0; ; ++i) {
        printf("%i\n", i);
        sleep(1);
    }
}

void signal_catcher(int the_sig)
{
    printf("\nSignal %d received.\n", the_sig);

    if (the_sig == SIGQUIT)
        exit(1);
}
