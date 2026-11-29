/*
 * Testing the alarm signal (SIGALRM)
 */
#include <stdio.h>
#include <stdlib.h>
#include <signal.h>
#include <unistd.h>

int val = 0;

void signal_catcher(int);

int main(void)
{
    alarm(1);

    if (sigset(SIGALRM, signal_catcher) == SIG_ERR) {
        perror("Sigset cannot set SIGALRM");
        exit(SIGALRM);
    }

    while (1);
}

void signal_catcher(int the_sig)
{
    val++;
    printf("val = %d\n", val);
    alarm(1);
}
