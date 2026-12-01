/*
 * Writing in a file protected by a semaphore
 */

#include <stdio.h>
#include <stdlib.h>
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

    /* Both programs must use the same key to share one semaphore. */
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
            perror("semctl -- write_sem -- initialization");
            exit(1);
        }
    }
    else if (errno == EEXIST && (sem1 = semget((int) ipc_key, 1, 0666)) != -1) {
        /* Already created and set by the other program: just use it. */
    }
    else {
        perror("semget -- write_sem -- access file");
        exit(1);
    }

    while (1) {
        printf("New string: ");
        scanf("%127s", string); /* at most 127 characters: string has 128 */

        acquire.sem_num = SEM_FILE;

        /*
         * Acquiring the semaphore set before writing to the file.
         */
        if (semop(sem1, &acquire, 1) == -1) {
            perror("semop -- write_sem -- acquire semaphore");
            exit(1);
        }

        if ((pFile = fopen("./input.txt", "r")) != NULL) {
            fclose(pFile);

            /*
             * Opening the file for appending.
             */
            if ((pFile = fopen("./input.txt", "a")) == NULL) {
                perror("fopen -- write_sem -- append to file");
                exit(2);
            }
        }
        else {
            /*
             * Opening the file for writing.
             */
            if ((pFile = fopen("./input.txt", "w")) == NULL) {
                perror("fopen -- write_sem -- write to file");
                exit(3);
            }
        }

        fprintf(pFile, "%s\n", string);
        fclose(pFile);

        /*
         * Releasing the semaphore set after writing to the file.
         */
        release.sem_num = SEM_FILE;

        if (semop(sem1, &release, 1) == -1) {
            perror("semop -- write_sem -- release semaphore");
            exit(4);
        }
    }
}
