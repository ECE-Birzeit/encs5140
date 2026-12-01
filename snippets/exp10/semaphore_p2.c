/*
 To compile it:
 gcc semaphore_p2.c -o p2 -lpthread
 */
#include <fcntl.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <semaphore.h>

int main() {
	// Open the same named semaphore that p1 uses.
	sem_t *m;
	// The name must match the one in p1 ("mysemaphore1").
	// No O_CREAT: open the semaphore p1 created, and fail if p1 isn't running.
	if ((m = sem_open("mysemaphore1", 0)) == SEM_FAILED) {
		perror("sem_open (start p1 first)");
		exit(1);
	}
	/*
		CRITICAL SECTION
	*/
	printf("Process 2 has started its CRITICAL SECTION.\n");
	sleep(2);
	printf("Process 2 has finished its CRITICAL SECTION.\n");

	sem_post(m); // release the semaphore to let p1 enter its critical section
	sem_close(m);

	return 0;
}
