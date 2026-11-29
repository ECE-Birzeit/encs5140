/* Send signal user 1 demonstration */
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <signal.h>

int main(){
	
	int cid = fork();
	if (cid == 0){
		//child
		execl("./signal_child","signal_child",NULL);
		printf("Error - After execl!\n");
		exit(1);
	}
	// parent
	sleep(1); // Give time for the child to launch
	kill(cid,SIGUSR1);
	sleep(1);
	
	return 0;
}
