/* C program to demonstrate wait() */
#include<stdio.h>
#include<stdlib.h>
#include<sys/wait.h>
#include<unistd.h>

int main() {
  pid_t pid;
  int status;
  int x = 6;
  int y = 100;

  if (fork() == 0) // child
  {
    sleep(1);
    printf("I'am the child, my pid is : %d\n", getpid());
    return (x + y); /* terminate child */
  } else // parent
  {
    pid = wait( & status); /* wait until the child terminate */
    printf("Parent pid = %d\n", getpid());
    printf("Child pid = %d, return status : %d\n", pid, WEXITSTATUS(status));
  }

  return 0;
}