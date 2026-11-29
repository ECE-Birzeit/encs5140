#include <stdio.h>
#include <unistd.h>

int main()
{
    int i;
    /*
     * Generating 5 children processes
     */
    for (i = 0; i < 5; i++) {
        if (fork() == 0) {
            printf("Child: My PID is %d\n", getpid());
            while (1);
        } else {
            printf("In the PARENT process\n");

            if (i == 4)
                while (1);
        }
    }
    return 0;
}
