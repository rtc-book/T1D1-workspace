/* Sandbox: a C program that runs on this computer, not on the myRIO, for
   trying out C without the board. Cmd-Shift-B (Ctrl-Shift-B on Windows and
   Linux) builds and runs it, and F5 debugs it, as in a lab folder. It can't
   use the myRIO's libraries (MyRio.h, T1.h). To make another program like
   this, copy the sandbox folder and rename the copy. */
#include <stdio.h>

int main(void)
{
	printf("Hello from the sandbox!\n");
	return 0;
}
