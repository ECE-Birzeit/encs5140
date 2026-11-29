#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <signal.h>

int counter = 0;

void newRoutine(int);

int main()
{
    signal(SIGINT, newRoutine);
	while (getchar() != '\n'){
	}
	printf("ctrl_c pressed %d times\n",counter);
	return 0;

}

void newRoutine(int sig)
{
    counter++ ;
}

