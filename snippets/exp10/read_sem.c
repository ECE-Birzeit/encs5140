/*
 * Reading from a file protected by a semaphore
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>
#include <sys/ipc.h>
#include <sys/sem.h>
#include <unistd.h>
#include <errno.h>

/* This declaration is *MISSING* in many environments.
   It should be in <sys/sem.h> but often is not. If you receive a
   duplicate definition error for semun, comment out the union. */
union semun {
    int val;
    struct semid_ds *buf;
    unsigned short *array;
};

struct sembuf acquire = {0, -1, SEM_UNDO},
              release = {0, 1, SEM_UNDO};
#define SEM_FILE 0

int main(void)
{
    int sem1;
    key_t ipc_key;
    char string[128];
    static unsigned short initSem[1] = {1};
    union semun arg;
    FILE *pFile;

    /* Same key as write_sem.c, so both programs share one semaphore. */
    ipc_key = ftok(".", 'S');

    /*
     * Access the semaphore set.
     */
    /*
     * Only the program that creates the semaphore sets it to 1 (IPC_EXCL fails
     * if it already exists). Setting it again would release a lock that the
     * other program may be holding right now.
     */
    if ((sem1 = semget((int) ipc_key, 1, IPC_CREAT | IPC_EXCL | 0666)) != -1) {
        arg.array = initSem;

        if (semctl(sem1, 0, SETALL, arg) == -1) {
            perror("semctl -- read_sem -- initialization");
            exit(1);
        }
    }
    else if (errno == EEXIST && (sem1 = semget((int) ipc_key, 1, 0666)) != -1) {
        /* Already created and set by the other program: just use it. */
    }
    else {
        perror("semget -- read_sem -- access file");
        exit(2);
    }

    while (1) {

        acquire.sem_num = SEM_FILE;

        /*
         * Acquiring the semaphore set before reading from the file.
         */
        if (semop(sem1, &acquire, 1) == -1) {
            perror("semop -- read_sem -- acquire semaphore");
            exit(3);
        }

        /*
         * Opening the file for reading.
         */
        if ((pFile = fopen("./input.txt", "r")) != NULL) {

            /* fscanf returns 1 for each word it reads, so the loop stops
               at the end of the file without printing an extra line.
               %127s keeps a long word from overflowing string[128]. */
            while (fscanf(pFile, "%127s", string) == 1) {
                printf("%s\n", string);
            }

            fclose(pFile);

            unlink("input.txt");
        }

        /*
         * Releasing the semaphore set after reading from the file.
         */
        release.sem_num = SEM_FILE;

        if (semop(sem1, &release, 1) == -1) {
            perror("semop -- read_sem -- release semaphore");
            exit(4);
        }

        sleep(1); /* Check the file once a second instead of holding the CPU */
    }
}
