#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <signal.h>

void SIGUSR1_Routine (int);

int main()
{
    signal(SIGUSR1, SIGUSR1_Routine);
	while (1){
		sleep(1);
	}
	return 0;

}

void SIGUSR1_Routine(int sig)
{
    if (sig == SIGUSR1){
	printf("Child - SIGUSR1 recieved from parent\n");
	exit(1);
	}
		
}

