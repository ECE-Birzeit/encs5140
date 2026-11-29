// A C program to demonstrate Orphan Process. 
// Parent process finishes execution while thechild process is running. 
// The child process becomes orphan. 
#include<stdio.h>
#include <sys/types.h>
#include <unistd.h>

int main() {
  // Create a child process	 
  int pid = fork();

  if (pid > 0) {
    printf("\nin parent process with pid = %d\n", getpid());
    sleep(1);
  }
  // Note that pid is 0 in child process 
  // and negative if fork() fails 
  else if (pid == 0) {
    printf("\nIn child process with pid=%d and parent = %d\n", getpid(), getppid());
    sleep(2);
    printf("\nIn child process with pid=%d and parent = %d\n", getpid(), getppid());
  }

  return 0;
}