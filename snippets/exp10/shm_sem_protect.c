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

int main() {
  // Create a Semaphore
  sem_t * m;
  // The name should be unique "mysemaphore2".
  // Remove any copy left over from an earlier run, so the value starts at 1.
  sem_unlink("mysemaphore2");
  // 2nd argument (O_CREAT): if the semaphore does not exist, create it.
  // 4th argument is the initial value: 1 means one process may enter at a time.
  if ((m = sem_open("mysemaphore2", O_CREAT, 0644, 1)) == SEM_FAILED) {
    perror("Error");
    exit(1);
  }
  int shmid;
  int * shm;

  // Create and attach the shared memory before forking,
  // so the child can never run before it exists.
  shmid = shmget(2009, SHMSIZE, 0666 | IPC_CREAT);
  shm = (int * ) shmat(shmid, 0, 0);

  *shm = 1000; /* Set before fork(), so the parent can't change it first */
  if (fork() == 0) {
    while (1) {
      sem_wait(m);
      * shm = * shm - 1;
      printf("val_child=%d\n", * shm);
      sem_post(m);
    }
    shmdt(shm);
  } else {
    while (1) {
      sem_wait(m);
      * shm = * shm + 1;
      printf("val_parent%d\n", * shm);
      sem_post(m);
    }
    shmdt(shm);
  }
  return 0;
}
