#include<stdio.h>
#include<conio.h>
void main()
{
	  long int n,i;
	  clrscr();
	  printf("Enter display table number:");
	  scanf("%ld",&n);
	  for(i=1;i<=10;i++)
	  {
	  printf("%ld\t%ld\t%ld\n",n,i,n*i);
	  }
	  getch();
	  }