#include <stdio.h>
#include <sys/ipc.h>
#include <sys/shm.h>
#include <stdlib.h>
#include <fcntl.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <unistd.h>    /* Needed for the fork function */
#include <semaphore.h>
#define SHMSIZE 27 /* Bytes */

int main(){
	/* Create 2 Semaphores */
	sem_t *m;
	sem_t *p;
	// Remove any copies left over from an earlier run.
	sem_unlink("mysemaphore3");
	sem_unlink("mysemaphore4");
	// Initial values: m = 1 lets the child go first, p = 0 makes the parent wait.
	if((m = sem_open("mysemaphore3",O_CREAT,0644,1)) == SEM_FAILED)
	{
		perror("Error");
		exit(1);
	}
	if((p = sem_open("mysemaphore4",O_CREAT,0644,0)) == SEM_FAILED)
	{
		perror("Error");
		exit(1);
	}

	int shmid;
	int *shm;

	// Create and attach the shared memory before forking,
	// so the child can never run before it exists.
	shmid = shmget(2009,SHMSIZE,0666 | IPC_CREAT);
	shm = (int *)shmat(shmid,0,0);

	*shm = 1000; /* Set before fork(), so the parent can't change it first */
	if (fork() == 0)
	{
		while(1)
		{
			sem_wait(m);
			*shm = *shm -1;
			printf("val_child=%d\n",*shm);
			sem_post(p);
		}
		shmdt(shm);
	}
	else
	{
		while(1)
		{
			sem_wait(p);
			*shm = *shm+1;
			printf("val_parent%d\n",*shm);
			sem_post(m);
		}
		shmdt(shm);
	}
	return 0;
}
