#include  <stdio.h>
#include  <stdlib.h>
#include <sys/types.h>
#include <unistd.h>

int main() {
	// The process id of the c code
	printf("My  PID  is %d\n", getpid());
	// The process id of the parent of the c code(i.e. the shell that executed it)
	printf("My  parent  PID  is %d\n", getppid());
	while (1);
	// To show the process: ps -aux | grep programName
	// To kill it: ctrl+c or kill -9 processID
	
}
