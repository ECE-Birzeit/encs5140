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
    if ((sem1 = semget((int) ipc_key, 1, IPC_CREAT | 0666)) != -1) {
        arg.array = initSem;

        if (semctl(sem1, 0, SETALL, arg) == -1) {
            perror("semctl -- read_sem -- initialization");
            exit(1);
        }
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

            while (!feof(pFile)) {
                fscanf(pFile, "%s", &string[0]);
                printf("%s\n", string);
                memset(string, 0, 128);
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
    }
}
