#include<stdio.h>
#include<conio.h>
void main()
{
	  int i,no[5]={34,23,12,6,9};
	  int * ptr;
	  clrscr();
	  ptr=no: //emory address of first element is assigned to ptr;
	  for(i=0,i<=4,i++);
	  {
	       printf("\n no [%d]=%d is at %u",i,no[i],ptr);
	       ptr++;
	  }
	  getch();
}