/* fork with loop */
#include <stdio.h>
#include <stdlib.h>
#include <sys/types.h>
#include <unistd.h>


int main() {
  // To hold some process ID
  pid_t pid;
  int i;
  for (i = 0; i < 3; i++) {
    pid = fork(); // create child process
  }
  // Print the pid of the parent process
  printf("I'am the process with pid %d\n", (int) getpid());
  sleep(1);
  return 0;
}