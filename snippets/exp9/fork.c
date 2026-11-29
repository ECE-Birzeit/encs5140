/*
Generate a child using fork with glabal variable. 
*/

#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/wait.h>

int num = 5;

int main() {
  pid_t pid;
  /* Fork another process */
  pid = fork();
  if (pid < 0) {
    /* error occurred */
    fprintf(stderr, "Fork Failed");
    exit(0);
  } else if (pid == 0) {
    /* Child process */
    printf("Child %d, parent is: %d\n", getpid(), getppid());
	printf("Child, num=%d\n", num);
  } else {
    /* parent process */
    /* parent will wait for the child to complete */
    printf("Parent! pid is %d\n", getpid());
	num = 10;
    sleep(1);
    exit(0);

  }
}