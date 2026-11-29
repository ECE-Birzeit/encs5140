/*
 To compile it:
 gcc semaphore_p1.c -o p1 -lpthread
 */
#include <fcntl.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <semaphore.h>

int main() {
	// Create a Semaphore
	sem_t *m;
	// The name should be unique "mysemaphore1".
	// 2nd argument (O_CREAT): if the semaphore does not exist, create it.
	// 4th argument is the initial value; you can also use sem_init as below.
	if ((m = sem_open("mysemaphore1", O_CREAT, 0644, 1)) == SEM_FAILED) {
		perror("semaphore initialization");
		exit(1);
	}
	/* Semaphore initialization */
	// 2nd argument makes it sharable with other processes.
	// If it is 0, it is sharable only within the process (threads).
	// 3rd argument is the initial value of the semaphore: 0, so p1 waits for p2.
	sem_init(m, 1, 0);


	printf("Process 1 is waiting for p2 to finish.\n");
	sem_wait(m); // wait until a resource is available
	/*
		CRITICAL SECTION
	*/
	printf("Process 1 has entered the CRITICAL SECTION after P2 has finished.\n");
	sleep(2);
	printf("Process 1 has finished the work in the CRITICAL SECTION.\n");
	sem_post(m); // release the semaphore
	return 0;
}
