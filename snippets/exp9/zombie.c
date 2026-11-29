// C-program to demonstrate Zombie Process. 
// When Child process exists, it becomes Zombie as parent is sleeping.
#include <stdlib.h>
#include <stdio.h>
#include <sys/types.h>
#include <unistd.h>

int main() {
  pid_t child_pid = fork();
  // Parent process 
  if (child_pid > 0) {
    sleep(30);
  }
  // Child process 
  else {
    printf("ID: %d\n", getpid());
    exit(0);
  }

  return 0;
}