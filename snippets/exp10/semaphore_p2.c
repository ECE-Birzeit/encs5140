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
	// 2nd argument (O_CREAT): if the semaphore does not exist, create it.
	if ((m = sem_open("mysemaphore1", O_CREAT, 0644, 1)) == SEM_FAILED) {
		perror("semaphore initialization");
		exit(1);
	}
	/*
		CRITICAL SECTION
	*/
	printf("Process 2 has started its CRITICAL SECTION.\n");
	sleep(2);
	printf("Process 2 has finished its CRITICAL SECTION.\n");

	sem_post(m); // release the semaphore to let p1 enter its critical section

	return 0;
}
